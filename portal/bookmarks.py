"""Per-user bookmarks and folders: /api/bookmarks*."""

import secrets
from datetime import datetime
from fastapi import Request, HTTPException

from portal.auth import BOOKMARKS_MAX_FOLDERS, BOOKMARKS_MAX_ITEMS, _bookmark_item, _get_session_user, _require_feature, _save_user_data, _user_data


from fastapi import APIRouter

router = APIRouter()
# =====================================================================
# BOOKMARKS (per-user, stored in KV under user:{email}:bookmarks)
# =====================================================================

@router.get("/api/bookmarks")
async def api_bookmarks_list(request: Request):
    user = _get_session_user(request)
    if not user:
        raise HTTPException(status_code=401, detail="Login required")
    _require_feature(user, "bookmarks")
    from portal import bundles
    return bundles.remap_bookmarks(_user_data(user["email"], "bookmarks"))

@router.post("/api/bookmarks")
async def api_bookmarks_add(request: Request, body: dict):
    user = _get_session_user(request)
    if not user:
        raise HTTPException(status_code=401, detail="Login required")
    _require_feature(user, "bookmarks")
    email = user["email"]
    data = _user_data(email, "bookmarks")
    items = data.setdefault("items", {})
    folders = data.setdefault("folders", {})
    ref = str(body.get("ref", "")).strip()
    if not ref or len(ref) > 300:
        raise HTTPException(400, "Valid bookmark ref required")
    existing = items.get(ref)
    if existing is None and len(items) >= BOOKMARKS_MAX_ITEMS:
        raise HTTPException(400, f"Bookmark limit reached ({BOOKMARKS_MAX_ITEMS})")
    item = _bookmark_item(body, existing)
    folder = item.get("folder")
    if folder and folder not in folders:
        item["folder"] = None
    items[ref] = item
    _save_user_data(email, "bookmarks", data)
    return {"ok": True, "item": item}

@router.patch("/api/bookmarks")
async def api_bookmarks_update(request: Request, body: dict):
    user = _get_session_user(request)
    if not user:
        raise HTTPException(status_code=401, detail="Login required")
    _require_feature(user, "bookmarks")
    email = user["email"]
    ref = str(body.get("ref", "")).strip()
    if not ref:
        raise HTTPException(400, "Bookmark ref required")
    data = _user_data(email, "bookmarks")
    items = data.setdefault("items", {})
    existing = items.get(ref)
    if existing is None:
        raise HTTPException(404, "Bookmark not found")
    item = _bookmark_item(body, existing)
    folders = data.setdefault("folders", {})
    if item.get("folder") and item["folder"] not in folders:
        item["folder"] = None
    items[ref] = item
    _save_user_data(email, "bookmarks", data)
    return {"ok": True, "item": item}

@router.delete("/api/bookmarks")
async def api_bookmarks_delete(request: Request, ref: str = ""):
    user = _get_session_user(request)
    if not user:
        raise HTTPException(status_code=401, detail="Login required")
    _require_feature(user, "bookmarks")
    email = user["email"]
    data = _user_data(email, "bookmarks")
    items = data.setdefault("items", {})
    if ref in items:
        del items[ref]
        _save_user_data(email, "bookmarks", data)
    return {"ok": True}

@router.post("/api/bookmarks/folders")
async def api_bookmarks_folder_add(request: Request, body: dict):
    user = _get_session_user(request)
    if not user:
        raise HTTPException(status_code=401, detail="Login required")
    _require_feature(user, "bookmarks")
    email = user["email"]
    name = str(body.get("name", "")).strip()[:60]
    if not name:
        raise HTTPException(400, "Folder name required")
    data = _user_data(email, "bookmarks")
    folders = data.setdefault("folders", {})
    if len(folders) >= BOOKMARKS_MAX_FOLDERS:
        raise HTTPException(400, f"Folder limit reached ({BOOKMARKS_MAX_FOLDERS})")
    fid = "f" + secrets.token_hex(4)
    folder = {
        "name": name,
        "color": str(body.get("color", ""))[:20] or "#E8B778",
        "created_at": datetime.utcnow().isoformat(),
    }
    folders[fid] = folder
    _save_user_data(email, "bookmarks", data)
    return {"ok": True, "id": fid, "folder": folder}

@router.patch("/api/bookmarks/folders")
async def api_bookmarks_folder_update(request: Request, body: dict):
    user = _get_session_user(request)
    if not user:
        raise HTTPException(status_code=401, detail="Login required")
    _require_feature(user, "bookmarks")
    email = user["email"]
    fid = str(body.get("id", "")).strip()
    data = _user_data(email, "bookmarks")
    folders = data.setdefault("folders", {})
    folder = folders.get(fid)
    if folder is None:
        raise HTTPException(404, "Folder not found")
    if body.get("name") is not None:
        name = str(body["name"]).strip()[:60]
        if not name:
            raise HTTPException(400, "Folder name required")
        folder["name"] = name
    if body.get("color") is not None:
        folder["color"] = str(body["color"])[:20] or "#E8B778"
    _save_user_data(email, "bookmarks", data)
    return {"ok": True, "folder": folder}

@router.delete("/api/bookmarks/folders")
async def api_bookmarks_folder_delete(request: Request, ref: str = ""):
    user = _get_session_user(request)
    if not user:
        raise HTTPException(status_code=401, detail="Login required")
    _require_feature(user, "bookmarks")
    email = user["email"]
    data = _user_data(email, "bookmarks")
    folders = data.setdefault("folders", {})
    items = data.setdefault("items", {})
    if ref in folders:
        del folders[ref]
        for item in items.values():
            if item.get("folder") == ref:
                item["folder"] = None
        _save_user_data(email, "bookmarks", data)
    return {"ok": True}
