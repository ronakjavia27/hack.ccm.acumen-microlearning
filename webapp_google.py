import os, sys, json, secrets
from datetime import datetime
from html import escape
from urllib.parse import urlsplit, urlunsplit
from fastapi import FastAPI, Request, Response, HTTPException
from fastapi.responses import HTMLResponse, JSONResponse

# Import the existing app (all routes + auth helpers register on import)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import revamped_webapp

app = revamped_webapp.app

# Pull in auth helpers from the base module
_kv_get = revamped_webapp._kv_get
_kv_set = revamped_webapp._kv_set
_kv_delete = revamped_webapp._kv_delete
_session_id = revamped_webapp._session_id
_get_session_user = revamped_webapp._get_session_user
SESSION_COOKIE_NAME = revamped_webapp.SESSION_COOKIE_NAME
SESSION_MAX_AGE = revamped_webapp.SESSION_MAX_AGE
COOKIE_SECURE = revamped_webapp.COOKIE_SECURE

GOOGLE_CLIENT_ID = os.environ.get("OAUTH_CLIENT_ID", "")
GOOGLE_CLIENT_SECRET = os.environ.get("OAUTH_CLIENT_SECRET", "")
PRODUCTION_DOMAIN = "hackccm.vercel.app"
STATE_COOKIE_NAME = "hackccm_oauth"

# Save the original dashboard HTML before we override LANDING_HTML
ORIGINAL_DASHBOARD_HTML = revamped_webapp.LANDING_HTML

# =====================================================================
# LANDING PAGE — add Google OAuth button
# =====================================================================

