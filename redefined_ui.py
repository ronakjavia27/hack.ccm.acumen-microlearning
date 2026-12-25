"""
redefined_ui.py — hack.CCM portal, theory-first redesign.

A new front end for the hack.CCM knowledge portal. It does NOT modify any
existing file: it imports `revamped_webapp` read-only, re-uses every API route
it defines (auth, bookmarks, summaries, trials, print export, admin), and
serves a study-first single-page UI at `/`.

    uvicorn redefined_ui:app --port 8000      # new UI at  /

Focus: Topics (Theory | Practical | Guidelines) -> Flashcards (spaced repetition) ->
MCQs -> Pearls. Saved and Trials sit in the "Reference" group.

Design system (from ui-ux-pro-max, clinician profile: Minimalism / Swiss):
  * Atkinson Hyperlegible for interface and body, Source Serif 4 for long-form
    theory reading, JetBrains Mono for labels and data.
  * Slate neutrals, one clinical teal accent; green / red / amber are reserved
    for answer feedback and recall ratings. Light + dark themes.
  * 44px touch targets, visible focus, reduced-motion, keyboard-first study
    flows (space = flip, 1-4 = rate, A-E = answer, Ctrl/Cmd-K = search).

New API routes (all read-only views over existing data, except progress):
  GET   /api/redefined/bootstrap        catalog for the SPA
  GET   /api/redefined/note?id=         one theory note (markdown)
  GET   /api/redefined/related?ref=     related-links neighbours, resolved
  GET   /api/redefined/guideline?file_name=   structured guideline JSON
  GET   /api/redefined/pearls           pearls with system/subtopic/q/shuffle
  GET   /api/redefined/mcqs?ids=|system=&subtopic=   MCQ questions
  GET   /api/redefined/progress         per-user study progress
  PATCH /api/redefined/progress         merge progress (cards/mcq/notes/activity)
  GET   /api/redefined/history?day=     what the user did on one day (history_add on PATCH progress writes it)

MCQs are produced by `mcq_generator.py` into output_files/mcqs/ (override with
the MCQ_DIR environment variable).
"""

import hashlib
import json
import os
import random
import re
from datetime import datetime, timedelta

from fastapi import FastAPI, HTTPException, Request, Response
from fastapi.responses import HTMLResponse, JSONResponse, RedirectResponse

import revamped_webapp as legacy
from acumen_core.config import PORTAL_STATIC_DIR, THEORY_MDS_DIR as _THEORY_BASE
from portal import abx
from portal import guidelines as guideline_pages
from portal import practical

app = FastAPI(title="hack.CCM — redefined UI")

# Re-use every legacy route except the old home page (the old UI was removed).
for _route in legacy.app.router.routes:
    if getattr(_route, "path", None) == "/":
        continue
    app.router.routes.append(_route)

class _RevalidateMiddleware:
    """ETag + `Cache-Control: private, no-cache` on successful GET responses.

    Browsers keep a copy and revalidate on every load; an unchanged response
    comes back as an empty 304 instead of the full body (bootstrap is ~0.5 MB).
    Always correct: the server still builds the response and compares hashes.
    `private` keeps per-user JSON out of Vercel's shared edge cache. Responses
    that set cookies or already carry Cache-Control are passed through as-is."""

    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http" or scope["method"] != "GET":
            return await self.app(scope, receive, send)
        start, chunks = {}, []

        async def _send(msg):
            if msg["type"] == "http.response.start":
                start.update(msg)
                return
            if msg["type"] != "http.response.body":
                return await send(msg)
            chunks.append(msg.get("body", b""))
            if msg.get("more_body"):
                return
            body = b"".join(chunks)
            headers = list(start.get("headers") or [])
            names = {k.lower() for k, _ in headers}
            if start.get("status") != 200 or b"set-cookie" in names or b"cache-control" in names:
                await send(start)
                return await send({"type": "http.response.body", "body": body})
            etag = 'W/"%s"' % hashlib.sha1(body).hexdigest()[:24]
            extra = [(b"etag", etag.encode()), (b"cache-control", b"private, no-cache"), (b"vary", b"Cookie")]
            inm = dict(scope.get("headers") or []).get(b"if-none-match", b"").decode("latin-1")
            if etag in [t.strip() for t in inm.split(",")]:
                await send({"type": "http.response.start", "status": 304, "headers": extra})
                return await send({"type": "http.response.body", "body": b""})
            headers = [(k, v) for k, v in headers if k.lower() != b"vary"] + extra
            await send({"type": "http.response.start", "status": 200, "headers": headers})
            await send({"type": "http.response.body", "body": body})

        await self.app(scope, receive, _send)


app.add_middleware(_RevalidateMiddleware)

MCQ_DIR = os.getenv("MCQ_DIR", os.path.join(legacy.OUTPUT_DIR, "mcqs"))
PROGRESS_KEY = "progress"
PROGRESS_LIMITS = {"cards": 20000, "mcq": 20000, "notes": 3000}
# One hue per specialty (OKLCH L .60, C .13, hues spread by the golden angle) so dots never repeat a colour;
# the legacy maps reuse red for Cardiology, Trauma, Hematology and Sepsis. Console and legacy views keep their own maps.
_DISTINCT_COLORS = {
    "Cardiology": "#C15E50",
    "Neurology": "#009870",
    "Pulmonology": "#926ABE",
    "Nephrology": "#A67700",
    "Trauma": "#0091B5",
    "Gastroenterology": "#BC5C80",
    "Infectious Diseases": "#5C913C",
    "Hematology": "#6679CD",
    "Multisystem": "#BC662F",
    "Hepatology": "#00988E",
    "Endocrinology": "#A763AA",
    "Sepsis": "#8F8200",
    "Immunology": "#1A89C5",
    "Nutrition": "#C15C63",
    "Rheumatology": "#2C965D",
    "Toxicology": "#836FC6",
    "Oncology": "#B17000",
    "Surgery": "#0094A8",
    "Cardiothoracic": "#B55D92",
    "Vascular": "#728C25",
    "Obstetrics and Gynecology": "#517FCD",
    "General": "#6B7280",
    "Other": "#8B93A1",
    "Cardiac Arrest & Post-Resuscitation Care": "#C15E50",
    "Neurological Critical Care": "#009870",
    "ARDS & Mechanical Ventilation": "#926ABE",
    "Renal & Electrolytes (AKI, RRT)": "#A67700",
    "Trauma, Hemorrhage, Coagulopathy & VTE": "#0091B5",
    "Nutrition, GI & Glycemic Control": "#BC5C80",
    "Infection & Antibiotic Stewardship": "#5C913C",
    "Hematology & Transfusion": "#6679CD",
    "Cardiovascular Critical Care": "#BC662F",
    "Airway & Procedures": "#00988E",
    "Sepsis & Septic Shock": "#A763AA",
    "Sedation, Analgesia & Delirium": "#8F8200",
    "General ICU & Miscellaneous": "#6B7280"
}
ACTIVITY_DAYS = 400
# Per-day study history (what was done, not only how much). Separate KV key so the
# progress record and its GET stay small; the SPA fetches one day on demand.
HISTORY_KEY = "history"
HISTORY_KINDS = ("note", "cards", "mcq", "pearls", "read")
HISTORY_DAY_CAP = 40       # distinct entries per day
HISTORY_EVENTS_PER_PATCH = 60
_HM_RE = re.compile(r"^\d{2}:\d{2}$")


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _user_or_401(request):
    user = legacy._get_session_user(request)
    if not user:
        raise HTTPException(status_code=401, detail="Login required")
    return user


