"""Content routes: summaries, print export, search, pearls, trials, favicon."""

import os
import json
import re
import html
from fastapi import Request, Response, HTTPException
from fastapi.responses import HTMLResponse, JSONResponse

from portal.auth import _get_session_user, _require_feature, _user_has_feature
from portal.loaders import (find_unified_trial, load_condensed_trial, load_condensed_trial_index, load_pearls,
                            load_trial_index, load_unified_trial, load_unified_trial_index, unified_trial_visible)
from portal.render import extract_metadata, extract_search_text, format_new_schema_as_markdown, render_printable
from portal.settings import ESBICM_INDEX_PATH, OUTPUT_DIR


from fastapi import APIRouter

router = APIRouter()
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
        for root, dirs, files in os.walk(OUTPUT_DIR):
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
    feature = "theory" if kind == "note" else "papers"
    _require_feature(user, feature)
    the_title = ""
    meta_html = ""
    content = ""
    kind_label = "Print Friendly"
    try:
        if kind == "note":
            note = None
            base = os.path.join(OUTPUT_DIR, "Theory MDs")
            if os.path.isdir(base):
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
                for root, dirs, files in os.walk(OUTPUT_DIR):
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
        for root, dirs, files in os.walk(OUTPUT_DIR):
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


@router.get("/api/trials/stats")
async def get_trials_stats(request: Request):
    user = _get_session_user(request)
    if not user:
        raise HTTPException(status_code=401, detail="Login required")
    _require_feature(user, "trials")
    idx = load_trial_index()
    counts = {}
    for t in idx:
        sp = t.get("specialty", "Other")
        counts[sp] = counts.get(sp, 0) + 1
    return {"stats": counts}


@router.get("/api/trials")
async def get_trials(
    request: Request,
    specialty: str = "",
    result_category: str = "",
    trial_type: str = "",
    q: str = "",
    page: int = 1,
    limit: int = 50
):
    user = _get_session_user(request)
    if not user:
        raise HTTPException(status_code=401, detail="Login required")
    _require_feature(user, "trials")
    idx = load_trial_index()
    filtered = []
    for t in idx:
        if specialty and t.get("specialty", "") != specialty:
            continue
        if result_category and t.get("result_category", "") != result_category:
            continue
        if trial_type and t.get("trial_type", "") != trial_type:
            continue
        if q and q.lower() not in t.get("trial_name", "").lower() and q.lower() not in t.get("one_liner", "").lower():
            continue
        filtered.append(t)
    total = len(filtered)
    start = (page - 1) * limit
    end = start + limit
    return {
        "trials": filtered[start:end],
        "total": total,
        "page": page,
        "totalPages": (total + limit - 1) // limit if limit > 0 else 1
    }


@router.get("/api/trial/{slug}")
async def get_trial(request: Request, slug: str):
    """Unified trial record (hackccm.trial/v1) by unified id or legacy ESBICM slug.
    Falls back to the legacy ESBICM file only while the unified store is not built."""
    user = _get_session_user(request)
    if not user:
        raise HTTPException(status_code=401, detail="Login required")
    if load_unified_trial_index():
        row = find_unified_trial(slug)
        if not row:
            return JSONResponse(status_code=404, content={"error": f"Trial not found: {slug}"})
        if not unified_trial_visible(row, _user_has_feature(user, "trials"), _user_has_feature(user, "condensed_trials")):
            raise HTTPException(status_code=403, detail="Feature 'trials' is not enabled for this account")
        rec = load_unified_trial(row)
        if rec is None:
            return JSONResponse(status_code=404, content={"error": f"Trial file not found: {row.get('path', '')}"})
        return rec
    _require_feature(user, "trials")
    idx = load_trial_index()
    match = None
    for t in idx:
        if t.get("slug", "") == slug:
            match = t
            break
    if not match:
        return JSONResponse(status_code=404, content={"error": f"Trial not found: {slug}"})
    file_path = match.get("file_path", "")
    # index file_path is relative to the raw-trials root (archive/trials_raw), the parent of the ESBICM dir
    target = os.path.join(os.path.dirname(os.path.dirname(ESBICM_INDEX_PATH)), file_path)
    if not os.path.exists(target):
        return JSONResponse(status_code=404, content={"error": f"Trial file not found: {file_path}"})
    try:
        with open(target, "r", encoding="utf-8") as f:
            payload = json.load(f)
        return payload
    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})


@router.get("/api/condensed-trials")
async def get_condensed_trials(request: Request, system: str = ""):
    user = _get_session_user(request)
    if not user:
        raise HTTPException(status_code=401, detail="Login required")
    _require_feature(user, "condensed_trials")
    idx = load_condensed_trial_index()
    if system:
        idx = [c for c in idx if c["system"] == system]
    return {"trials": idx}


@router.get("/api/condensed-trial/{system}/{name}")
async def get_condensed_trial(request: Request, system: str, name: str):
    user = _get_session_user(request)
    if not user:
        raise HTTPException(status_code=401, detail="Login required")
    _require_feature(user, "condensed_trials")
    from urllib.parse import unquote
    system = unquote(system)
    name = unquote(name)
    payload = load_condensed_trial(system, name)
    if payload is None:
        return JSONResponse(status_code=404, content={"error": f"Condensed trial not found: {system}/{name}"})
    return payload