GOOGLE_LANDING_HTML = f"""<!DOCTYPE html>
<html lang="en">
<head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>hack.CCM — Critical Care Microlearning</title>
<script src="https://accounts.google.com/gsi/client" async defer></script>
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{background:#1F1B14;color:#F1E4CE;font-family:system-ui,sans-serif;display:flex;min-height:100vh;align-items:center;justify-content:center}}
.card{{background:#29241B;border:1px solid #3A3226;border-radius:16px;padding:48px 40px;width:440px;max-width:94vw;text-align:center}}
h1{{font-size:28px;margin-bottom:4px;letter-spacing:-.02em}}
.sub{{color:#C4B18C;font-size:14px;margin-bottom:28px}}
.tabs{{display:flex;gap:0;margin-bottom:24px;border-bottom:1px solid #3A3226}}
.tab{{padding:10px 20px;cursor:pointer;color:#C4B18C;font-size:14px;border-bottom:2px solid transparent;transition:.15s}}
.tab.active{{color:#F1E4CE;border-bottom-color:#E8B778}}
.form{{display:block}}.form.hidden{{display:none}}
.form input{{width:100%;padding:10px 14px;background:#1F1B14;border:1px solid #3A3226;border-radius:8px;color:#F1E4CE;font-size:14px;margin-bottom:12px;outline:none;transition:.15s}}
.form input:focus{{border-color:#E8B778}}
.form .row{{display:flex;gap:10px}}
.form .row input{{flex:1}}
.pw-wrap{{display:flex;gap:6px;align-items:center;margin-bottom:12px}}
.pw-wrap input{{flex:1;margin-bottom:0}}
.pw-wrap .toggle{{width:auto;padding:10px 14px;background:none;border:1px solid #3A3226;border-radius:8px;color:#C4B18C;cursor:pointer;font-size:12px;white-space:nowrap;flex-shrink:0;transition:.15s}}
.pw-wrap .toggle:hover{{border-color:#E8B778;color:#F1E4CE}}
button{{width:100%;padding:11px;background:#E8B778;color:#1F1B14;border:none;border-radius:8px;font-size:15px;font-weight:600;cursor:pointer;transition:.15s}}
button:hover{{background:#d4a55e}}
.error{{color:#f55;font-size:13px;margin:8px 0;min-height:18px}}
.success{{color:#4ade80;font-size:13px;margin:8px 0}}
.ecg{{text-align:center;font-size:32px;margin-bottom:12px;opacity:.3;letter-spacing:4px}}
.separator{{text-align:center;color:#8A7F6A;font-size:12px;margin:12px 0;position:relative}}
.separator::before,.separator::after{{content:'';position:absolute;top:50%;width:40%;height:1px;background:#3A3226}}
.separator::before{{left:0}}.separator::after{{right:0}}
.google-btn-wrapper{{display:flex;justify-content:center;min-height:42px;margin-bottom:4px}}
.legal{{text-align:center;margin-top:20px;font-size:12px;color:#8A7F6A}}
.legal a{{color:#8A7F6A;text-decoration:none;border-bottom:1px dotted #8A7F6A;cursor:pointer}}
.legal a:hover{{color:#C4B18C}}
.hidden{{display:none!important}}
.overlay{{display:none;position:fixed;inset:0;z-index:9999;background:rgba(0,0,0,0.7);align-items:center;justify-content:center;padding:20px}}
.overlay-content{{background:#29241B;border:1px solid #3A3226;border-radius:16px;padding:32px;max-width:560px;width:100%;max-height:80vh;overflow-y:auto;color:#F1E4CE;font-size:14px;line-height:1.6}}
.overlay-content h2{{margin-bottom:16px;font-size:20px}}
.overlay-content strong{{color:#E8B778}}
.overlay-close{{float:right;background:none;border:none;color:#C4B18C;font-size:24px;cursor:pointer;line-height:1}}
</style>
</head>
<body>
<div class="card">
<div class="ecg">_~^~_~^~_</div>
<h1>hack.CCM</h1>
<div class="sub">Critical Care Microlearning</div>
<div id="googleSection" class="hidden">
<div class="google-btn-wrapper" id="googleButtonWrapper"></div>
<div class="separator">or</div>
</div>
<div class="tabs"><div class="tab active" onclick="switchTab('login')" id="tabLogin">Sign In</div><div class="tab" onclick="switchTab('signup')" id="tabSignup">Create Account</div></div>
<form class="form" id="loginForm">
<input type="email" id="loginEmail" placeholder="Email" required>
<div class="pw-wrap"><input type="password" id="loginPassword" placeholder="Password" required><button type="button" class="toggle" id="loginPwToggle">Show</button></div>
<div class="error" id="loginError"></div>
<button type="submit">Sign In</button>
</form>
<form class="form hidden" id="signupForm">
<input type="email" id="signupEmail" placeholder="Email" required>
<div class="pw-wrap"><input type="password" id="signupPassword" placeholder="Password (min 8 chars)" required><button type="button" class="toggle" id="pwToggle">Show</button></div>
<div class="row"><input type="text" id="signupFirstName" placeholder="First name"><input type="text" id="signupLastName" placeholder="Last name"></div>
<div class="row"><input type="text" id="signupWorkplace" placeholder="Workplace / Institution"><input type="text" id="signupCity" placeholder="City"></div>
<div class="error" id="signupError"></div>
<div class="success" id="signupSuccess"></div>
<button type="submit">Create Account</button>
</form>
<div class="legal"><a id="landingDisclaimerLink">&#9888;&#65039; Disclaimer</a></div>
</div>
<div class="overlay" id="landingDisclaimerOverlay">
<div class="overlay-content">
<button class="overlay-close" id="landingDisclaimerClose">&times;</button>
<div id="landingDisclaimerText"></div>
</div>
</div>
<script>
var CLIENT_ID = '{GOOGLE_CLIENT_ID}';
var IS_PRODUCTION = location.hostname === '{PRODUCTION_DOMAIN}';
var HAS_GOOGLE_CLIENT = Boolean(CLIENT_ID);

if (IS_PRODUCTION && HAS_GOOGLE_CLIENT) {{
  document.getElementById('googleSection').classList.remove('hidden');
  function handleGoogleCredential(response) {{
    var errEl = document.getElementById('loginError');
    errEl.textContent = '';
    fetch('/api/auth/google', {{
      method: 'POST',
      headers: {{'Content-Type': 'application/json'}},
      body: JSON.stringify({{credential: response.credential}})
    }}).then(function(r) {{
      if (!r.ok) return r.json().then(function(d) {{ throw new Error(d.detail || 'Google auth failed'); }});
      return r.json();
    }}).then(function(data) {{
      if (data.ok) window.location.reload();
    }}).catch(function(err) {{
      errEl.textContent = err.message;
    }});
  }}
  try {{
    if (typeof google !== 'undefined' && google.accounts) {{
      google.accounts.id.initialize({{client_id: CLIENT_ID, callback: handleGoogleCredential, cancel_on_tap_outside: false}});
      google.accounts.id.renderButton(document.getElementById('googleButtonWrapper'), {{type: 'standard', shape: 'rectangular', theme: 'outline', size: 'large', text: 'signin_with'}});
      google.accounts.id.prompt();
    }} else {{
      throw new Error('GSI not loaded');
    }}
  }} catch(e) {{
    document.getElementById('googleButtonWrapper').innerHTML = '<a href="' + location.origin + '/api/auth/google?redirect=' + encodeURIComponent(location.href) + '" style="display:inline-flex;align-items:center;gap:8px;padding:10px 24px;border:1px solid #3A3226;border-radius:8px;color:#F1E4CE;text-decoration:none;font-size:14px;background:#1F1B14"><svg width="18" height="18" viewBox="0 0 48 48"><path fill="#FFC107" d="M43.6 20.1H42V20H24v8h11.3c-1.6 4.6-5.9 8-11.3 8-6.4 0-11.6-5.2-11.6-11.6S17.6 12.8 24 12.8c3 0 5.7 1.1 7.8 2.9l5.7-5.7C34.1 6.7 29.4 4.5 24 4.5 12.7 4.5 3.5 13.7 3.5 25S12.7 45.5 24 45.5 44.5 36.3 44.5 25c0-1.6-.2-3.2-.5-4.7l-.4-.2z"/><path fill="#FF3D00" d="M4.9 14.7l6.6 4.9C13 15 18 12.8 24 12.8c3 0 5.7 1.1 7.8 2.9l5.7-5.7C34.1 6.7 29.4 4.5 24 4.5 16.1 4.5 9.2 8.6 5.7 14.5l-.8.2z"/><path fill="#4CAF50" d="M24 45.5c5.5 0 10.5-2 14.3-5.3l-6.6-5.6c-2.2 1.5-5 2.4-7.7 2.4-5.5 0-10.2-3.6-11.8-8.6l-6.8 5.3C9.2 41.4 16.1 45.5 24 45.5z"/><path fill="#1976D2" d="M43.6 20.1H42V20H24v8h11.3c-.8 2.3-2.2 4.3-4.1 5.7l6.6 5.6c-.1.1 7.7-6 7.7-18.5 0-1.6-.2-3.2-.5-4.7l-.4-.1z"/></svg> Sign in with Google</a>';
  }}
}}

function switchTab(t){{document.querySelectorAll('.tab').forEach(function(el){{el.classList.toggle('active',el.id==='tab'+t.charAt(0).toUpperCase()+t.slice(1))}});document.getElementById('loginForm').classList.toggle('hidden',t!=='login');document.getElementById('signupForm').classList.toggle('hidden',t!=='signup')}}
document.getElementById('pwToggle').onclick=function(){{var p=document.getElementById('signupPassword');p.type=p.type==='password'?'text':'password';this.textContent=p.type==='password'?'Show':'Hide'}}
document.getElementById('loginPwToggle').onclick=function(){{var p=document.getElementById('loginPassword');p.type=p.type==='password'?'text':'password';this.textContent=p.type==='password'?'Show':'Hide'}}
var discText='**Welcome to hack.CCM \\u{{1F9A9}} \\u2014 Please Read Before You Explore**\\n\\nWelcome! This platform is a hobby passion project designed to make critical care education more structured, accessible, and easily retainable.\\n\\n**\\u26A0\\uFE0F For Education, Not Consultation**\\nThis is a tool for knowledge enhancement and personal study only. It is not a clinical decision-making tool. Always rely on official guidelines and your own institutional protocols for real-world patient care.\\n\\n**\\u{{1F916}} The AI Factor**\\nAs the saying goes, \\"To err is human; to hallucinate is AI.\\" While we have taken immense care to review the data and eliminate errors, AI-assisted formatting isn\\'t always flawless.\\n\\n**\\u{{1F6D1}} Use Responsibly**\\nDouble-check critical values and protocols. You are the clinician; this is just your study buddy.\\n\\n**\\u{{1F50D}} Spotted a Discrepancy?**\\nIf you find any errors, outdated data, or weird AI quirks, please help us improve! Report it via our Feedback button below.';
function showLandingDisclaimer(){{document.getElementById('landingDisclaimerText').innerHTML=discText.replace(/\\*\\*(.+?)\\*\\*/g,'<strong>$1</strong>').replace(/\\n\\n/g,'</p><p>').replace(/\\n/g,'<br>');document.getElementById('landingDisclaimerOverlay').style.display='flex'}}
document.getElementById('landingDisclaimerLink').addEventListener('click',showLandingDisclaimer);
document.getElementById('landingDisclaimerClose').addEventListener('click',function(){{document.getElementById('landingDisclaimerOverlay').style.display='none'}});
document.getElementById('landingDisclaimerOverlay').addEventListener('click',function(e){{if(e.target===this)this.style.display='none'}});
document.getElementById('loginForm').onsubmit=async function(e){{e.preventDefault();var b=this.querySelector('button');b.disabled=true;var err=document.getElementById('loginError');err.textContent='';try{{var r=await fetch('/api/login',{{method:'POST',headers:{{'Content-Type':'application/json'}},body:JSON.stringify({{email:document.getElementById('loginEmail').value,password:document.getElementById('loginPassword').value}})}});if(r.ok){{window.location.reload();return}}var d=await r.json();err.textContent=d.detail||'Invalid email or password'}}catch(e){{err.textContent='Network error'}}b.disabled=false}}
document.getElementById('signupForm').onsubmit=async function(e){{e.preventDefault();var b=this.querySelector('button');b.disabled=true;var err=document.getElementById('signupError');var ok=document.getElementById('signupSuccess');err.textContent='';ok.textContent='';var pw=document.getElementById('signupPassword').value;try{{var r=await fetch('/api/signup',{{method:'POST',headers:{{'Content-Type':'application/json'}},body:JSON.stringify({{email:document.getElementById('signupEmail').value,password:pw,first_name:document.getElementById('signupFirstName').value,last_name:document.getElementById('signupLastName').value,workplace:document.getElementById('signupWorkplace').value,city:document.getElementById('signupCity').value}})}});if(r.ok){{window.location.reload();return}}var d=await r.json();err.textContent=d.detail||'Account creation failed'}}catch(e){{err.textContent='Network error'}}b.disabled=false}}
</script>
</body>
</html>"""

