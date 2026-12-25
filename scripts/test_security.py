#!/usr/bin/env python3
"""Checks for database access, sign-in and "a failed read never overwrites data".

    python scripts/test_security.py      # needs the portal requirements and httpx; no real database or Google call

A small in-memory server stands in for the Upstash REST API, and Google's replies are faked.
"""
import http.server
import json
import os
import subprocess
import sys
import threading

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
DB, SEEN, DOWN = {}, [], []     # DOWN: (command, text in key) pairs that answer 500


class FakeUpstash(http.server.BaseHTTPRequestHandler):
    def _reply(self, code, data):
        out = json.dumps(data).encode()
        self.send_response(code)
        self.send_header("Content-Length", str(len(out)))
        self.end_headers()
        self.wfile.write(out)

    def do_GET(self):
        SEEN.append(("GET", self.path, None))
        self._reply(400, {"error": "not used"})

    def do_POST(self):
        cmd = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        SEEN.append(("POST", self.path, cmd))
        op, key = cmd[0], cmd[1]
        if any(op == o and t in key for o, t in DOWN):
            return self._reply(500, {"error": "down"})
        if op == "GET":
            return self._reply(200, {"result": DB.get(key)})
        if op == "SET":
            DB[key] = cmd[2]
            return self._reply(200, {"result": "OK"})
        if op == "DEL":
            return self._reply(200, {"result": int(DB.pop(key, None) is not None)})
        if op == "KEYS":
            return self._reply(200, {"result": [k for k in DB if k.startswith(key.rstrip("*"))]})
        self._reply(400, {"error": "unknown"})

    def log_message(self, *a):
        pass


srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), FakeUpstash)
threading.Thread(target=srv.serve_forever, daemon=True).start()
os.environ.update(KV_REST_API_URL=f"http://127.0.0.1:{srv.server_port}", KV_REST_API_TOKEN="fake", KV_LOCAL="",
                  VERCEL="1", OAUTH_CLIENT_ID="our-app", OAUTH_CLIENT_SECRET="fake", NO_PROXY="127.0.0.1", no_proxy="127.0.0.1")

from acumen_core import kv  # noqa: E402
assert kv.KV_URL.startswith("http://127.0.0.1:"), "refusing to run against a real database"
import requests  # noqa: E402
import webapp_google as g  # noqa: E402
import webapp_redefined  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402

SITE = "https://" + g.PRODUCTION_DOMAIN
P = "/api/redefined/progress"


def client():
    return TestClient(webapp_redefined.app, base_url=SITE, follow_redirects=False)


def get(key):
    env = json.loads(DB[key])
    assert env["key"] == key
    return json.loads(env["value"])


class Reply:
    def __init__(self, data, ok=True):
        self.data, self.ok, self.status_code = data, ok, 200 if ok else 400

    def json(self):
        return self.data


CLAIMS = {}
_real_post = requests.post
requests.get = lambda url, **k: Reply(dict(CLAIMS)) if "tokeninfo" in url else (_ for _ in ()).throw(AssertionError(url))
requests.post = lambda url, *a, **k: Reply({"id_token": "t"}) if "googleapis.com" in url else _real_post(url, *a, **k)


def claims(**k):
    CLAIMS.clear()
    CLAIMS.update({"aud": "our-app", "iss": "https://accounts.google.com", "email": "g@x.test", "email_verified": "true",
                   "sub": "1", "given_name": "Gee"}, **k)


def test_keys_are_data():
    for bad in ("x/../../set/planted/v@lue", "x@y?EX=1", "x@y/z", "a@b/../../flushall"):
        SEEN.clear()
        assert client().post("/api/login", json={"email": bad, "password": "longenough"}).status_code == 401
        assert [(m, p, c[0], c[1]) for m, p, c in SEEN] == [("POST", "/", "GET", "auth:users:" + bad.lower())], SEEN
    for bad in ("x/../../set/planted/v@lue", "a b@c.d", "a@b@c", "nope"):
        assert client().post("/api/signup", json={"email": bad, "password": "longenough"}).status_code == 400
    assert not DB


def test_stored_format_unchanged():
    # exactly what the previous version left in the database for a record
    val = {"first_name": "Zoë", "n": 1}
    old = json.dumps({"key": "auth:users:a+b@x.test", "value": json.dumps(val)})
    DB["auth:users:a+b@x.test"] = old
    assert kv.kv_get("auth:users:a+b@x.test") == val
    kv.kv_set("auth:users:a+b@x.test", val)
    assert DB.pop("auth:users:a+b@x.test") == old
    SEEN.clear()
    kv.kv_set("t", 1, ttl=600)
    assert SEEN[-1][2][3:] == ["EX", "600"]
    kv.kv_delete("t")
    assert kv.kv_get("missing") is None


