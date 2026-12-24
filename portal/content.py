"""Content routes: summaries, print export, search, pearls, trials, favicon."""

import os
import json
import re
import html
from fastapi import Request, Response, HTTPException
from fastapi.responses import HTMLResponse, JSONResponse

from portal.auth import _get_session_user, _require_feature, _user_has_feature
from portal.loaders import find_unified_trial, load_pearls, load_theory_notes, load_unified_trial, unified_trial_visible
from portal.render import extract_metadata, extract_search_text, format_new_schema_as_markdown, render_printable
from portal.settings import OUTPUT_DIR


from fastapi import APIRouter

router = APIRouter()


def _walk_output():
    """os.walk over output_files/ without the unified trial store (output_files/trials): trial records
    are not summaries, so they stay out of the summary lookups and /api/search (R10)."""
    for root, dirs, files in os.walk(OUTPUT_DIR):
        if root == OUTPUT_DIR:
            dirs[:] = [d for d in dirs if d != "trials"]
        yield root, dirs, files

@router.get("/favicon.ico")
async def favicon():
    return Response(status_code=204)


@router.get("/api/summary")
async def get_json_summary(request: Request, file_name: str, system: str = "General", type: str = "Unclassified"):
    user = _get_session_user(request)
    if not user:
        raise HTTPException(status_code=401, detail="Login required")
    _require_feature(user, "papers")
    base_name = os.path.splitext(file_name)[0]
    clean_system = "".join(x for x in str(system) if x.isalnum() or x in "._- ").strip()
    clean_type = "".join(x for x in str(type) if x.isalnum() or x in "._- ").strip()
    target = os.path.join(OUTPUT_DIR, clean_system, clean_type, f"{base_name}.json")
    if not os.path.exists(target):
        for root, dirs, files in _walk_output():
            if f"{base_name}.json" in files:
                target = os.path.join(root, f"{base_name}.json")
                break
    if not os.path.exists(target):
        return JSONResponse(status_code=404, content={"error": f"Summary not found: {base_name}.json"})
    try:
        with open(target, "r", encoding="utf-8") as f:
            payload = json.load(f)
        content = payload.get("clinical_summary_markdown", "")
        authors = payload.get("primary_authors", "")
        if not content:
            content = format_new_schema_as_markdown(payload)
        if not authors:
            authors = payload.get("authors", "")
        if not authors:
            issuing = payload.get("issuing_bodies", [])
            if issuing:
                authors = ", ".join(issuing)
        if not authors:
            authors = "Unknown Authors"
        return {
            "content": content,
            "authors": authors,
            "key_pearls": payload.get("key_pearls", []),
            "recommendations": payload.get("recommendation_blocks", []),
        }
    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})