# Override the landing page in revamped_webapp so the root route uses our version
revamped_webapp.LANDING_HTML = GOOGLE_LANDING_HTML

# =====================================================================
# GOOGLE OAUTH — redirect page (served from production domain)
# =====================================================================

@app.get("/api/auth/google")
async def google_auth_redirect(request: Request, redirect: str = ""):
    hostname = request.url.hostname
    is_production = hostname == PRODUCTION_DOMAIN
    has_client = bool(GOOGLE_CLIENT_ID)

    if not is_production or not has_client:
        if not is_production:
            msg = f"Google Sign-In is only available on <strong>{PRODUCTION_DOMAIN}</strong>."
        else:
            msg = "Google Sign-In is not configured. Please set <strong>OAUTH_CLIENT_ID</strong>."
        html = f"""<!DOCTYPE html>
<html lang="en">
<head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>hack.CCM — Google Sign-In</title>
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{background:#1F1B14;color:#F1E4CE;font-family:system-ui,sans-serif;display:flex;min-height:100vh;align-items:center;justify-content:center}}
.card{{background:#29241B;border:1px solid #3A3226;border-radius:16px;padding:40px;width:400px;max-width:94vw;text-align:center}}
h1{{font-size:24px;margin-bottom:4px}}
p{{color:#C4B18C;font-size:14px;margin-bottom:16px;line-height:1.5}}
.back{{display:inline-block;margin-top:20px;color:#E8B778;font-size:13px;text-decoration:none}}
</style>
</head>
<body>
<div class="card">
<div style="font-size:40px;margin-bottom:12px;opacity:.3">_~^~_~^~_</div>
<h1>hack.CCM</h1>
<p>{msg}</p>
<p>Please use <strong>email &amp; password</strong> to sign in, or configure Google OAuth credentials.</p>
<a href="/" class="back">&larr; Back to sign in</a>
</div>
</body>
</html>"""
        return HTMLResponse(content=html)

    state = secrets.token_urlsafe(16)
    _kv_set(f"auth:oauth:state:{state}", {"redirect": _safe_redirect(redirect), "created_at": datetime.utcnow().isoformat()}, ttl=600)

    # Production: render GSI button + server-side redirect fallback
    from urllib.parse import urlencode
    oauth_params = {
        "client_id": GOOGLE_CLIENT_ID,
        "redirect_uri": f"https://{PRODUCTION_DOMAIN}/api/auth/google/callback",
        "response_type": "code",
        "scope": "openid email profile",
        "state": state,
        "access_type": "online",
        "prompt": "select_account",
    }
    oauth_url = "https://accounts.google.com/o/oauth2/v2/auth?" + urlencode(oauth_params)

    html = f"""<!DOCTYPE html>
<html lang="en">
<head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>hack.CCM — Google Sign-In</title>
<script src="https://accounts.google.com/gsi/client" async defer></script>
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{background:#1F1B14;color:#F1E4CE;font-family:system-ui,sans-serif;display:flex;min-height:100vh;align-items:center;justify-content:center}}
.card{{background:#29241B;border:1px solid #3A3226;border-radius:16px;padding:40px;width:400px;max-width:94vw;text-align:center}}
h1{{font-size:24px;margin-bottom:4px}}
p{{color:#C4B18C;font-size:14px;margin-bottom:24px}}
.google-btn-wrapper{{display:flex;justify-content:center;min-height:42px;margin-bottom:8px}}
.fallback{{margin-top:16px}}
.fallback a{{display:inline-flex;align-items:center;gap:8px;padding:10px 24px;border:1px solid #3A3226;border-radius:8px;color:#F1E4CE;text-decoration:none;font-size:14px;background:#1F1B14;transition:.15s}}
.fallback a:hover{{border-color:#E8B778}}
.msg{{color:#8A7F6A;font-size:12px;margin-top:12px}}
.error{{color:#f55;font-size:13px;margin:8px 0;min-height:18px}}
.back{{display:inline-block;margin-top:20px;color:#8A7F6A;font-size:13px;text-decoration:none}}
.back:hover{{color:#C4B18C}}
</style>
</head>
<body>
<div class="card">
<div style="font-size:40px;margin-bottom:12px;opacity:.3">_~^~_~^~_</div>
<h1>hack.CCM</h1>
<p>Sign in with Google</p>
<div class="google-btn-wrapper" id="googleButtonWrapper"></div>
<div class="error" id="error"></div>
<div class="fallback" id="fallbackSection" style="display:none">
<div style="color:#8A7F6A;font-size:12px;margin-bottom:8px">or</div>
<a href="{oauth_url}" id="serverRedirectLink">
<svg width="18" height="18" viewBox="0 0 48 48"><path fill="#FFC107" d="M43.6 20.1H42V20H24v8h11.3c-1.6 4.6-5.9 8-11.3 8-6.4 0-11.6-5.2-11.6-11.6S17.6 12.8 24 12.8c3 0 5.7 1.1 7.8 2.9l5.7-5.7C34.1 6.7 29.4 4.5 24 4.5 12.7 4.5 3.5 13.7 3.5 25S12.7 45.5 24 45.5 44.5 36.3 44.5 25c0-1.6-.2-3.2-.5-4.7l-.4-.2z"/><path fill="#FF3D00" d="M4.9 14.7l6.6 4.9C13 15 18 12.8 24 12.8c3 0 5.7 1.1 7.8 2.9l5.7-5.7C34.1 6.7 29.4 4.5 24 4.5 16.1 4.5 9.2 8.6 5.7 14.5l-.8.2z"/><path fill="#4CAF50" d="M24 45.5c5.5 0 10.5-2 14.3-5.3l-6.6-5.6c-2.2 1.5-5 2.4-7.7 2.4-5.5 0-10.2-3.6-11.8-8.6l-6.8 5.3C9.2 41.4 16.1 45.5 24 45.5z"/><path fill="#1976D2" d="M43.6 20.1H42V20H24v8h11.3c-.8 2.3-2.2 4.3-4.1 5.7l6.6 5.6c-.1.1 7.7-6 7.7-18.5 0-1.6-.2-3.2-.5-4.7l-.4-.1z"/></svg> Continue with Google (redirect)
</a>
<div class="msg">After signing in you'll be sent back to continue.</div>
</div>
<a href="/" class="back">&larr; Back to sign in</a>
</div>
<script>
var CLIENT_ID = '{GOOGLE_CLIENT_ID}';
function handleCredentialResponse(response) {{
  var errEl = document.getElementById('error');
  errEl.textContent = '';
  fetch('/api/auth/google', {{
    method: 'POST',
    headers: {{'Content-Type': 'application/json'}},
    body: JSON.stringify({{credential: response.credential}})
  }}).then(function(r) {{
    if (!r.ok) return r.json().then(function(d) {{ throw new Error(d.detail || 'Auth failed'); }});
    return r.json();
  }}).then(function(data) {{
    if (data.ok) window.location.href = '/';
  }}).catch(function(err) {{
    errEl.textContent = err.message;
    document.getElementById('fallbackSection').style.display = 'block';
  }});
}}
try {{
  if (typeof google !== 'undefined' && google.accounts) {{
    google.accounts.id.initialize({{client_id: CLIENT_ID, callback: handleCredentialResponse, cancel_on_tap_outside: false}});
    google.accounts.id.renderButton(document.getElementById('googleButtonWrapper'), {{type: 'standard', shape: 'rectangular', theme: 'outline', size: 'large', text: 'signin_with'}});
    google.accounts.id.prompt();
  }} else {{
    throw new Error('GSI not loaded');
  }}
}} catch(e) {{
  document.getElementById('error').textContent = 'Popup sign-in unavailable.';
  document.getElementById('fallbackSection').style.display = 'block';
}}
</script>
</body>
</html>"""
    resp = HTMLResponse(content=html)
    # The callback accepts this state only from the browser that holds this cookie.
    resp.set_cookie(key=STATE_COOKIE_NAME, value=state, max_age=600, path="/api/auth/google",
                    httponly=True, samesite="lax", secure=COOKIE_SECURE)
    return resp