def test_failed_read_never_overwrites():
    c = client()
    r = c.post("/api/signup", json={"email": "l@x.test", "password": "longenough"})
    assert r.status_code == 200 and "httponly" in r.headers["set-cookie"].lower() and "secure" in r.headers["set-cookie"].lower()
    assert c.patch(P, json={"cards": {f"c{i}": {"e": 2.5} for i in range(100)}}).status_code == 200
    ref = {"ref": "pearl:1", "kind": "pearl", "title": "t"}
    assert c.post("/api/bookmarks", json=ref).status_code == 200
    DB["auth:access_defaults"] = json.dumps({"key": "auth:access_defaults", "value": json.dumps({"trials": False})})
    before = dict(DB)
    today = __import__("datetime").datetime.utcnow().strftime("%Y-%m-%d")
    patch = {"cards": {"new": {"e": 2.5}}, "activity_inc": 1,
             "history_add": [{"d": today, "k": "cards", "key": "k", "t": "t", "n": 1}]}
    for key, call in (
        (":progress", lambda: c.patch(P, json=patch)), (":history", lambda: c.patch(P, json=patch)),
        (":progress", lambda: c.get(P)), (":bookmarks", lambda: c.post("/api/bookmarks", json=dict(ref, ref="pearl:2"))),
        (":abx_progress", lambda: c.patch("/api/redefined/abx/progress", json={"due": []})),
        ("auth:access_defaults", lambda: c.get("/api/redefined/bootstrap")),
        ("auth:users", lambda: c.post("/api/signup", json={"email": "l@x.test", "password": "attacker1"})),
        ("auth:users", lambda: c.post("/api/login", json={"email": "l@x.test", "password": "longenough"})),
        ("auth:session", lambda: c.get(P)),
    ):
        DOWN[:] = [("GET", key)]
        r = call()
        DOWN.clear()
        assert r.status_code == 503 and "try again" in r.json()["detail"], (key, r.status_code, r.text[:200])
        assert DB == before, f"{key}: a failed read changed stored data"
    DOWN[:] = [("SET", ":progress")]
    assert c.patch(P, json=patch).status_code == 503, "a failed save must not report success"
    DOWN[:] = [("GET", "auth:session")]
    page = c.get("/", headers={"accept": "text/html"})
    DOWN.clear()
    assert page.status_code == 503 and "Try again" in page.text
    assert c.patch(P, json=patch).status_code == 200 and len(c.get(P).json()["cards"]) == 101


def test_google_token():
    for bad in ({"aud": "other-app"}, {"aud": None}, {"iss": "https://evil.test"}, {"email_verified": "false"}, {"email": ""}):
        claims(**bad)
        r = client().post("/api/auth/google", json={"credential": "t"})
        assert r.status_code == 401 and "set-cookie" not in r.headers, (bad, r.status_code)
    assert "auth:users:g@x.test" not in DB
    claims()
    r = client().post("/api/auth/google", json={"credential": "t"}, headers={"origin": "https://evil.test"})
    assert r.status_code == 403
    c = client()
    r = c.post("/api/auth/google", json={"credential": "t"}, headers={"origin": SITE})
    assert r.status_code == 200 and r.json() == {"ok": True} and "httponly" in r.headers["set-cookie"].lower()
    assert c.get("/api/me").json()["first_name"] == "Gee"
    # an outage during sign-in must not replace the account (this used to drop admin rights)
    u = get("auth:users:g@x.test")
    kv.kv_set("auth:users:g@x.test", dict(u, is_admin=True, features={"trials": False}))
    DOWN[:] = [("GET", "auth:users")]
    assert client().post("/api/auth/google", json={"credential": "t"}).status_code == 503
    DOWN.clear()
    assert client().post("/api/auth/google", json={"credential": "t"}).status_code == 200
    u = get("auth:users:g@x.test")
    assert u["is_admin"] is True and u["features"] == {"trials": False}


def test_google_redirect():
    for url, want in ((SITE + "/?v=topic&id=1#a", "/?v=topic&id=1#a"), ("/x", "/x"), ("", "/"), ("https://evil.test/a", "/"),
                      ("//evil.test", "/"), ("https:evil.test", "/"), ("https://hackccm.vercel.app@evil.test/", "/"), ("/\\evil.test", "/"),
                      (SITE + "//evil.test", "/"), ("javascript:alert(1)", "/"), ("http://[", "/"), ("/a\r\nSet-Cookie: x=1", None)):
        got = g._safe_redirect(url)
        assert got == want or (want is None and "\n" not in got and "\r" not in got), (url, got)
    claims()
    c = client()
    assert c.get("/api/auth/google", params={"redirect": SITE + "/?v=cards"}).status_code == 200
    state = c.cookies.get(g.STATE_COOKIE_NAME)
    cb = "/api/auth/google/callback"
    assert client().get(cb, params={"code": "x", "state": state}).status_code == 403, "another browser finished the sign-in"
    r = c.get(cb, params={"code": "x", "state": state})
    assert r.status_code == 302 and r.headers["location"] == "/?v=cards", (r.status_code, dict(r.headers))
    assert "hackccm_sess" not in r.headers["location"] and c.get("/api/me").json()["authenticated"]
    assert c.get(cb, params={"code": "x", "state": state}).status_code == 403, "a state works once"
    assert "<script>" not in client().get(cb, params={"error": "<script>alert(1)</script>"}).text
    page = client().get("/").text
    assert "document.cookie" not in page and "hackccm_sess" not in page


def test_sign_out_everyone():
    sessions = [k for k in DB if k.startswith("auth:session:")]
    rest = {k: v for k, v in DB.items() if k not in sessions}
    run = lambda *a: subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "sign_out_everyone.py"), *a],  # noqa: E731
                                    capture_output=True, text=True, env=dict(os.environ))
    n = len(DB)
    assert sessions and run().returncode == 0 and len(DB) == n, "without --yes nothing is deleted"
    r = run("--yes")
    assert r.returncode == 0 and DB == rest, r.stdout + r.stderr


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok ", name)