def _has_feature(user, feature):
    """Feature check for the redefined UI. Same as the portal's own check,
    except "theory" is ON by default for non-admins: it is only off when an
    admin explicitly turned it off for this user or in the access defaults."""
    if feature == "theory" and not user.get("is_admin"):
        overrides = user.get("features") or {}
        if "theory" in overrides:
            return bool(overrides["theory"])
        defaults = legacy._kv_get("auth:access_defaults") or {}
        if isinstance(defaults, dict) and "theory" in defaults:
            return bool(defaults["theory"])
        return True
    return bool(legacy._user_has_feature(user, feature))


def _require(user, feature):
    if not _has_feature(user, feature):
        raise HTTPException(status_code=403, detail=f"Feature '{feature}' is not enabled for this account")


def _doi_url(raw):
    raw = str(raw or "").strip()
    if not raw or raw.lower() in ("none", "nan"):
        return ""
    if raw.startswith("http://") or raw.startswith("https://"):
        return raw
    return f"https://doi.org/{raw}"


def _articles():
    """Guideline rows of the ledger. Papers were removed on 2026-12-25; a stray non-guideline row is never served."""
    out = []
    for idx, e in enumerate(legacy.load_approved_ledger() or []):
        if str(e.get("type", "")).strip().lower() != "guideline":
            continue
        system = str(e.get("system", "General")).strip() or "General"
        out.append({
            "id": str(idx),
            "title": str(e.get("title", "Untitled")),
            "authors": str(e.get("authors", "")),
            "journal": str(e.get("journal", "")),
            "year": str(e.get("year", "") or ""),
            "system": system,
            "subtopic": str(e.get("subtopic", system) or system).strip(),
            "type": str(e.get("type", "Other")).strip() or "Other",
            "doi": _doi_url(e.get("doi")),
            "file_name": str(e.get("file_name", "")),
            "date_added": str(e.get("date_added", "")),
        })
    return out


@legacy._cached_loader(dirs=lambda: [MCQ_DIR])
def _load_mcq_store():
    """All MCQ subtopic files -> flat list of questions (with system/subtopic)."""
    out = []
    if not os.path.isdir(MCQ_DIR):
        return out
    for root, _, files in os.walk(MCQ_DIR):
        for fn in sorted(files):
            if not fn.endswith(".json"):
                continue
            try:
                with open(os.path.join(root, fn), "r", encoding="utf-8") as f:
                    d = json.load(f)
            except (OSError, json.JSONDecodeError):
                continue
            system, subtopic = d.get("system", "General"), d.get("subtopic", "General")
            for q in d.get("questions") or []:
                if not isinstance(q, dict) or not q.get("id") or q.get("status") in ("rejected", "draft"):
                    continue
                q = dict(q)
                q["system"], q["subtopic"] = system, subtopic
                out.append(q)
    return out


def _mcq_index(questions):
    """Answer-free index for the bootstrap payload."""
    return [{
        "id": q["id"], "s": q["system"], "t": q["subtopic"],
        "d": q.get("difficulty", "medium"),
        "src": (q.get("source") or {}).get("ref", ""),
        "k": (q.get("source") or {}).get("kind", ""),
    } for q in questions]


def _find_summary_json(file_name, system="", type_=""):
    base = os.path.splitext(file_name)[0]
    clean_sys = "".join(x for x in str(system) if x.isalnum() or x in "._- ").strip()
    clean_type = "".join(x for x in str(type_) if x.isalnum() or x in "._- ").strip()
    target = os.path.join(legacy.OUTPUT_DIR, clean_sys, clean_type, f"{base}.json")
    if os.path.exists(target):
        return target
    for root, _, files in os.walk(legacy.OUTPUT_DIR):
        if f"{base}.json" in files:
            return os.path.join(root, f"{base}.json")
    return None


# ---------------------------------------------------------------------------
# API
# ---------------------------------------------------------------------------

_DERIVED = {}


def _derived(key, src, fn):
    """fn(src), recomputed only when the cached loader hands back a new object."""
    hit = _DERIVED.get(key)
    if hit is not None and hit[0] is src:
        return hit[1]
    val = fn(src)
    _DERIVED[key] = (src, val)
    return val


_PEARL_KEYS = ("id", "pearl", "system", "subtopic", "source_paper", "type", "doi", "file_name")


def _pearl_pack(pearls):
    """(version hash, compact rows) for the client-side pearl cache."""
    rows = [{k: p.get(k) for k in _PEARL_KEYS} for p in pearls]
    ver = hashlib.sha1(json.dumps(rows, separators=(",", ":"), sort_keys=True).encode()).hexdigest()[:12]
    return ver, rows


def _pearl_topics(pearls):
    out = {}
    for p in pearls:
        s = p.get("system")
        if not (isinstance(s, str) and s.strip()):
            continue
        t = str(p.get("subtopic") or "").strip() or s
        out.setdefault(s, {})
        out[s][t] = out[s].get(t, 0) + 1
    return out


def _note_index(theory_notes):
    notes = []
    for n in theory_notes:
        md = str(n.get("md") or "")
        notes.append({
            "id": n.get("id"), "rel": n.get("rel"), "title": n.get("title"),
            "system": n.get("system") or "General", "subtopic": n.get("subtopic") or "General",
            "date_added": n.get("date_added"),
            "fmt": n.get("fmt") or "md",
            "words": len(md.split()),
            "heads": len(re.findall(r"^#{2,3}\s", md, re.M)),
        })
    return notes


# Trial list rows carry only what the list, filters and search read; the reader fetches the full
# record from /api/trial/{id-or-legacy-slug}.
# Unified trial rows (hackccm.trial/v1 index): `id` is the bookmark/digest key; `esbicm`/`cond`
# carry legacy slugs and "System/Name" refs so old bookmarks and links resolve to the same trial.
UNIFIED_ROW_KEYS = ("id", "acronym", "title", "year", "area", "system", "subtopic", "result", "n", "type",
                    "one_liner", "kw", "arms", "pip", "esbicm", "cond", "check", "src", "status")