@router.get("/export/print")
async def export_print(request: Request, kind: str = "paper", file_name: str = "", title: str = ""):
    user = _get_session_user(request)
    if not user:
        raise HTTPException(status_code=401, detail="Login required")
    feature = {"note": "theory", "guideline": "guidelines"}.get(kind, "papers")
    _require_feature(user, feature)
    the_title = ""
    meta_html = ""
    content = ""
    kind_label = "Print Friendly"
    try:
        if kind == "guideline":            # interactive page; sandboxed (no portal cookies) because it carries its own script
            from portal import guidelines
            page = guidelines.print_html(guidelines.find(file_name))
            if page is not None:
                return HTMLResponse(content=page, headers={"Content-Security-Policy": "sandbox allow-scripts allow-modals allow-popups"})
        if kind == "note":
            note = None
            from portal import bundles
            if bundles.enabled():              # NOTE_BUNDLES=1: bundle notes, incl. ids of notes retired into one
                fid = bundles.alias_map().get(file_name, file_name)
                for n in load_theory_notes():
                    if n.get("uid") and (n.get("id") == fid or n.get("rel") == fid):
                        note = {"md": n["md"]}
                        break
            base = os.path.join(OUTPUT_DIR, "Theory MDs")
            if not note and os.path.isdir(base):
                for root, dirs, files in os.walk(base):
                    if file_name in files:
                        try:
                            with open(os.path.join(root, file_name), "r", encoding="utf-8", errors="replace") as f:
                                note = {"md": f.read()}
                        except Exception:
                            pass
                        break
            if not note:
                return JSONResponse(status_code=404, content={"error": f"Note not found: {file_name}"})
            content = note["md"]
            stem = os.path.splitext(file_name)[0].replace("_", " ")
            m = re.search(r"^\s*#{1,6}\s+(.+?)\s*$", content, re.M)
            t = m.group(1).strip() if m else stem
            title_label = title or t
            meta_html = f"<span>{html.escape(title or t)}</span>"
            kind_label = "Theory Topic"
        else:
            base_name = os.path.splitext(file_name)[0]
            clean_system = "".join(x for x in str(request.query_params.get("system", "General")) if x.isalnum() or x in "._- ").strip()
            clean_type = "".join(x for x in str(request.query_params.get("type", "Other")) if x.isalnum() or x in "._- ").strip()
            target = os.path.join(OUTPUT_DIR, clean_system, clean_type, f"{base_name}.json")
            if not os.path.exists(target):
                for root, dirs, files in _walk_output():
                    if f"{base_name}.json" in files:
                        target = os.path.join(root, f"{base_name}.json")
                        break
            if not os.path.exists(target):
                return JSONResponse(status_code=404, content={"error": f"Summary not found: {base_name}.json"})
            with open(target, "r", encoding="utf-8") as f:
                payload = json.load(f)
            content = payload.get("clinical_summary_markdown", "") or format_new_schema_as_markdown(payload)
            title_label = payload.get("title") or base_name
            authors = payload.get("primary_authors") or payload.get("authors") or ""
            if not authors:
                issuing = payload.get("issuing_bodies", [])
                if issuing:
                    authors = ", ".join(issuing)
            meta = []
            if authors:
                meta.append(html.escape(authors))
            if payload.get("journal"):
                meta.append(html.escape(str(payload["journal"])))
            if payload.get("year"):
                meta.append(html.escape(str(payload["year"])))
            meta_html = " &middot; ".join(meta)
            kind_label = "Guideline" if str(payload.get("doc_type", "")).lower() == "guideline" else "Paper"
        return HTMLResponse(content=render_printable(title_label, meta_html, content, kind_label))
    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})


@router.get("/api/search")
async def search_summaries(request: Request, q: str = ""):
    user = _get_session_user(request)
    if not user:
        raise HTTPException(status_code=401, detail="Login required")
    _require_feature(user, "search")
    if not q.strip():
        return {"matches": []}
    query = q.strip().lower()
    results = []
    if os.path.exists(OUTPUT_DIR):
        for root, dirs, files in _walk_output():
            for fname in files:
                if not fname.endswith(".json"):
                    continue
                try:
                    fpath = os.path.join(root, fname)
                    with open(fpath, "r", encoding="utf-8") as f:
                        payload = json.load(f)
                    search_text = extract_search_text(payload)
                    if query in search_text:
                        title, system, article_type, journal = extract_metadata(payload)
                        results.append({"file_name": fname, "title": title, "system": system or "Other", "type": article_type or "Other", "journal": journal})
                except Exception:
                    continue
    return {"matches": results}


@router.get("/api/pearls")
async def get_pearls(request: Request, q: str = "", system: str = "", type: str = "", page: int = 1, limit: int = 50):
    user = _get_session_user(request)
    if not user:
        raise HTTPException(status_code=401, detail="Login required")
    _require_feature(user, "pearls")
    pearls = load_pearls()
    filtered = []
    for p in pearls:
        if q and q.lower() not in str(p.get("pearl", "")).lower() and q.lower() not in str(p.get("source_paper", "")).lower():
            continue
        if system and p.get("system", "") != system:
            continue
        if type and p.get("type", "") != type:
            continue
        filtered.append(p)
    total = len(filtered)
    start = (page - 1) * limit
    end = start + limit
    return {"pearls": filtered[start:end], "total": total, "page": page, "totalPages": (total + limit - 1) // limit if limit > 0 else 1}


@router.get("/api/trial/{slug}")
async def get_trial(request: Request, slug: str):
    """Unified trial record (hackccm.trial/v1) by unified id or legacy ESBICM slug/alias."""
    user = _get_session_user(request)
    if not user:
        raise HTTPException(status_code=401, detail="Login required")
    row = find_unified_trial(slug)
    if not row:
        return JSONResponse(status_code=404, content={"error": f"Trial not found: {slug}"})
    if not unified_trial_visible(row, _user_has_feature(user, "trials"), bool(user.get("is_admin"))):
        raise HTTPException(status_code=403, detail="Feature 'trials' is not enabled for this account")
    rec = load_unified_trial(row)
    if rec is None:
        return JSONResponse(status_code=404, content={"error": f"Trial file not found: {row.get('path', '')}"})
    return rec

