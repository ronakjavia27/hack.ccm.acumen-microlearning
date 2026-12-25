"""Portal auth: password hashing, sessions, local-dev login, feature flags, per-user KV data,
and the /api/signup|login|logout|me|debug + /api/admin/users* routes."""

import os
import re
import secrets
import hashlib
from datetime import datetime
from fastapi import Request, Response, HTTPException
from fastapi.responses import JSONResponse



from fastapi import APIRouter

router = APIRouter()
# =====================================================================
# AUTHENTICATION
# =====================================================================

SESSION_COOKIE_NAME = "hackccm_sess"
_EMAIL_RE = re.compile(r"[^\s@/\\]+@[^\s@/\\]+")
SESSION_MAX_AGE = 2592000  # 30 days
COOKIE_SECURE = os.environ.get("VERCEL", "").lower() == "1"

from acumen_core.kv import kv_get as _kv_get, kv_set as _kv_set, kv_delete as _kv_delete, kv_scan as _kv_scan, KVUnavailable

# =====================================================================

# ---- Password hashing (stdlib only) ----
def _hash_password(password):
    salt = os.urandom(16)
    h = hashlib.sha256(salt + password.encode("utf-8")).hexdigest()
    return f"$sha256${salt.hex()}${h}"

def _verify_password(password, pw_hash):
    if not pw_hash or not pw_hash.startswith("$sha256$"):
        return False
    parts = pw_hash.split("$")
    if len(parts) != 4:
        return False
    try:
        salt = bytes.fromhex(parts[2])
        h = hashlib.sha256(salt + password.encode("utf-8")).hexdigest()
        return h == parts[3]
    except (ValueError, IndexError):
        return False

def _session_id():
    return secrets.token_urlsafe(32)

# ---- Local dev: bypass login entirely ----
# On Vercel (VERCEL=1) login is required. When running locally, auto-login
# as the local admin account so the login page never blocks local use.
LOCAL_DEV_MODE = os.environ.get("VERCEL", "").strip().lower() != "1"

def _local_dev_login():
    """Auto-create/resolve the local admin. Returns (user, session_id)."""
    email = "admin@gmail.com"
    user = _kv_get(f"auth:users:{email}")
    if not user:
        user = {
            "email": email,
            "first_name": "Admin",
            "last_name": "",
            "workplace": "",
            "city": "",
            "password_hash": _hash_password("admin@admin"),
            "created_at": datetime.utcnow().isoformat(),
            "features": {},
            "is_admin": True,
        }
        _kv_set(f"auth:users:{email}", user)
    sid = _session_id()
    _kv_set(f"auth:session:{sid}", {"email": email, "created_at": datetime.utcnow().isoformat()}, ttl=SESSION_MAX_AGE)
    return user, sid

# ---- Auth helpers ----
FEATURE_FLAGS = ["guidelines", "pearls", "trials", "trials_detail", "search", "bookmarks", "theory"]

DEFAULT_FEATURE_STATES = {
    "theory": False,
}

def _get_session_user(request):
    sid = request.cookies.get(SESSION_COOKIE_NAME)
    if not sid:
        if LOCAL_DEV_MODE:
            return _local_dev_login()[0]
        return None
    sess = _kv_get(f"auth:session:{sid}")
    if not sess:
        if LOCAL_DEV_MODE:
            return _local_dev_login()[0]
        return None
    return _kv_get(f"auth:users:{sess.get('email')}")

async def _require_user(request: Request, response: Response):
    user = _get_session_user(request)
    if not user:
        response.delete_cookie(SESSION_COOKIE_NAME)
        raise HTTPException(status_code=401, detail="Login required")
    return user

def _access_defaults():
    d = _kv_get("auth:access_defaults")
    if d is None:
        d = {}
        _kv_set("auth:access_defaults", d)
    return {f: d.get(f, DEFAULT_FEATURE_STATES.get(f, True)) for f in FEATURE_FLAGS}

def _user_has_feature(user, feature):
    if user.get("is_admin"):
        return True
    defaults = _access_defaults()
    overrides = user.get("features", {}) or {}
    return {**defaults, **overrides}.get(feature, False)


def _require_feature(user, feature):
    if not _user_has_feature(user, feature):
        raise HTTPException(status_code=403, detail=f"Feature '{feature}' is not enabled for this account")


def _require_admin(user):
    if not user or not user.get("is_admin"):
        raise HTTPException(status_code=403, detail="Admin access required")

# ---- Per-user data (bookmarks now; history/notes/prefs later) ----
BOOKMARKS_MAX_ITEMS = 500
BOOKMARKS_MAX_FOLDERS = 10
BOOKMARK_KINDS = ("guideline", "pearl", "trial", "condensed", "flashcard", "note")