def _unified_rows(index):
    return [{k: t.get(k) for k in UNIFIED_ROW_KEYS} for t in index]


@app.get("/api/redefined/bootstrap")
async def redefined_bootstrap(request: Request):
    user = _user_or_401(request)
    features = {f: _has_feature(user, f) for f in legacy.FEATURE_FLAGS}
    # The legacy print route still applies the legacy theory flag.
    features["print_notes"] = bool(legacy._user_has_feature(user, "theory"))

    articles = guideline_pages.merge(_articles()) if features["guidelines"] else []
    pearls = legacy.load_pearls() if features["pearls"] else []
    pearl_topics = _derived("pearl_topics", pearls, _pearl_topics) if pearls else {}
    pearl_of_day = None
    if pearls:
        p = pearls[datetime.utcnow().toordinal() % len(pearls)]
        pearl_of_day = {k: p.get(k) for k in ("id", "pearl", "system", "subtopic", "source_paper", "type")}

    unified = legacy.load_unified_trial_index() if features["trials"] else []
    is_admin = bool(user.get("is_admin"))
    trials = [r for r in _derived("unified_trials", unified, _unified_rows)
              if legacy.unified_trial_visible(r, features["trials"], is_admin)] if unified else []
    theory_on = features["theory"]
    decks = legacy.load_flashcard_decks() if theory_on else []
    notes = _derived("notes", legacy.load_theory_notes(), _note_index) if theory_on else []
    mcqs = _derived("mcqs", _load_mcq_store(), _mcq_index) if theory_on else []

    colors = dict(legacy.SPEC_COLORS)
    colors.update(legacy.ESBICM_SPEC_COLORS)
    colors.update(_DISTINCT_COLORS)

    return {
        "user": {
            "name": (user.get("first_name") or user.get("email", "").split("@")[0]),
            "email": user.get("email", ""),
            "is_admin": bool(user.get("is_admin")),
        },
        "features": features,
        "articles": articles,
        "pearl_count": len(pearls),
        "pearl_ver": _derived("pearl_pack", pearls, _pearl_pack)[0] if pearls else "",
        "pearl_topics": pearl_topics,
        "pearl_of_day": pearl_of_day,
        "trials": trials,
        "decks": decks,
        "notes": notes,
        "practical": {"tiles": practical.tiles()} if features["theory"] else {"tiles": []},
        "mcqs": mcqs,
        "colors": colors,
        "disclaimer": legacy.DISCLAIMER_TEXT,
        "links": {
            "feedback": legacy.FEEDBACK_FORM_URL,
            "subscribe": legacy.SUBSCRIBE_FORM_URL,
            "unsubscribe": legacy.UNSUBSCRIBE_FORM_URL,
        },
        "local_dev": bool(legacy.LOCAL_DEV_MODE),
    }


@app.get("/api/redefined/note")
async def redefined_note(request: Request, id: str):
    user = _user_or_401(request)
    _require(user, "theory")
    prow = practical.find(id)                        # Practical topics: own store root, independent of NOTE_BUNDLES
    if prow:
        page = practical.page_html(prow)
        if page is None:
            return JSONResponse(status_code=500, content={"error": "Note could not be rendered"})
        return dict(prow, html=page)
    id = legacy.bundles.alias_map().get(id, id)      # a note retired into a bundle resolves to its survivor
    for n in legacy.load_theory_notes():
        if n.get("id") == id or n.get("rel") == id:
            if n.get("uid") and n.get("fmt") == "html":
                page = legacy.bundles.page_html(n)
                if page is not None:
                    return dict(n, html=page)
                return JSONResponse(status_code=500, content={"error": "Note could not be rendered"})
            if n.get("fmt") == "html" and n.get("html_rel"):
                try:
                    with open(os.path.join(_THEORY_BASE, n["html_rel"]), "r", encoding="utf-8", errors="replace") as f:
                        return dict(n, html=f.read())
                except OSError:
                    pass
            return n
    return JSONResponse(status_code=404, content={"error": "Note not found"})


@app.get("/api/redefined/related")
async def redefined_related(request: Request, ref: str, limit: int = 12):
    """Neighbours of one entity from output_files/related_links.json, resolved
    to {ref, kind, title, system, reason}. ref examples: theory:<rel>,
    paper:<file.pdf>, deck:<System/Subtopic>."""
    _user_or_401(request)
    data = legacy.load_related_links() or {}
    catalog = {c.get("id"): c for c in data.get("catalog") or []}
    out, seen = [], set()
    for edge in (data.get("index") or {}).get(ref, []):
        to = edge.get("to")
        c = catalog.get(to)
        if not c or to in seen:
            continue
        seen.add(to)
        out.append({"ref": to, "kind": c.get("kind"), "title": c.get("title"), "system": c.get("system"),
                    "type": c.get("type"), "reason": edge.get("reason"), "weight": edge.get("weight", 0)})
    out.sort(key=lambda x: -float(x.get("weight") or 0))
    return {"items": out[: max(1, min(limit, 40))]}


def _abx_user(request):
    """Admins, and anyone with Topics access (the same flag as Topics, on by default for learners)."""
    user = _user_or_401(request)
    if not (user.get("is_admin") or _has_feature(user, "theory")):
        raise HTTPException(status_code=403, detail="Topics access is needed for Antibiotics")
    return user


@app.get("/api/redefined/abx")
async def redefined_abx(request: Request):
    """Antibiotic roulette cards. Admins get every card; learners get the signed ones only.
    The files are not public assets."""
    user = _abx_user(request)
    return abx.payload(include_unsigned=bool(user.get("is_admin")))


@app.get("/api/redefined/abx/progress")
async def redefined_abx_progress_get(request: Request):
    user = _abx_user(request)
    return abx.clean_progress(legacy._user_data(user["email"], abx.PROGRESS_KEY))


@app.patch("/api/redefined/abx/progress")
async def redefined_abx_progress_patch(request: Request, body: dict):
    """Merge this device's scores into the account's: best scores keep the higher value, days are added, the missed-bug
    list is replaced when sent, {"reset": true} clears everything. Returns the merged progress."""
    user = _abx_user(request)
    merged = abx.merge_progress(legacy._user_data(user["email"], abx.PROGRESS_KEY), body)
    legacy._save_user_data(user["email"], abx.PROGRESS_KEY, merged)
    return merged


