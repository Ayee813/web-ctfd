from flask import Flask, request
from markupsafe import escape
app = Flask(__name__)
FLAG = "CEITcyber{cust0m_h34d3rs_unl0ck_th3_d00r}"

STYLE = """<style>
*{box-sizing:border-box}
body{margin:0;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;color:#1a1d23;background:#f6f7f9;line-height:1.55;-webkit-font-smoothing:antialiased}
a{color:#4f46e5;text-decoration:none}a:hover{text-decoration:underline}
.nav{display:flex;align-items:center;justify-content:space-between;padding:0 24px;height:60px;background:#fff;border-bottom:1px solid #e4e7ec}
.brand{display:flex;align-items:center;gap:10px;font-weight:650;font-size:16px;color:#1a1d23}.brand:hover{text-decoration:none}
.logo{width:28px;height:28px;border-radius:7px;background:linear-gradient(135deg,#4f46e5,#7c74f0);display:flex;align-items:center;justify-content:center;color:#fff;font-weight:700;font-size:15px}
.tag{font-size:12px;color:#667085;border:1px solid #e4e7ec;border-radius:6px;padding:3px 8px}
.container{max-width:720px;margin:0 auto;padding:48px 24px 64px}
.card{background:#fff;border:1px solid #e4e7ec;border-radius:12px;padding:32px;box-shadow:0 1px 2px rgba(16,24,40,.05)}
h1{font-size:24px;font-weight:700;margin:0 0 6px;letter-spacing:-.01em}
.muted{color:#667085}
.err{display:inline-block;padding:3px 10px;border-radius:999px;font-size:12px;font-weight:560;background:#fef3f2;color:#b42318;margin-bottom:16px}
.flag{background:#ecfdf3;border:1px solid #a6f4c5;color:#05603a;padding:14px 16px;border-radius:8px;font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:14px;word-break:break-all;margin-top:18px}
.kv{background:#f9fafb;border:1px solid #eef0f3;border-radius:8px;padding:14px 16px;margin-top:18px;font-size:14px}
.kv .k{color:#667085;font-size:12px;text-transform:uppercase;letter-spacing:.03em;font-weight:560}
.kv code{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:13px;word-break:break-all}
code{background:#eef0f3;padding:2px 6px;border-radius:5px;font-size:.9em;font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}
.footer{max-width:720px;margin:0 auto;padding:24px;color:#98a2b3;font-size:13px}
</style>"""

def layout(title, body):
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · Meridian API Gateway</title>{STYLE}</head>
<body>
<header class="nav">
  <a class="brand" href="/"><span class="logo">M</span> Meridian <span class="tag">API Gateway</span></a>
</header>
<main class="container">{body}</main>
<footer class="footer">© 2026 Meridian, Inc. · Internal service</footer>
</body></html>"""

@app.route("/")
def index():
    ua = request.headers.get("User-Agent", "")
    secret = request.headers.get("X-Secret-Access", "")
    if secret == "letmein":
        body = f"""<div class="card">
          <h1>Access granted</h1>
          <p class="muted">Your request carried a valid access header. Welcome to the internal endpoint.</p>
          <div class="flag">{FLAG}</div>
        </div>"""
        return layout("Access granted", body)
    body = f"""<div class="card">
      <span class="err">403 · Forbidden</span>
      <h1>Access denied</h1>
      <p class="muted">This endpoint is reserved for internal clients. Employee tooling authenticates by sending a special HTTP request header.</p>
      <p class="muted">Hint: the header is <code>X-Secret-Access</code>. Its value? Something you'd say to a bouncer.</p>
      <div class="kv"><div class="k">Detected User-Agent</div><div><code>{escape(ua)}</code></div></div>
    </div>"""
    return layout("Access denied", body)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