# =====================================================================
# GOOGLE OAUTH — credential handler
# =====================================================================

def _safe_redirect(url):
    """A path on this site, or "/". Never another host, so a crafted link can not send a signed-in user away."""
    try:
        u = urlsplit(str(url or ""))
        host = u.hostname
    except ValueError:
        return "/"
    if (u.scheme or u.netloc) and not (u.scheme == "https" and host == PRODUCTION_DOMAIN):
        return "/"
    path = urlunsplit(("", "", u.path or "/", u.query, u.fragment))
    if not path.startswith("/") or path.startswith("//") or "\\" in path or not path.isprintable():
        return "/"
    return path


def _google_identity(id_token):
    """Claims of a Google ID token issued for this app to a verified email; HTTPException otherwise."""
    if not GOOGLE_CLIENT_ID:
        raise HTTPException(503, "Google Sign-In is not configured")
    import requests as http
    try:
        verify = http.get("https://oauth2.googleapis.com/tokeninfo", params={"id_token": id_token}, timeout=10)
        info = verify.json() if verify.ok else None
    except (http.RequestException, ValueError):
        raise HTTPException(503, "Google did not answer. Please try again.")
    if not isinstance(info, dict) or info.get("aud") != GOOGLE_CLIENT_ID:
        raise HTTPException(401, "Invalid Google credential")
    if info.get("iss") not in ("accounts.google.com", "https://accounts.google.com"):
        raise HTTPException(401, "Invalid Google credential")
    # tokeninfo sends "true"/"false" as text, and the text "false" is truthy
    if not info.get("email") or str(info.get("email_verified")).lower() != "true":
        raise HTTPException(401, "Email not verified")
    return info


