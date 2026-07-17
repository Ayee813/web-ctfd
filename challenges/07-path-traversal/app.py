from flask import Flask, request
from markupsafe import escape
import os
app = Flask(__name__)

os.makedirs("/app/pages", exist_ok=True)
open("/app/pages/home.txt", "w").write("Welcome to our site!")
open("/app/pages/about.txt", "w").write("We are a fake company.")
open("/flag.txt", "w").write("CEITcyber{p4th_tr4v3rs4l_d0t_dot_sl4sh}\n")

STYLE = """<style>
*{box-sizing:border-box}
body{margin:0;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;color:#1a1d23;background:#f6f7f9;line-height:1.55;-webkit-font-smoothing:antialiased}
a{color:#4f46e5;text-decoration:none}a:hover{text-decoration:underline}
.nav{display:flex;align-items:center;justify-content:space-between;padding:0 24px;height:60px;background:#fff;border-bottom:1px solid #e4e7ec}
.brand{display:flex;align-items:center;gap:10px;font-weight:650;font-size:16px;color:#1a1d23}.brand:hover{text-decoration:none}
.logo{width:28px;height:28px;border-radius:7px;background:linear-gradient(135deg,#4f46e5,#7c74f0);display:flex;align-items:center;justify-content:center;color:#fff;font-weight:700;font-size:15px}
.tag{font-size:12px;color:#667085;border:1px solid #e4e7ec;border-radius:6px;padding:3px 8px}
.layout{max-width:900px;margin:0 auto;padding:36px 24px 64px;display:grid;grid-template-columns:200px 1fr;gap:28px}
.side h4{font-size:12px;text-transform:uppercase;letter-spacing:.04em;color:#667085;margin:0 0 10px}
.side a{display:block;padding:8px 12px;border-radius:8px;color:#344054;font-size:14px;margin-bottom:2px}
.side a:hover{background:#eef0f3;text-decoration:none}
h1{font-size:24px;font-weight:700;margin:0 0 4px;letter-spacing:-.01em}
.sub{color:#667085;margin:0 0 20px}
.doc{background:#fff;border:1px solid #e4e7ec;border-radius:12px;padding:26px;box-shadow:0 1px 2px rgba(16,24,40,.05);min-height:140px}
.doc .empty{color:#98a2b3;font-size:14px}
pre{margin:0;white-space:pre-wrap;word-break:break-word;font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:14px;color:#1a1d23}
.footer{max-width:900px;margin:0 auto;padding:24px;color:#98a2b3;font-size:13px}
@media(max-width:640px){.layout{grid-template-columns:1fr}}
</style>"""

@app.route("/")
def index():
    fn = request.args.get("file", "")
    out = ""
    if fn:
        # VULNERABLE: no sanitization of path
        try:
            with open("/app/pages/" + fn) as f:
                out = f.read()
        except Exception as e:
            out = str(e)
    if fn:
        content = f'<pre>{escape(out)}</pre>'
    else:
        content = '<p class="empty">Select a page from the menu to view its contents.</p>'
    title = escape(fn) if fn else "Documentation"
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Page Viewer · Meridian</title>{STYLE}</head>
<body>
<header class="nav">
  <a class="brand" href="/"><span class="logo">M</span> Meridian <span class="tag">Docs</span></a>
</header>
<div class="layout">
  <aside class="side">
    <h4>Pages</h4>
    <a href="/?file=home.txt">Home</a>
    <a href="/?file=about.txt">About us</a>
  </aside>
  <main>
    <h1>Page Viewer</h1>
    <p class="sub">Browse published pages from the content library.</p>
    <div class="doc"><h1 style="font-size:16px;margin-bottom:12px">{title}</h1>{content}</div>
  </main>
</div>
<footer class="footer">© 2026 Meridian, Inc. · Docs</footer>
</body></html>"""

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