def _user_data(email, key, default=None):
    data = _kv_get(f"user:{email}:{key}")
    if data is None or not isinstance(data, dict):
        return default if default is not None else {}
    return data

def _save_user_data(email, key, data):
    if not isinstance(data, dict):
        return False
    return _kv_set(f"user:{email}:{key}", data)

def _clean_tags(tags):
    if not isinstance(tags, list):
        return []
    out = []
    for t in tags[:20]:
        s = str(t).strip().strip("#").strip()
        if s and len(s) <= 40 and s not in out:
            out.append(s)
    return out

def _bookmark_item(body, existing=None):
    item = dict(existing or {})
    kind = str(body.get("kind", item.get("kind", ""))).strip().lower()
    ref = str(body.get("ref", item.get("ref", ""))).strip()
    if kind not in BOOKMARK_KINDS:
        raise HTTPException(400, f"Invalid bookmark kind '{kind}'")
    if not ref or len(ref) > 300:
        raise HTTPException(400, "Valid bookmark ref required")
    if existing is None:
        item.update({
            "ref": ref,
            "kind": kind,
            "title": str(body.get("title", ""))[:600] or ref,
            "system": str(body.get("system", ""))[:80],
            "type": str(body.get("type", ""))[:40],
            "locator": body.get("locator") if isinstance(body.get("locator"), dict) else {},
            "added_at": datetime.utcnow().isoformat(),
        })
    else:
        item["ref"] = ref
        if body.get("title"):
            item["title"] = str(body["title"])[:600]
        if body.get("system") is not None:
            item["system"] = str(body["system"])[:80]
        if body.get("type") is not None:
            item["type"] = str(body["type"])[:40]
    if "folder" in body:
        item["folder"] = body.get("folder") or None
    if "tags" in body:
        item["tags"] = _clean_tags(body.get("tags"))
    return item

# =====================================================================
# API ENDPOINTS
# =====================================================================

@router.get("/api/debug")
async def api_debug():
    from acumen_core import kv as _kvmod
    return {"kv_backend": _kvmod.kv_backend(), "vercel": os.environ.get("VERCEL", "")}

@router.post("/api/signup")
async def api_signup(body: dict, response: Response):
    try:
        email = str(body.get("email", "")).strip().lower()
        password = body.get("password", "")
        if len(email) > 254 or not _EMAIL_RE.fullmatch(email):
            raise HTTPException(400, "Valid email required")
        if len(password) < 8:
            raise HTTPException(400, "Password must be at least 8 characters")
        if _kv_get(f"auth:users:{email}"):
            raise HTTPException(409, "An account with this email already exists")
        user = {
            "email": email,
            "first_name": str(body.get("first_name", "")).strip(),
            "last_name": str(body.get("last_name", "")).strip(),
            "workplace": str(body.get("workplace", "")).strip(),
            "city": str(body.get("city", "")).strip(),
            "password_hash": _hash_password(password),
            "created_at": datetime.utcnow().isoformat(),
            "features": {},
        }
        _kv_set(f"auth:users:{email}", user)
        sid = _session_id()
        _kv_set(f"auth:session:{sid}", {"email": email, "created_at": datetime.utcnow().isoformat()}, ttl=SESSION_MAX_AGE)
        response.set_cookie(key=SESSION_COOKIE_NAME, value=sid, max_age=SESSION_MAX_AGE, httponly=True, samesite="lax", secure=COOKIE_SECURE)
        return {"ok": True, "email": email}
    except (HTTPException, KVUnavailable):
        raise
    except Exception as e:
        print(f"[auth] signup failed: {type(e).__name__}")
        return JSONResponse(status_code=500, content={"detail": "Something went wrong. Please try again."})

@router.post("/api/login")
async def api_login(body: dict, response: Response):
    try:
        email = str(body.get("email", "")).strip().lower()
        password = body.get("password", "")
        if not email or not password:
            raise HTTPException(400, "Email and password required")
        user = _kv_get(f"auth:users:{email}")
        if not user or not isinstance(user, dict):
            raise HTTPException(401, "Invalid email or password")
        pwh = user.get("password_hash")
        if not pwh:
            raise HTTPException(401, "Invalid email or password")
        if not _verify_password(password, pwh):
            raise HTTPException(401, "Invalid email or password")
        sid = _session_id()
        _kv_set(f"auth:session:{sid}", {"email": email, "created_at": datetime.utcnow().isoformat()}, ttl=SESSION_MAX_AGE)
        response.set_cookie(key=SESSION_COOKIE_NAME, value=sid, max_age=SESSION_MAX_AGE, httponly=True, samesite="lax", secure=COOKIE_SECURE)
        return {"ok": True, "email": email}
    except (HTTPException, KVUnavailable):
        raise
    except Exception as e:
        print(f"[auth] login failed: {type(e).__name__}")
        return JSONResponse(status_code=500, content={"detail": "Something went wrong. Please try again."})

