from flask import Flask, request, make_response
app = Flask(__name__)
FLAG = "CEITcyber{c00k13s_4r3_cl13nt_s1d3_n3v3r_trust}"

STYLE = """<style>
*{box-sizing:border-box}
body{margin:0;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;color:#1a1d23;background:#f6f7f9;line-height:1.55;-webkit-font-smoothing:antialiased}
a{color:#4f46e5;text-decoration:none}a:hover{text-decoration:underline}
.nav{display:flex;align-items:center;justify-content:space-between;padding:0 24px;height:60px;background:#fff;border-bottom:1px solid #e4e7ec}
.brand{display:flex;align-items:center;gap:10px;font-weight:650;font-size:16px;color:#1a1d23}.brand:hover{text-decoration:none}
.logo{width:28px;height:28px;border-radius:7px;background:linear-gradient(135deg,#4f46e5,#7c74f0);display:flex;align-items:center;justify-content:center;color:#fff;font-weight:700;font-size:15px}
.pill{display:flex;align-items:center;gap:8px;font-size:14px;color:#344054}
.avatar{width:30px;height:30px;border-radius:50%;background:#e0e7ff;color:#4338ca;display:flex;align-items:center;justify-content:center;font-weight:600;font-size:13px}
.container{max-width:820px;margin:0 auto;padding:40px 24px 64px}
h1{font-size:24px;font-weight:700;margin:0 0 4px;letter-spacing:-.01em}
.sub{color:#667085;margin:0 0 28px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:16px;margin-bottom:20px}
.stat{background:#fff;border:1px solid #e4e7ec;border-radius:12px;padding:20px;box-shadow:0 1px 2px rgba(16,24,40,.05)}
.stat .k{font-size:12px;color:#667085;text-transform:uppercase;letter-spacing:.03em;font-weight:560}
.stat .v{font-size:26px;font-weight:700;margin-top:6px}
.card{background:#fff;border:1px solid #e4e7ec;border-radius:12px;padding:28px;box-shadow:0 1px 2px rgba(16,24,40,.05)}
.badge{display:inline-block;padding:3px 10px;border-radius:999px;font-size:12px;font-weight:560}
.badge-guest{background:#f2f4f7;color:#475467}.badge-admin{background:#eef2ff;color:#4338ca}
.notice{background:#f9fafb;border:1px solid #eef0f3;border-radius:8px;padding:14px 16px;color:#667085;font-size:14px;margin-top:8px}
.flag{background:#ecfdf3;border:1px solid #a6f4c5;color:#05603a;padding:14px 16px;border-radius:8px;font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:14px;word-break:break-all;margin-top:16px}
.footer{max-width:820px;margin:0 auto;padding:24px;color:#98a2b3;font-size:13px}
</style>"""

def layout(title, role, body):
    letter = "A" if role == "admin" else "G"
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · Meridian</title>{STYLE}</head>
<body>
<header class="nav">
  <a class="brand" href="/"><span class="logo">M</span> Meridian</a>
  <div class="pill"><span class="avatar">{letter}</span><span>{role}</span></div>
</header>
<main class="container">{body}</main>
<footer class="footer">© 2026 Meridian, Inc. · Dashboard</footer>
</body></html>"""

@app.route("/")
def index():
    role = request.cookies.get("role", "guest")
    if role == "admin":
        body = f"""<h1>Admin Dashboard</h1>
        <p class="sub">Welcome back, admin. Here is the org-wide overview.</p>
        <div class="grid">
          <div class="stat"><div class="k">Active users</div><div class="v">1,284</div></div>
          <div class="stat"><div class="k">Projects</div><div class="v">47</div></div>
          <div class="stat"><div class="k">Uptime</div><div class="v">99.9%</div></div>
        </div>
        <div class="card">
          <span class="badge badge-admin">Administrator</span>
          <h1 style="font-size:18px;margin-top:14px">Restricted content</h1>
          <p class="sub" style="margin-bottom:0">The following is visible to administrators only:</p>
          <div class="flag">{FLAG}</div>
        </div>"""
    else:
        body = """<h1>Your Dashboard</h1>
        <p class="sub">You are signed in as <b>guest</b>.</p>
        <div class="grid">
          <div class="stat"><div class="k">Your projects</div><div class="v">0</div></div>
          <div class="stat"><div class="k">Tasks due</div><div class="v">0</div></div>
          <div class="stat"><div class="k">Plan</div><div class="v">Free</div></div>
        </div>
        <div class="card">
          <span class="badge badge-guest">Guest</span>
          <h1 style="font-size:18px;margin-top:14px">Restricted content</h1>
          <div class="notice">This section is restricted to administrators. Your current role does not have access.</div>
        </div>"""
    resp = make_response(layout("Dashboard", role, body))
    if "role" not in request.cookies:
        resp.set_cookie("role", "guest")
    return resp

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