@app.post("/api/redefined/abx/report")
async def redefined_abx_report(request: Request, body: dict):
    """Flag one verdict as wrong. One open report per user and pair (reporting again overwrites it)."""
    user = _abx_user(request)
    bug, drug, site = (str(body.get(k) or "")[:60] for k in ("bug", "drug", "site"))
    row = abx.report_row(bug, drug, site, signed_only=not user.get("is_admin"))
    if not row:
        raise HTTPException(404, "Unknown verdict")
    uh = hashlib.sha256(user["email"].lower().encode()).hexdigest()[:12]
    legacy._kv_set(f"abxreport:{bug}:{drug}:{site}:{uh}", {
        "bug": bug, "drug": drug, "site": site, "shown": row["verdict"], "email": user["email"],
        "note": str(body.get("note") or "")[:300], "status": "open",
        "at": datetime.utcnow().isoformat(timespec="seconds"),
    })
    return {"ok": True}


@app.get("/api/redefined/abx/reports")
async def redefined_abx_reports(request: Request):
    """Admin: every wrong-verdict report, open ones first, newest first."""
    _admin_or_403(request)
    out = []
    for key in legacy._kv_scan("abxreport:*") or []:
        r = legacy._kv_get(key)
        if isinstance(r, dict):
            out.append(dict(r, key=key))
    out.sort(key=lambda r: r.get("at", ""), reverse=True)
    out.sort(key=lambda r: r.get("status") != "open")
    return {"reports": out}


@app.post("/api/redefined/abx/reports/status")
async def redefined_abx_report_status(request: Request, body: dict):
    """Admin: close or reopen one report."""
    _admin_or_403(request)
    key, status = str(body.get("key") or ""), str(body.get("status") or "")
    r = legacy._kv_get(key) if key.startswith("abxreport:") else None
    if not isinstance(r, dict) or status not in ("open", "closed"):
        raise HTTPException(404, "Unknown report")
    r["status"] = status
    legacy._kv_set(key, r)
    return {"ok": True}


@app.get("/api/redefined/guideline")
async def redefined_guideline(request: Request, file_name: str, system: str = "", type: str = "Guideline"):
    user = _user_or_401(request)
    _require(user, "guidelines")
    prow = guideline_pages.find(file_name) if type.lower() == "guideline" else None
    page = guideline_pages.page_html(prow)
    if page is not None:                             # interactive page; a page that fails to render falls back to the saved summary
        return {"title": prow["title"], "uid": prow["uid"], "html": page}
    path = _find_summary_json(file_name, system, type)
    if not path:
        return JSONResponse(status_code=404, content={"error": "Guideline not found"})
    try:
        with open(path, "r", encoding="utf-8") as f:
            d = json.load(f)
    except (OSError, json.JSONDecodeError) as e:
        return JSONResponse(status_code=500, content={"error": str(e)})
    md = d.get("clinical_summary_markdown") or legacy.format_new_schema_as_markdown(d)
    keep = ("title", "year", "one_line_summary", "issuing_bodies", "key_pearls", "recommendation_blocks",
            "bedside_protocol", "strengths_limitations", "consensus_method", "search_period", "doi", "tags")
    out = {k: d.get(k) for k in keep}
    out["markdown"] = md
    return out


@app.get("/api/redefined/pearls/all")
async def redefined_pearls_all(request: Request):
    """Every pearl once, for the browser's IndexedDB cache (keyed by bootstrap pearl_ver)."""
    user = _user_or_401(request)
    _require(user, "pearls")
    ver, rows = _derived("pearl_pack", legacy.load_pearls(), _pearl_pack)
    return {"ver": ver, "pearls": rows}