def _google_login(info):
    """Create or update the account for a verified Google identity; returns a new session id."""
    email = str(info["email"]).strip().lower()
    given_name = str(info.get("given_name", "") or "")
    family_name = str(info.get("family_name", "") or "")
    full_name = str(info.get("name", "") or "")
    now = datetime.utcnow().isoformat()
    user = _kv_get(f"auth:users:{email}")       # raises when the database is down, so a real account is never replaced
    if isinstance(user, dict):
        user.pop("password_hash", None)
        user["first_name"] = user.get("first_name") or given_name or full_name
        user["last_name"] = user.get("last_name") or family_name
    else:
        user = {"email": email, "first_name": given_name or full_name, "last_name": family_name,
                "created_at": now, "features": {}}
    user.update(google_uid=info.get("sub", ""), auth_provider="google", last_login=now)
    _kv_set(f"auth:users:{email}", user)
    sid = _session_id()
    _kv_set(f"auth:session:{sid}", {"email": email, "created_at": now}, ttl=SESSION_MAX_AGE)
    return sid


def _set_session_cookie(response, sid):
    response.set_cookie(key=SESSION_COOKIE_NAME, value=sid, max_age=SESSION_MAX_AGE, httponly=True, samesite="lax", secure=COOKIE_SECURE)


