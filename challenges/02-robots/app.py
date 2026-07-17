from flask import Flask, Response
app = Flask(__name__)
FLAG = "CEITcyber{r0b0ts_txt_r3v34ls_s3cr3ts}"

STYLE = """<style>
*{box-sizing:border-box}
body{margin:0;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;color:#1a1d23;background:#f6f7f9;line-height:1.55;-webkit-font-smoothing:antialiased}
a{color:#4f46e5;text-decoration:none}a:hover{text-decoration:underline}
.nav{display:flex;align-items:center;justify-content:space-between;padding:0 24px;height:60px;background:#fff;border-bottom:1px solid #e4e7ec}
.brand{display:flex;align-items:center;gap:10px;font-weight:650;font-size:16px;color:#1a1d23}.brand:hover{text-decoration:none}
.logo{width:28px;height:28px;border-radius:7px;background:linear-gradient(135deg,#4f46e5,#7c74f0);display:flex;align-items:center;justify-content:center;color:#fff;font-weight:700;font-size:15px}
.nav-links{display:flex;gap:22px;align-items:center;font-size:14px}.nav-links a{color:#667085}
.container{max-width:760px;margin:0 auto;padding:48px 24px 64px}
.card{background:#fff;border:1px solid #e4e7ec;border-radius:12px;padding:32px;box-shadow:0 1px 2px rgba(16,24,40,.05)}
h1{font-size:28px;font-weight:700;margin:0 0 10px;letter-spacing:-.01em}
.muted{color:#667085}
.badge{display:inline-block;padding:3px 10px;border-radius:999px;font-size:12px;font-weight:560;background:#ecfdf3;color:#027a48;margin-bottom:16px}
.flag{background:#ecfdf3;border:1px solid #a6f4c5;color:#05603a;padding:14px 16px;border-radius:8px;font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:14px;word-break:break-all;margin-top:18px}
.footer{max-width:760px;margin:0 auto;padding:24px;color:#98a2b3;font-size:13px}
</style>"""

def layout(title, body):
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · Meridian</title>{STYLE}</head>
<body>
<header class="nav">
  <a class="brand" href="/"><span class="logo">M</span> Meridian</a>
  <nav class="nav-links"><a href="/">Home</a><a href="#">Blog</a><a href="#">Contact</a></nav>
</header>
<main class="container">{body}</main>
<footer class="footer">© 2026 Meridian, Inc.</footer>
</body></html>"""

@app.route("/")
def index():
    body = """<div class="card">
      <span class="badge">● All systems operational</span>
      <h1>Welcome to Meridian</h1>
      <p class="muted">This is our public marketing site. Everything published here is available to anyone — product updates, documentation, and company news.</p>
      <p class="muted">Looking for something? Try our <a href="#">Help Center</a> or <a href="#">Contact us</a>.</p>
    </div>"""
    return layout("Home", body)

@app.route("/robots.txt")
def robots():
    return Response("User-agent: *\nDisallow: /s3cr3t-admin-p4nel/\n",
                    mimetype="text/plain")

@app.route("/s3cr3t-admin-p4nel/")
def secret():
    body = f"""<div class="card">
      <h1>Admin Panel</h1>
      <p class="muted">You reached an internal path that was excluded from search engines — but exclusion is not protection.</p>
      <div class="flag">{FLAG}</div>
    </div>"""
    return layout("Admin Panel", body)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
