from flask import Flask
app = Flask(__name__)
FLAG = "CEITcyber{v13w_s0urc3_1s_y0ur_fr13nd}"

STYLE = """<style>
*{box-sizing:border-box}
body{margin:0;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;color:#1a1d23;background:#f6f7f9;line-height:1.55;-webkit-font-smoothing:antialiased}
a{color:#4f46e5;text-decoration:none}a:hover{text-decoration:underline}
.nav{display:flex;align-items:center;justify-content:space-between;padding:0 24px;height:60px;background:#fff;border-bottom:1px solid #e4e7ec;position:sticky;top:0;z-index:10}
.brand{display:flex;align-items:center;gap:10px;font-weight:650;font-size:16px;color:#1a1d23}.brand:hover{text-decoration:none}
.logo{width:28px;height:28px;border-radius:7px;background:linear-gradient(135deg,#4f46e5,#7c74f0);display:flex;align-items:center;justify-content:center;color:#fff;font-weight:700;font-size:15px}
.nav-links{display:flex;gap:22px;align-items:center;font-size:14px}.nav-links a{color:#667085}
.hero{max-width:820px;margin:0 auto;padding:72px 24px 40px;text-align:center}
.eyebrow{color:#4f46e5;font-weight:600;font-size:13px;letter-spacing:.04em;text-transform:uppercase;margin-bottom:14px}
h1{font-size:44px;font-weight:720;margin:0 0 18px;letter-spacing:-.02em;line-height:1.1}
.lead{font-size:18px;color:#667085;max-width:560px;margin:0 auto 28px}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;background:#4f46e5;color:#fff;border:none;border-radius:8px;padding:12px 20px;font-size:15px;font-weight:560;cursor:pointer;font-family:inherit}.btn:hover{background:#4338ca;text-decoration:none}
.btn-ghost{background:#fff;color:#344054;border:1px solid #d0d5dd;margin-left:10px}.btn-ghost:hover{background:#f9fafb}
.features{max-width:960px;margin:24px auto 0;padding:0 24px;display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:20px}
.feature{background:#fff;border:1px solid #e4e7ec;border-radius:12px;padding:24px;box-shadow:0 1px 2px rgba(16,24,40,.05)}
.feature .ic{width:38px;height:38px;border-radius:9px;background:#eef2ff;color:#4f46e5;display:flex;align-items:center;justify-content:center;font-size:18px;margin-bottom:14px}
.feature h3{margin:0 0 6px;font-size:16px}.feature p{margin:0;color:#667085;font-size:14px}
.footer{max-width:960px;margin:56px auto 0;padding:24px;color:#98a2b3;font-size:13px;border-top:1px solid #eef0f3}
</style>"""

@app.route("/")
def index():
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Meridian — Ship better software</title>
{STYLE}
</head>
<body>
<!-- TODO: remove this before launch: {FLAG} -->
<header class="nav">
  <a class="brand" href="/"><span class="logo">M</span> Meridian</a>
  <nav class="nav-links">
    <a href="#">Product</a><a href="#">Pricing</a><a href="#">Docs</a><a href="#">Sign in</a>
  </nav>
</header>
<section class="hero">
  <div class="eyebrow">Now in public beta</div>
  <h1>The workspace for high‑performing teams</h1>
  <p class="lead">Meridian brings your projects, docs, and deployments into one clean place — so your team can move faster with less noise.</p>
  <div>
    <a class="btn" href="#">Get started free</a>
    <a class="btn btn-ghost" href="#">Book a demo</a>
  </div>
</section>
<section class="features">
  <div class="feature"><div class="ic">◆</div><h3>Unified projects</h3><p>Track work across teams with boards, timelines, and automations that stay out of your way.</p></div>
  <div class="feature"><div class="ic">◈</div><h3>Live docs</h3><p>Write and share documentation that updates alongside your code and releases.</p></div>
  <div class="feature"><div class="ic">▲</div><h3>One‑click deploys</h3><p>Ship to production with confidence using previews, rollbacks, and audit logs.</p></div>
</section>
<footer class="footer">© 2026 Meridian, Inc. · Made for builders.</footer>
<script>
  // debug value, do not ship:
  var secretDebug = "not the flag, keep looking in the HTML :)";
</script>
</body>
</html>"""

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