@app.post("/api/auth/google")
async def google_auth_handler(request: Request, body: dict, response: Response):
    origin = request.headers.get("origin")
    if origin and urlsplit(origin).netloc != request.headers.get("host"):
        raise HTTPException(403, "Sign-in must start on this site")
    credential = str(body.get("credential", "") or "")
    if not credential:
        raise HTTPException(400, "Missing credential")
    _set_session_cookie(response, _google_login(_google_identity(credential)))
    return {"ok": True}

# =====================================================================
# GOOGLE OAUTH — server-side redirect callback
# =====================================================================

def _callback_page(title, detail="", status=200):
    note = f"<p style='color:#f55;margin:12px 0'>{escape(str(detail))}</p>" if detail else ""
    return HTMLResponse(f"<html><body style='background:#1F1B14;color:#F1E4CE;font-family:sans-serif;display:flex;align-items:center;justify-content:center;min-height:100vh'><div style='text-align:center'><h2>{escape(title)}</h2>{note}<a href='/' style='color:#E8B778'>Back to home</a></div></body></html>", status_code=status)


@app.get("/api/auth/google/callback")
async def google_oauth_callback(request: Request, code: str = "", state: str = "", error: str = ""):
    if error or not code:
        return _callback_page("Sign-in cancelled or failed", error or "No authorization code received")

    own_state = request.cookies.get(STATE_COOKIE_NAME, "")
    if not state or not secrets.compare_digest(own_state.encode(), state.encode()):
        return _callback_page("Invalid or expired state", status=403)
    state_data = _kv_get(f"auth:oauth:state:{state}")
    if not isinstance(state_data, dict):
        return _callback_page("Invalid or expired state", status=403)
    _kv_delete(f"auth:oauth:state:{state}")

    # Exchange code for tokens
    import requests as http
    try:
        token_resp = http.post("https://oauth2.googleapis.com/token", data={
            "code": code,
            "client_id": GOOGLE_CLIENT_ID,
            "client_secret": GOOGLE_CLIENT_SECRET,
            "redirect_uri": f"https://{PRODUCTION_DOMAIN}/api/auth/google/callback",
            "grant_type": "authorization_code",
        }, timeout=10)
        id_token = token_resp.json().get("id_token", "") if token_resp.ok else ""
    except (http.RequestException, ValueError):
        id_token = ""
    if not id_token:
        return _callback_page("Token exchange failed", status=502)
    try:
        sid = _google_login(_google_identity(id_token))
    except HTTPException as e:
        return _callback_page("Sign-in failed", e.detail, e.status_code)

    resp = Response(status_code=302, headers={"Location": _safe_redirect(state_data.get("redirect"))})
    _set_session_cookie(resp, sid)
    resp.delete_cookie(STATE_COOKIE_NAME, path="/api/auth/google")
    return resp
