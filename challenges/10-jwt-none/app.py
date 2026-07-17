from flask import Flask, request, make_response
import base64, json, hmac, hashlib
app = Flask(__name__)
FLAG = "CEITcyber{jwt_n0n3_alg_1s_d4ng3r0us}"
SECRET = b"super-secret-signing-key-9f3a"

def b64url(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode()

def b64url_decode(s: str) -> bytes:
    s += "=" * (-len(s) % 4)
    return base64.urlsafe_b64decode(s)

def make_token(payload: dict) -> str:
    header = {"alg": "HS256", "typ": "JWT"}
    h = b64url(json.dumps(header).encode())
    p = b64url(json.dumps(payload).encode())
    sig = hmac.new(SECRET, f"{h}.{p}".encode(), hashlib.sha256).digest()
    return f"{h}.{p}.{b64url(sig)}"

def verify(token: str):
    try:
        h, p, s = token.split(".")
        header = json.loads(b64url_decode(h))
        payload = json.loads(b64url_decode(p))
        alg = header.get("alg", "").lower()
        # VULNERABLE: trusts the alg field; accepts "none" with no signature
        if alg == "none":
            return payload
        if alg == "hs256":
            expected = b64url(hmac.new(SECRET, f"{h}.{p}".encode(),
                                       hashlib.sha256).digest())
            if hmac.compare_digest(expected, s):
                return payload
        return None
    except Exception:
        return None

STYLE = """<style>
*{box-sizing:border-box}
body{margin:0;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;color:#1a1d23;background:#f6f7f9;line-height:1.55;-webkit-font-smoothing:antialiased}
a{color:#4f46e5;text-decoration:none}a:hover{text-decoration:underline}
.nav{display:flex;align-items:center;justify-content:space-between;padding:0 24px;height:60px;background:#fff;border-bottom:1px solid #e4e7ec}
.brand{display:flex;align-items:center;gap:10px;font-weight:650;font-size:16px;color:#1a1d23}.brand:hover{text-decoration:none}
.logo{width:28px;height:28px;border-radius:7px;background:linear-gradient(135deg,#4f46e5,#7c74f0);display:flex;align-items:center;justify-content:center;color:#fff;font-weight:700;font-size:15px}
.tag{font-size:12px;color:#667085;border:1px solid #e4e7ec;border-radius:6px;padding:3px 8px}
.container{max-width:680px;margin:0 auto;padding:48px 24px 64px}
.card{background:#fff;border:1px solid #e4e7ec;border-radius:12px;padding:32px;box-shadow:0 1px 2px rgba(16,24,40,.05)}
h1{font-size:24px;font-weight:700;margin:0 0 8px;letter-spacing:-.01em}
.muted{color:#667085}
.badge{display:inline-block;padding:3px 10px;border-radius:999px;font-size:12px;font-weight:560;margin-bottom:16px}
.badge-guest{background:#f2f4f7;color:#475467}.badge-admin{background:#eef2ff;color:#4338ca}
.notice{background:#f9fafb;border:1px solid #eef0f3;border-radius:8px;padding:14px 16px;color:#475467;font-size:14px;margin-top:16px}
.notice code{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:13px}
.flag{background:#ecfdf3;border:1px solid #a6f4c5;color:#05603a;padding:14px 16px;border-radius:8px;font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:14px;word-break:break-all;margin-top:18px}
.footer{max-width:680px;margin:0 auto;padding:24px;color:#98a2b3;font-size:13px}
</style>"""

def shell(title, inner):
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · Meridian Console</title>{STYLE}</head>
<body>
<header class="nav">
  <a class="brand" href="/"><span class="logo">M</span> Meridian <span class="tag">Console</span></a>
</header>
<main class="container"><div class="card">{inner}</div></main>
<footer class="footer">© 2026 Meridian, Inc. · Console</footer>
</body></html>"""

@app.route("/")
def index():
    token = request.cookies.get("session")
    if not token:
        payload = {"user": "guest", "admin": False}
        inner = """<span class="badge badge-guest">Guest session</span>
          <h1>Welcome, guest</h1>
          <p class="muted">You are signed in with a limited session. Admin tools and the flag are restricted to administrator accounts.</p>
          <div class="notice">A session token was just issued and stored in your <code>session</code> cookie. Inspect it to learn how your access level is decided.</div>"""
        resp = make_response(shell("Console", inner))
        resp.set_cookie("session", make_token(payload))
        return resp
    data = verify(token)
    if data and data.get("admin") is True:
        inner = f"""<span class="badge badge-admin">Administrator</span>
          <h1>Welcome, admin</h1>
          <p class="muted">Your session was accepted with administrator privileges.</p>
          <div class="flag">{FLAG}</div>"""
        return shell("Admin Console", inner)
    inner = """<span class="badge badge-guest">Guest session</span>
      <h1>Welcome, guest</h1>
      <p class="muted">Your token was accepted, but it does not grant administrator access.</p>
      <div class="notice">Can you forge a token that convinces the server you are an admin?</div>"""
    return shell("Console", inner)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
