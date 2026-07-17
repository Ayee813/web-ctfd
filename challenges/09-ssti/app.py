from flask import Flask, request, render_template_string
app = Flask(__name__)

# The real flag lives on disk so SSTI -> RCE is needed to read it
with open("/flag.txt", "w") as f:
    f.write("CEITcyber{sst1_jinj4_2_rc3_pwn3d}\n")

STYLE = """<style>
*{box-sizing:border-box}
body{margin:0;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;color:#1a1d23;background:#f6f7f9;line-height:1.55;-webkit-font-smoothing:antialiased}
a{color:#4f46e5;text-decoration:none}a:hover{text-decoration:underline}
.nav{display:flex;align-items:center;justify-content:space-between;padding:0 24px;height:60px;background:#fff;border-bottom:1px solid #e4e7ec}
.brand{display:flex;align-items:center;gap:10px;font-weight:650;font-size:16px;color:#1a1d23}.brand:hover{text-decoration:none}
.logo{width:28px;height:28px;border-radius:7px;background:linear-gradient(135deg,#4f46e5,#7c74f0);display:flex;align-items:center;justify-content:center;color:#fff;font-weight:700;font-size:15px}
.tag{font-size:12px;color:#667085;border:1px solid #e4e7ec;border-radius:6px;padding:3px 8px}
.container{max-width:680px;margin:0 auto;padding:40px 24px 64px}
h1{font-size:24px;font-weight:700;margin:0 0 4px;letter-spacing:-.01em}
.sub{color:#667085;margin:0 0 24px}
.panel{background:#fff;border:1px solid #e4e7ec;border-radius:12px;padding:24px;box-shadow:0 1px 2px rgba(16,24,40,.05)}
.row{display:flex;gap:12px}
.input{flex:1;padding:11px 12px;border:1px solid #d0d5dd;border-radius:8px;font-size:14px;font-family:inherit;background:#fff}
.input:focus{outline:none;border-color:#4f46e5;box-shadow:0 0 0 3px rgba(79,70,229,.12)}
.btn{background:#4f46e5;color:#fff;border:none;border-radius:8px;padding:11px 20px;font-size:14px;font-weight:560;cursor:pointer;font-family:inherit;white-space:nowrap}.btn:hover{background:#4338ca}
.preview{margin-top:22px}
.card-inner{background:linear-gradient(135deg,#eef2ff,#f5f3ff);border:1px solid #e0e7ff;border-radius:14px;padding:40px 32px;text-align:center}
.card-title{font-size:12px;text-transform:uppercase;letter-spacing:.08em;color:#7c74f0;font-weight:600;margin-bottom:14px}
.card-msg{font-size:26px;font-weight:700;color:#312e81;letter-spacing:-.01em}
.footer{max-width:680px;margin:0 auto;padding:24px;color:#98a2b3;font-size:13px}
</style>"""

@app.route("/")
def index():
    name = request.args.get("name", "stranger")
    # VULNERABLE: user input concatenated straight into the template
    template = f"""
    <form class="row" method="GET">
      <input class="input" name="name" value="{{{{ request.args.name }}}}" placeholder="Type a name…">
      <button class="btn">Generate card</button>
    </form>
    <div class="preview">
      <div class="card-inner">
        <div class="card-title">A note just for you</div>
        <div class="card-msg">Hello, {name}!</div>
      </div>
    </div>
    """
    rendered = render_template_string(template)
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Greeting Card Generator · Meridian</title>{STYLE}</head>
<body>
<header class="nav">
  <a class="brand" href="/"><span class="logo">M</span> Meridian <span class="tag">Cards</span></a>
</header>
<main class="container">
  <h1>Greeting Card Generator</h1>
  <p class="sub">Create a personalized card in seconds. Enter a name to preview your message.</p>
  <div class="panel">{rendered}</div>
</main>
<footer class="footer">© 2026 Meridian, Inc. · Cards</footer>
</body></html>"""

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
