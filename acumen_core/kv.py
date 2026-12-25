"""Key-value store — uses Upstash Redis when KV_URL/KV_TOKEN are set, else local file."""

import json
import os
import re

# Load repo-level .env (KV keys) BEFORE reading env vars below, so local
# uvicorn runs talk to the same Upstash KV as production by default.
# Set KV_LOCAL=1 to force the local file backend regardless of .env.
try:
    from dotenv import load_dotenv
    _env_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".env")
    load_dotenv(dotenv_path=_env_path)
except Exception:
    pass

_KV_FILE = os.path.join(os.path.dirname(__file__), "..", "local_kv.json")
_KV_FILE = os.path.normpath(_KV_FILE)
_lock = __import__("threading").Lock()

KV_URL = os.environ.get("KV_REST_API_URL", "") or os.environ.get("KV_URL", "")
KV_TOKEN = os.environ.get("KV_REST_API_TOKEN", "") or os.environ.get("KV_TOKEN", "")
KV_LOCAL_ONLY = os.environ.get("KV_LOCAL", "").strip().lower() in ("1", "true", "yes")


def _use_upstash():
    return bool(KV_URL and KV_TOKEN) and not KV_LOCAL_ONLY


def kv_backend():
    """Diagnostic: which backend is active and why."""
    if KV_LOCAL_ONLY:
        return {"backend": "local", "reason": "KV_LOCAL=1 forced local file"}
    if KV_URL and KV_TOKEN:
        return {"backend": "upstash", "reason": "KV_URL/KV_TOKEN from env"}
    return {"backend": "local", "reason": "KV_URL/KV_TOKEN not set"}


def _load():
    if not os.path.exists(_KV_FILE):
        return {}
    try:
        with open(_KV_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, Exception):
        return {}


def _save(data):
    tmp = _KV_FILE + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    os.replace(tmp, _KV_FILE)


class KVUnavailable(RuntimeError):
    """The database did not answer. Not the same as "no such key" (kv_get returns None for that):
    a caller that treats a failed read as empty data would save that emptiness over the real record."""


def _command(*args, timeout=5):
    """Run one Upstash command. Arguments travel as a JSON array in the body, never in the URL, so a
    key or value can not change which command runs. One retry; GET/SET/DEL/KEYS are safe to repeat."""
    import requests
    err = None
    for _ in range(2):
        try:
            r = requests.post(KV_URL, json=[str(a) for a in args],
                              headers={"Authorization": f"Bearer {KV_TOKEN}"}, timeout=timeout)
            data = r.json()
            if r.ok and isinstance(data, dict) and "result" in data:
                return data["result"]
            err = f"HTTP {r.status_code}"
        except (requests.RequestException, ValueError) as e:
            err = type(e).__name__
    print(f"[kv] {args[0]} failed: {err}")      # command name only: keys hold emails and session ids
    raise KVUnavailable(f"database unavailable ({err})")


def kv_get(key: str):
    """The stored value, or None when the key does not exist. Raises KVUnavailable when the read failed."""
    if _use_upstash():
        res = _command("GET", key)
        if res is None:
            return None
        try:
            parsed = json.loads(res) if isinstance(res, str) else res
            if isinstance(parsed, dict) and "value" in parsed:
                raw = parsed["value"]
                return json.loads(raw) if raw and isinstance(raw, str) else raw
            return parsed
        except ValueError as e:
            raise KVUnavailable("stored value is not readable") from e
    with _lock:
        data = _load()
        return data.get(key)


def kv_set(key: str, value, ttl=None):
    """Store a value. Raises KVUnavailable when it was not saved."""
    if _use_upstash():
        # {"key","value"} envelope: the format every stored record already has
        args = ["SET", key, json.dumps({"key": key, "value": json.dumps(value)})]
        if ttl:
            args += ["EX", int(ttl)]
        _command(*args)
        return True
    with _lock:
        data = _load()
        data[key] = value
        _save(data)
        return True


def kv_delete(key: str):
    if _use_upstash():
        _command("DEL", key)
        return True
    with _lock:
        data = _load()
        data.pop(key, None)
        _save(data)
        return True


def kv_scan(pattern: str):
    if _use_upstash():
        res = _command("KEYS", pattern, timeout=10)
        return res if isinstance(res, list) else []
    with _lock:
        data = _load()
        regex = re.escape(pattern).replace(r"\*", ".*")
        return [k for k in data if re.match(regex, k)]


async def kv_unavailable_handler(request, exc):
    """FastAPI handler for KVUnavailable: 503 and "try again", as JSON for API calls and a small page otherwise."""
    from fastapi.responses import HTMLResponse, JSONResponse
    headers = {"Cache-Control": "no-store", "Retry-After": "5"}
    msg = "The database did not answer, so nothing was changed. Please try again in a moment."
    if "/api/" in request.url.path or "text/html" not in request.headers.get("accept", ""):
        return JSONResponse(status_code=503, content={"detail": msg}, headers=headers)
    return HTMLResponse(status_code=503, headers=headers, content=(
        '<!DOCTYPE html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        '<title>hack.CCM</title><body style="font-family:system-ui,sans-serif;max-width:32rem;margin:20vh auto;padding:0 20px">'
        f'<h1 style="font-size:1.4rem">Could not load hack.CCM</h1><p>{msg}</p><p><a href="">Try again</a></p></body></html>'))