@app.get("/api/redefined/pearls")
async def redefined_pearls(request: Request, q: str = "", system: str = "", subtopic: str = "",
                           page: int = 1, limit: int = 36, shuffle: int = 0, ids: str = ""):
    user = _user_or_401(request)
    _require(user, "pearls")
    ql = q.lower().strip()
    st = subtopic.lower().strip()
    rows = []
    want = {i for i in ids.split(",")[:50] if i}
    for p in legacy.load_pearls():
        if want and str(p.get("id")) not in want:
            continue
        if system and p.get("system") != system:
            continue
        if st and st != str(p.get("subtopic") or p.get("system") or "").lower().strip():
            continue
        if ql and ql not in (str(p.get("pearl", "")) + " " + str(p.get("source_paper", ""))).lower():
            continue
        rows.append({k: p.get(k) for k in ("id", "pearl", "system", "subtopic", "source_paper", "type", "doi", "file_name")})
    if shuffle:
        random.Random(shuffle).shuffle(rows)
    limit = max(1, min(limit, 200))
    page = max(1, page)
    total = len(rows)
    return {"pearls": rows[(page - 1) * limit: page * limit], "total": total,
            "pages": max(1, -(-total // limit))}


@app.get("/api/redefined/mcqs")
async def redefined_mcqs(request: Request, ids: str = "", system: str = "", subtopic: str = ""):
    user = _user_or_401(request)
    _require(user, "theory")
    qs = _load_mcq_store()
    if ids:
        want = [i for i in ids.split(",") if i][:200]
        by_id = {q["id"]: q for q in qs}
        qs = [by_id[i] for i in want if i in by_id]
    else:
        qs = [q for q in qs if (not system or q["system"] == system)
              and (not subtopic or q["subtopic"] == subtopic)][:200]
    return {"questions": qs}


REPORT_REASONS = ("wrong_answer", "unclear", "outdated", "typo", "other")


@app.post("/api/redefined/mcqs/report")
async def redefined_mcq_report(request: Request, body: dict):
    """Flag a published MCQ for editor review. One report per user per question
    (re-reporting overwrites). Stored in the KV shared with the console."""
    user = _user_or_401(request)
    _require(user, "theory")
    qid = str(body.get("id") or "")[:64]
    q = next((x for x in _load_mcq_store() if x["id"] == qid), None)
    if not q:
        raise HTTPException(404, "Unknown question")
    reason = str(body.get("reason") or "other")
    if reason not in REPORT_REASONS:
        reason = "other"
    email = user["email"]
    uh = hashlib.sha256(email.lower().encode()).hexdigest()[:12]
    legacy._kv_set(f"mcqreport:{qid}:{uh}", {
        "qid": qid, "email": email, "reason": reason, "note": str(body.get("note") or "")[:500],
        "system": q["system"], "subtopic": q["subtopic"], "stem": str(q.get("stem", ""))[:200],
        "status": "open", "at": datetime.utcnow().isoformat(timespec="seconds"),
    })
    return {"ok": True}


def _date_near_utc(s):
    """Client-local date string if it is a valid YYYY-MM-DD within one day of UTC today, else None."""
    if not isinstance(s, str) or not _DATE_RE.match(s):
        return None
    try:
        d = datetime.strptime(s, "%Y-%m-%d").date()
    except ValueError:
        return None
    return s if abs((d - datetime.utcnow().date()).days) <= 1 else None


def _history_merge(hist, events):
    """Add events [{d,k,key,t,n,c,at}] into hist {date:{key:{k,t,n,c?,at}}}; counts add up."""
    for ev in (events or [])[:HISTORY_EVENTS_PER_PATCH]:
        if not isinstance(ev, dict):
            continue
        d = _date_near_utc(ev.get("d"))
        k = ev.get("k")
        key = str(ev.get("key") or "")[:120]
        if not d or k not in HISTORY_KINDS or not key:
            continue
        try:
            n = max(1, min(int(ev.get("n", 1)), 200))
            c = max(0, min(int(ev.get("c", 0) or 0), n))
        except (TypeError, ValueError):
            continue
        day = hist.setdefault(d, {})
        ent = day.get(key)
        if ent is None:
            if len(day) >= HISTORY_DAY_CAP:
                continue
            ent = day[key] = {"k": k, "t": str(ev.get("t") or "")[:80], "n": 0}
        ent["n"] = min(int(ent.get("n", 0)) + n, 10000)
        if k == "mcq":
            ent["c"] = min(int(ent.get("c", 0)) + c, ent["n"])
        at = ev.get("at")
        if isinstance(at, str) and _HM_RE.match(at):
            ent["at"] = at
    cutoff = (datetime.utcnow() - timedelta(days=ACTIVITY_DAYS)).strftime("%Y-%m-%d")
    for d in [d for d in hist if d < cutoff]:
        hist.pop(d, None)
    return hist


def _clean_progress(d):
    d = d if isinstance(d, dict) else {}
    for k in ("cards", "mcq", "notes", "activity"):
        if not isinstance(d.get(k), dict):
            d[k] = {}
    if not isinstance(d.get("last"), dict):
        d["last"] = {}
    return d


@app.get("/api/redefined/progress")
async def redefined_progress_get(request: Request):
    user = _user_or_401(request)
    return legacy.bundles.remap_progress(_clean_progress(legacy._user_data(user["email"], PROGRESS_KEY)))


@app.patch("/api/redefined/progress")
async def redefined_progress_patch(request: Request, body: dict):
    """Merge partial progress. Body keys (all optional):
       cards {uuid: {e,i,d,r,l}}   mcq {qid: {n,c,a,t}}   notes {id: {p,r}}
       activity_inc int (added to today's count)   last {note: id}"""
    user = _user_or_401(request)
    data = _clean_progress(legacy._user_data(user["email"], PROGRESS_KEY))
    for key, cap in PROGRESS_LIMITS.items():
        upd = body.get(key)
        if not isinstance(upd, dict):
            continue
        bucket = data[key]
        for k, v in list(upd.items())[:500]:
            k = str(k)[:300]
            if v is None:
                bucket.pop(k, None)
            elif isinstance(v, dict) and len(json.dumps(v)) < 400:
                bucket[k] = v
        if len(bucket) > cap:
            for k in list(bucket.keys())[: len(bucket) - cap]:
                bucket.pop(k, None)
    inc = body.get("activity_inc")
    if isinstance(inc, int) and 0 < inc <= 500:
        # the browser sends its local date so the trace and streak agree with what the user saw
        today = _date_near_utc(body.get("activity_date")) or datetime.utcnow().strftime("%Y-%m-%d")
        act = data["activity"]
        act[today] = int(act.get(today, 0)) + inc
        cutoff = (datetime.utcnow() - timedelta(days=ACTIVITY_DAYS)).strftime("%Y-%m-%d")
        for k in [k for k in act if k < cutoff]:
            act.pop(k, None)
    if isinstance(body.get("last"), dict):
        last = {k: str(v)[:300] for k, v in body["last"].items() if k in ("note", "deck", "at")}
        data["last"].update(last)
    legacy._save_user_data(user["email"], PROGRESS_KEY, data)
    evs = body.get("history_add")
    if isinstance(evs, list) and evs:
        hist = legacy._user_data(user["email"], HISTORY_KEY)
        legacy._save_user_data(user["email"], HISTORY_KEY, _history_merge(hist, evs))
    return {"ok": True, "activity": data["activity"]}


@app.get("/api/redefined/history")
async def redefined_history(request: Request, day: str):
    """What the signed-in user did on one day: {day, items:[{k,t,n,c?,at?}]}, newest first."""
    user = _user_or_401(request)
    if not _DATE_RE.match(day or ""):
        raise HTTPException(status_code=400, detail="day must be YYYY-MM-DD")
    ents = (legacy._user_data(user["email"], HISTORY_KEY).get(day) or {})
    items = [dict(v, key=k) for k, v in ents.items() if isinstance(v, dict)]
    items.sort(key=lambda x: x.get("at", ""), reverse=True)
    return {"day": day, "items": items}


# ---------------------------------------------------------------------------
# Admin: per-user progress (view / edit / reset). Admin-only; accounts and
# feature flags use the portal's existing /api/admin/users* routes.
# ---------------------------------------------------------------------------

ADMIN_RESET_SECTIONS = ("cards", "mcq", "notes", "activity", "last", "bookmarks")
_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def _admin_or_403(request):
    user = _user_or_401(request)
    legacy._require_admin(user)
    return user


def _admin_target(email):
    email = str(email or "").strip()
    target = legacy._admin_user_get(email) if email else None
    if not target:
        raise HTTPException(status_code=404, detail="User not found")
    return email, target


def _admin_audit(actor, email, action):
    """Short capped trail of admin writes (KV key admin:audit)."""
    try:
        log = legacy._kv_get("admin:audit")
        log = log if isinstance(log, list) else []
        log.append({"at": datetime.utcnow().isoformat(timespec="seconds"),
                    "by": actor.get("email", ""), "user": email, "action": action})
        legacy._kv_set("admin:audit", log[-200:])
    except Exception:
        pass


@app.get("/api/redefined/admin/defaults")
async def redefined_admin_defaults(request: Request):
    """Access defaults as this portal applies them: "theory" is on unless an
    admin stored an explicit value (see _has_feature)."""
    _admin_or_403(request)
    raw = legacy._kv_get("auth:access_defaults")
    eff = dict(legacy._access_defaults())
    if not (isinstance(raw, dict) and "theory" in raw):
        eff["theory"] = True
    return eff


@app.get("/api/redefined/admin/user")
async def redefined_admin_user(request: Request, email: str):
    _admin_or_403(request)
    email, target = _admin_target(email)
    p = _clean_progress(legacy._user_data(email, PROGRESS_KEY))
    cards, mcq, notes, act = p["cards"], p["mcq"], p["notes"], p["activity"]
    hist = legacy._user_data(email, HISTORY_KEY)
    today = datetime.utcnow().date()
    ymd = lambda d: d.strftime("%Y-%m-%d")

    due = sum(1 for v in cards.values() if isinstance(v, dict) and v.get("d") and v["d"] <= ymd(today))
    attempts = sum(int(v.get("n", 0) or 0) for v in mcq.values() if isinstance(v, dict))
    correct = sum(int(v.get("c", 0) or 0) for v in mcq.values() if isinstance(v, dict))
    wrong = sum(1 for v in mcq.values() if isinstance(v, dict) and v.get("a") == 0)
    read = sum(1 for v in notes.values() if isinstance(v, dict) and v.get("r"))

    day = today if int(act.get(ymd(today), 0) or 0) > 0 else today - timedelta(days=1)
    streak = 0
    while int(act.get(ymd(day), 0) or 0) > 0:
        streak += 1
        day -= timedelta(days=1)
    days14 = [{"d": ymd(today - timedelta(days=i)), "n": int(act.get(ymd(today - timedelta(days=i)), 0) or 0)}
              for i in range(13, -1, -1)]
    active = sorted((k for k, v in act.items() if int(v or 0) > 0), reverse=True)

    bm = legacy._user_data(email, "bookmarks")
    kinds = {}
    for it in (bm.get("items") or {}).values():
        if isinstance(it, dict):
            kinds[it.get("kind", "?")] = kinds.get(it.get("kind", "?"), 0) + 1

    return {
        "user": target,
        "summary": {
            "cards": {"n": len(cards), "due": due},
            "mcq": {"answered": len(mcq), "attempts": attempts, "correct": correct, "wrong": wrong},
            "notes": {"started": len(notes), "read": read},
            "streak": streak, "last_active": active[0] if active else "",
            "days_active": len(active), "bookmarks": kinds,
        },
        "cards": {k: (v.get("d", "") if isinstance(v, dict) else "") for k, v in list(cards.items())[:5000]},
        "mcq": {k: {"n": v.get("n", 0), "c": v.get("c", 0), "a": v.get("a")}
                for k, v in list(mcq.items())[:3000] if isinstance(v, dict)},
        "notes": {k: {"p": v.get("p", 0), "r": v.get("r", 0)}
                  for k, v in list(notes.items())[:1000] if isinstance(v, dict)},
        "activity": days14,
        "history": {d["d"]: [dict(v) for v in (hist.get(d["d"]) or {}).values()]
                    for d in days14 if hist.get(d["d"])},
        "last": p["last"],
    }


@app.post("/api/redefined/admin/user/progress")
async def redefined_admin_user_progress(request: Request, body: dict):
    """Edit one user's progress. Body: email, plus any of
       reset    [cards|mcq|notes|activity|last|bookmarks|all]
       remove   {cards|mcq|notes: [ids]}
       activity {YYYY-MM-DD: count (0 or null clears the day)}"""
    actor = _admin_or_403(request)
    email, _ = _admin_target(body.get("email"))
    data = _clean_progress(legacy._user_data(email, PROGRESS_KEY))
    did = []

    reset = body.get("reset") or []
    if isinstance(reset, str):
        reset = [reset]
    if "all" in reset:
        reset = [s for s in ADMIN_RESET_SECTIONS if s != "bookmarks"] + [s for s in reset if s == "bookmarks"]
    for sec in [s for s in reset if s in ADMIN_RESET_SECTIONS]:
        if sec == "bookmarks":
            legacy._save_user_data(email, "bookmarks", {"items": {}, "folders": {}})
        else:
            data[sec] = {}
            if sec == "activity":
                legacy._save_user_data(email, HISTORY_KEY, {})
        did.append(f"reset {sec}")

    remove = body.get("remove")
    if isinstance(remove, dict):
        for sec in ("cards", "mcq", "notes"):
            ids = remove.get(sec)
            if isinstance(ids, list) and ids:
                for i in ids[:5000]:
                    data[sec].pop(str(i), None)
                did.append(f"remove {min(len(ids), 5000)} {sec}")

    edits = body.get("activity")
    if isinstance(edits, dict):
        for d, n in list(edits.items())[:60]:
            if not _DATE_RE.match(str(d)):
                continue
            if n is None or int(n or 0) <= 0:
                data["activity"].pop(str(d), None)
                hist = legacy._user_data(email, HISTORY_KEY)
                if hist.pop(str(d), None) is not None:
                    legacy._save_user_data(email, HISTORY_KEY, hist)
            else:
                data["activity"][str(d)] = min(int(n), 10000)
            did.append(f"activity {d}={n}")

    legacy._save_user_data(email, PROGRESS_KEY, data)
    if did:
        _admin_audit(actor, email, "; ".join(did)[:300])
    return {"ok": True, "did": did}


# ---------------------------------------------------------------------------
# Page
# ---------------------------------------------------------------------------

@app.get("/", response_class=HTMLResponse)
async def redefined_home(request: Request):
    user = legacy._get_session_user(request)
    if not user:
        return HTMLResponse(content=legacy.LANDING_HTML)
    # The browser keeps the last catalogue on the device; this key says whose it is, so nobody is shown another person's copy.
    key = hashlib.sha256(("hc2-device|" + str(user.get("email", "")).lower()).encode("utf-8")).hexdigest()[:20]
    return HTMLResponse(content=PAGE_HTML.replace("__USER_KEY__", key))


# ECMO console trainer: one self-contained page (own nav, full screen, hash routing), so it is not an SPA view.
with open(os.path.join(PORTAL_STATIC_DIR, "ecmo.html"), encoding="utf-8") as _f:
    _ECMO_HTML = _f.read()


@app.get("/ecmo", response_class=HTMLResponse)
async def ecmo_trainer(request: Request):
    if not legacy._get_session_user(request):
        return RedirectResponse("/", status_code=302)
    return HTMLResponse(content=_ECMO_HTML)


PAGE_HTML = r"""<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>hack.CCM — Critical care, studied properly</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible+Next:wght@400;500;600&family=Atkinson+Hyperlegible+Mono:wght@400;500&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;1,8..60,400&display=swap" rel="stylesheet">
<script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css">
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"></script>
<script>(function(){var t=localStorage.getItem('hc2-theme');if(!t){t=matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light'}document.documentElement.dataset.theme=t;var f=localStorage.getItem('hc2-fs');if(f)document.documentElement.style.setProperty('--read-fs',f+'px')})();</script>
<link rel="stylesheet" href="/assets/redefined.css?v=__CSS_V__">
<meta name="abx-css" content="/assets/abx.css?v=__ABX_CSS_V__">
<meta name="js-abx" content="/assets/abx.js?v=__ABX_V__">
<meta name="js-calc" content="/assets/calculators.js?v=__CALC_V__">
<meta name="hc-user" content="__USER_KEY__">
<link rel="preload" href="/api/redefined/bootstrap" as="fetch" crossorigin>
</head>
<body>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<symbol id="i-home" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 11l9-7 9 7v9a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/></symbol>
<symbol id="i-book" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 6.5C10 5 7 4.5 3 5v14c4-.5 7 0 9 1.5 2-1.5 5-2 9-1.5V5c-4-.5-7 0-9 1.5z"/><path d="M12 6.5v14"/></symbol>
<symbol id="i-cards" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="7" width="14" height="13" rx="2"/><path d="M7 4h12a2 2 0 0 1 2 2v11"/></symbol>
<symbol id="i-quiz" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="18" height="18" rx="3"/><path d="M7 8.5l1.5 1.5L11 7.5M7 15.5l1.5 1.5L11 14.5M14 9h3M14 16h3"/></symbol>
<symbol id="i-pearl" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="8"/><circle cx="9.5" cy="9.5" r="2"/></symbol>
<symbol id="i-guide" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M9 4h6l1 2h3v15H5V6h3z"/><path d="M9 4v3h6V4M9 12l2 2 4-4M9 17h6"/></symbol>
<symbol id="i-trial" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M9 3h6M10 3v6L4.5 18.5A1.7 1.7 0 0 0 6 21h12a1.7 1.7 0 0 0 1.5-2.5L14 9V3"/><path d="M7 15h10"/></symbol>
<symbol id="i-bm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M6 3h12v18l-6-4-6 4z"/></symbol>
<symbol id="i-bmf" viewBox="0 0 24 24" fill="currentColor" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"><path d="M6 3h12v18l-6-4-6 4z"/></symbol>
<symbol id="i-search" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></symbol>
<symbol id="i-sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></symbol>
<symbol id="i-moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M20 14.5A8 8 0 0 1 9.5 4 8 8 0 1 0 20 14.5z"/></symbol>
<symbol id="i-x" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></symbol>
<symbol id="i-ext" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/></symbol>
<symbol id="i-print" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M7 9V3h10v6M7 17H4v-6a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v6h-3"/><path d="M7 14h10v7H7z"/></symbol>
<symbol id="i-left" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M15 18l-6-6 6-6"/></symbol>
<symbol id="i-right" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 18l6-6-6-6"/></symbol>
<symbol id="i-arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></symbol>
<symbol id="i-eye" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></symbol>
<symbol id="i-bolt" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M13 2L4 14h7l-1 8 9-12h-7z"/></symbol>
<symbol id="i-flame" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22c4 0 7-2.8 7-7 0-3.5-2.5-6-4-8-.5 2-1.5 3-3 3 .5-3-1-6-4-8 0 4-5 6.5-5 13 0 4.2 4 7 9 7z"/></symbol>
<symbol id="i-check" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></symbol>
<symbol id="i-flag" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M5 21V4M5 4h11l-2 4 2 4H5"/></symbol>
<symbol id="i-shuffle" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M16 3h5v5M4 20L21 3M21 16v5h-5M15 15l6 6M4 4l5 5"/></symbol>
<symbol id="i-info" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.5v.5"/></symbol>
<symbol id="i-msg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12a8 8 0 0 1-11.8 7L3 21l2-6.2A8 8 0 1 1 21 12z"/></symbol>
<symbol id="i-logout" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M9 21H5a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1h4M16 17l5-5-5-5M21 12H9"/></symbol>
<symbol id="i-clock" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></symbol>
<symbol id="i-text" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M4 18L9 6l5 12M5.8 14h6.4M15 18l3-7 3 7M16 16h4"/></symbol>
<symbol id="i-list" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M8 6h13M8 12h13M8 18h13M3.5 6h.01M3.5 12h.01M3.5 18h.01"/></symbol>
<symbol id="i-outline" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 5h18M9 12h12M9 19h12M5 8v11M5 12h2M5 19h2"/></symbol>
<symbol id="i-grid" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/></symbol>
<symbol id="i-cal" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="17" rx="2"/><path d="M8 2v4M16 2v4M3 10h18M9 16l2 2 4-4"/></symbol>
<symbol id="i-repeat" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M17 2l4 4-4 4"/><path d="M3 11V9a3 3 0 0 1 3-3h15"/><path d="M7 22l-4-4 4-4"/><path d="M21 13v2a3 3 0 0 1-3 3H3"/></symbol>
<symbol id="i-users" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c.6-3.6 3.2-5.5 6.5-5.5s5.9 1.9 6.5 5.5"/><path d="M16 4.6a3.5 3.5 0 0 1 0 6.8M18 14.8c2 .7 3.2 2.4 3.5 5.2"/></symbol>
<symbol id="i-menu" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M4 6h16M4 12h16M4 18h16"/></symbol>
<symbol id="i-calc" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8.5 7h7M8.5 12h.01M12 12h.01M15.5 12h.01M8.5 16h.01M12 16h.01M15.5 16h.01"/></symbol>
</defs></svg>

<div class="readbar" id="readbar"></div>
<div class="shell">
  <aside class="rail" aria-label="Primary">
    <a class="brand" href="?v=today" data-go="today">
      <span class="brand-mark" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M2 13h4l2-4 3 9 3-13 2.5 8H22"/></svg></span>
      <span class="brand-name">hack.CCM <span>study</span></span>
    </a>
    <nav id="nav" aria-busy="true"><i class="skel" style="display:block;height:34px;margin:6px 4px;width:78%"></i><i class="skel" style="display:block;height:34px;margin:6px 4px;width:64%"></i><i class="skel" style="display:block;height:34px;margin:6px 4px;width:70%"></i><i class="skel" style="display:block;height:34px;margin:6px 4px;width:58%"></i><i class="skel" style="display:block;height:34px;margin:6px 4px;width:72%"></i><i class="skel" style="display:block;height:34px;margin:6px 4px;width:66%"></i></nav>
    <div class="rail-foot">
      <button class="nav-btn" data-act="calc"><svg class="i"><use href="#i-calc"/></svg>Calculators</button>
    <button class="nav-btn" data-act="about"><svg class="i"><use href="#i-info"/></svg>About</button>
      <button class="nav-btn" data-act="feedback"><svg class="i"><use href="#i-msg"/></svg>Send feedback</button>
      <button class="nav-btn" data-act="logout" id="logoutBtn"><svg class="i"><use href="#i-logout"/></svg>Sign out</button>
    </div>
  </aside>
  <div class="main">
    <header class="topbar" id="topbar">
      <button class="icon-btn menu-btn" data-act="menu" id="menuBtn" aria-label="Open menu" aria-expanded="false" aria-controls="drawer"><svg class="i"><use href="#i-menu"/></svg></button>
      <button class="search-trigger" data-act="palette" aria-label="Search everything"><svg class="i"><use href="#i-search"/></svg><span>Search</span><span class="kbd">Ctrl K</span></button>
      <div class="top-actions">
        <button class="icon-btn" id="calcBtn" data-act="calc" aria-label="Calculators" aria-haspopup="dialog" title="Calculators (C)"><svg class="i"><use href="#i-calc"/></svg></button>
        <button class="icon-btn" id="themeBtn" aria-label="Toggle dark mode"></button>
        <button class="avatar" id="avatar" aria-label="Account" aria-haspopup="menu" aria-expanded="false">?</button>
      </div>
    </header>
    <main class="content" id="view" tabindex="-1" aria-busy="true"><div class="skelv" id="skel" role="status" aria-label="Loading">
      <div class="sh"><div style="display:flex;flex-direction:column;gap:10px;flex:1;min-width:200px"><i class="skel" style="width:140px;height:14px"></i><i class="skel" style="width:min(180px,60%);height:40px"></i></div></div>
      <i class="skel" style="height:228px;border-radius:14px"></i>
      <p class="skelnote" id="skelNote" aria-live="polite"></p>
      <div class="sg"><div class="card sc"><i class="skel" style="width:90px;height:12px"></i><i class="skel" style="width:75%;height:26px"></i><i class="skel" style="width:60%;height:10px"></i></div><div class="card sc"><i class="skel" style="width:80px;height:12px"></i><i class="skel" style="width:56px;height:44px"></i><i class="skel" style="width:70%;height:10px"></i></div><div class="card sc"><i class="skel" style="width:80px;height:12px"></i><i class="skel" style="width:56px;height:44px"></i><i class="skel" style="width:70%;height:10px"></i></div></div>
      <div class="card sr"><i class="skel" style="width:100%;height:16px"></i><i class="skel" style="width:92%;height:16px"></i><i class="skel" style="width:84%;height:16px"></i></div>
    </div></main>
  </div>
</div>
<nav class="tabbar" id="tabbar" aria-label="Primary"></nav>

<div class="scrim" id="scrim"></div>
<aside class="drawer" id="drawer" role="dialog" aria-modal="true" aria-label="Menu">
  <div class="drawer-top">
    <a class="brand" href="?v=today" data-go="today"><span class="brand-mark" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M2 13h4l2-4 3 9 3-13 2.5 8H22"/></svg></span><span class="brand-name">hack.CCM <span>study</span></span></a>
    <button class="icon-btn" data-act="closeDrawer" id="drawerClose" aria-label="Close menu"><svg class="i"><use href="#i-x"/></svg></button>
  </div>
  <nav id="drawerNav" aria-label="Menu"></nav>
  <div class="rail-foot">
    <button class="nav-btn" data-act="calc"><svg class="i"><use href="#i-calc"/></svg>Calculators</button>
    <button class="nav-btn" data-act="about"><svg class="i"><use href="#i-info"/></svg>About</button>
    <button class="nav-btn" data-act="feedback"><svg class="i"><use href="#i-msg"/></svg>Send feedback</button>
    <button class="nav-btn" data-act="theme" id="themeBtn2"></button>
    <button class="nav-btn" data-act="logout" id="logoutBtn2"><svg class="i"><use href="#i-logout"/></svg>Sign out</button>
  </div>
</aside>
<aside class="reader" id="reader" role="dialog" aria-modal="true" aria-label="Reader">
  <div class="reader-top" id="readerTop"></div>
  <div class="reader-body" id="readerBody"></div>
</aside>
<div class="palette card" id="palette" role="dialog" aria-modal="true" aria-label="Search">
  <label class="input"><svg class="i"><use href="#i-search"/></svg><input id="palInput" placeholder="Search" autocomplete="off" aria-label="Search"><span class="kbd">Esc</span></label>
  <div class="pal-res" id="palRes" role="listbox"></div>
  <div class="pal-foot"><span>↑↓ move</span><span>↵ open</span><span>/ or Ctrl K anywhere</span></div>
</div>
<div class="modal" id="modal" role="dialog" aria-modal="true"><div class="card"><div class="mb prose" id="modalBody"></div><div class="mf" id="modalFoot"></div></div></div>
<div class="acct" id="acctMenu" role="menu" aria-label="Account"></div>
<div class="calc-ov" id="calc" role="dialog" aria-modal="true" aria-label="Calculators" hidden>
  <div class="calc-bd" data-act="calcClose"></div>
  <div class="calc-box card" id="calcBox"></div>
</div>
<div class="toast" id="toast" role="status" aria-live="polite"></div>

<script src="/assets/practical-art.js?v=__ART_V__"></script>
<script src="/assets/redefined.js?v=__JS_V__"></script>
</body>
</html>
"""


# Page CSS/JS live in portal_static/ so browsers and Vercel's edge can cache them.
# The ?v= content hash changes whenever a file changes, so the long cache is safe.
_ASSET_TYPES = {"redefined.css": "text/css; charset=utf-8", "redefined.js": "text/javascript; charset=utf-8",
                "calculators.js": "text/javascript; charset=utf-8", "practical-art.js": "text/javascript; charset=utf-8",
                "abx.js": "text/javascript; charset=utf-8", "abx.css": "text/css; charset=utf-8"}
_ASSETS = {}
for _name, _ctype in _ASSET_TYPES.items():
    with open(os.path.join(PORTAL_STATIC_DIR, _name), "rb") as _f:
        _body = _f.read()
    _ASSETS[_name] = (_body, _ctype, hashlib.sha256(_body).hexdigest()[:12])
PAGE_HTML = (PAGE_HTML.replace("__CSS_V__", _ASSETS["redefined.css"][2])
             .replace("__JS_V__", _ASSETS["redefined.js"][2])
             .replace("__CALC_V__", _ASSETS["calculators.js"][2])
             .replace("__ART_V__", _ASSETS["practical-art.js"][2])
             .replace("__ABX_V__", _ASSETS["abx.js"][2])
             .replace("__ABX_CSS_V__", _ASSETS["abx.css"][2]))


@app.get("/assets/{name}")
async def portal_asset(name: str, v: str = ""):
    asset = _ASSETS.get(name)
    if not asset:
        raise HTTPException(status_code=404, detail="Not found")
    body, ctype, digest = asset
    cache = ("public, max-age=31536000, s-maxage=31536000, immutable" if v == digest
             else "public, max-age=0, must-revalidate")
    return Response(content=body, media_type=ctype, headers={"Cache-Control": cache})