@router.post("/api/logout")
async def api_logout(request: Request, response: Response):
    sid = request.cookies.get(SESSION_COOKIE_NAME)
    if sid:
        _kv_delete(f"auth:session:{sid}")
    response.delete_cookie(SESSION_COOKIE_NAME)
    return {"ok": True}

@router.get("/api/me")
async def api_me(request: Request):
    user = _get_session_user(request)
    if not user:
        return {"authenticated": False}
    return {
        "authenticated": True,
        "email": user["email"],
        "first_name": user.get("first_name", ""),
        "last_name": user.get("last_name", ""),
        "workplace": user.get("workplace", ""),
        "city": user.get("city", ""),
        "is_admin": bool(user.get("is_admin")),
        "features": user.get("features", {}),
    }

# =====================================================================
# ADMIN — USER MANAGEMENT (admins only; mirrors dashboard Accounts tab)
# =====================================================================

def _admin_users_list():
    from concurrent.futures import ThreadPoolExecutor
    keys = _kv_scan("auth:users:*") or []
    if not keys:
        return []
    with ThreadPoolExecutor(max_workers=min(10, len(keys))) as pool:
        users = [u for u in pool.map(_kv_get, keys) if u]
    for u in users:
        u.pop("password_hash", None)
    users.sort(key=lambda u: u.get("created_at", ""), reverse=True)
    return users

def _admin_user_get(email: str):
    user = _kv_get(f"auth:users:{email}")
    if user:
        user.pop("password_hash", None)
    return user

def _admin_user_update(email: str, body: dict):
    user = _kv_get(f"auth:users:{email}")
    if not user:
        return None
    features = body.get("features")
    if features is not None and isinstance(features, dict):
        user["features"] = {k: bool(v) for k, v in features.items() if k in FEATURE_FLAGS}
    for field in ("first_name", "last_name", "workplace", "city"):
        if field in body:
            user[field] = str(body[field]).strip()
    if "is_admin" in body:
        user["is_admin"] = bool(body["is_admin"])
    _kv_set(f"auth:users:{email}", user)
    user.pop("password_hash", None)
    return user

def _admin_user_delete(email: str) -> bool:
    user = _kv_get(f"auth:users:{email}")
    if not user:
        return False
    _kv_delete(f"auth:users:{email}")
    session_keys = _kv_scan("auth:session:*") or []
    for sk in session_keys:
        sess = _kv_get(sk)
        if sess and sess.get("email") == email:
            _kv_delete(sk)
    return True

def _admin_save_defaults(body: dict):
    clean = {k: bool(v) for k, v in body.items() if k in FEATURE_FLAGS}
    _kv_set("auth:access_defaults", clean)
    return {f: clean.get(f, DEFAULT_FEATURE_STATES.get(f, True)) for f in FEATURE_FLAGS}

@router.get("/api/admin/users")
async def api_admin_users_list(request: Request):
    user = _get_session_user(request)
    if not user:
        raise HTTPException(status_code=401, detail="Login required")
    _require_admin(user)
    return _admin_users_list()

@router.get("/api/admin/users/defaults")
async def api_admin_users_defaults(request: Request):
    user = _get_session_user(request)
    if not user:
        raise HTTPException(status_code=401, detail="Login required")
    _require_admin(user)
    return _access_defaults()

@router.put("/api/admin/users/defaults")
async def api_admin_users_defaults_update(request: Request, body: dict):
    user = _get_session_user(request)
    if not user:
        raise HTTPException(status_code=401, detail="Login required")
    _require_admin(user)
    return _admin_save_defaults(body)

@router.put("/api/admin/users/{email:path}")
async def api_admin_users_update(email: str, request: Request, body: dict):
    user = _get_session_user(request)
    if not user:
        raise HTTPException(status_code=401, detail="Login required")
    _require_admin(user)
    if email.strip().lower() == str(user.get("email", "")).strip().lower() and body.get("is_admin") is False:
        raise HTTPException(status_code=400, detail="You cannot remove your own admin access")
    result = _admin_user_update(email, body)
    if not result:
        raise HTTPException(status_code=404, detail="User not found")
    return result

@router.delete("/api/admin/users/{email:path}")
async def api_admin_users_delete(email: str, request: Request):
    user = _get_session_user(request)
    if not user:
        raise HTTPException(status_code=401, detail="Login required")
    _require_admin(user)
    if email.strip().lower() == str(user.get("email", "")).strip().lower():
        raise HTTPException(status_code=400, detail="You cannot delete your own account")
    if not _admin_user_delete(email):
        raise HTTPException(status_code=404, detail="User not found")
    return {"ok": True}
