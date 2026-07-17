from flask import Flask, request
from markupsafe import escape
import subprocess
app = Flask(__name__)

# flag stored on the filesystem, not in the app
with open("/flag.txt", "w") as f:
    f.write("CEITcyber{c0mm4nd_1nj3ct10n_rc3_ftw}\n")

STYLE = """<style>
*{box-sizing:border-box}
body{margin:0;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;color:#1a1d23;background:#f6f7f9;line-height:1.55;-webkit-font-smoothing:antialiased}
a{color:#4f46e5;text-decoration:none}a:hover{text-decoration:underline}
.nav{display:flex;align-items:center;justify-content:space-between;padding:0 24px;height:60px;background:#fff;border-bottom:1px solid #e4e7ec}
.brand{display:flex;align-items:center;gap:10px;font-weight:650;font-size:16px;color:#1a1d23}.brand:hover{text-decoration:none}
.logo{width:28px;height:28px;border-radius:7px;background:linear-gradient(135deg,#4f46e5,#7c74f0);display:flex;align-items:center;justify-content:center;color:#fff;font-weight:700;font-size:15px}
.tag{font-size:12px;color:#667085;border:1px solid #e4e7ec;border-radius:6px;padding:3px 8px}
.container{max-width:780px;margin:0 auto;padding:40px 24px 64px}
h1{font-size:24px;font-weight:700;margin:0 0 4px;letter-spacing:-.01em}
.sub{color:#667085;margin:0 0 24px}
.card{background:#fff;border:1px solid #e4e7ec;border-radius:12px;padding:24px;box-shadow:0 1px 2px rgba(16,24,40,.05)}
.row{display:flex;gap:12px;align-items:flex-end;flex-wrap:wrap}
.field{flex:1;min-width:220px}
.field label{display:block;font-size:13px;font-weight:560;margin-bottom:6px;color:#344054}
.input{width:100%;padding:10px 12px;border:1px solid #d0d5dd;border-radius:8px;font-size:14px;font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;background:#fff}
.input:focus{outline:none;border-color:#4f46e5;box-shadow:0 0 0 3px rgba(79,70,229,.12)}
.btn{background:#4f46e5;color:#fff;border:none;border-radius:8px;padding:10px 20px;font-size:14px;font-weight:560;cursor:pointer;font-family:inherit;height:41px}.btn:hover{background:#4338ca}
.termhead{display:flex;align-items:center;gap:7px;background:#111827;padding:10px 14px;border-radius:10px 10px 0 0;margin-top:20px}
.dot{width:11px;height:11px;border-radius:50%}.d1{background:#ff5f56}.d2{background:#ffbd2e}.d3{background:#27c93f}
.termhead span{color:#9ca3af;font-size:12px;margin-left:8px;font-family:ui-monospace,monospace}
pre{background:#0f172a;color:#e2e8f0;margin:0;padding:16px;border-radius:0 0 10px 10px;overflow:auto;font-size:13px;font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;line-height:1.5;min-height:60px}
.footer{max-width:780px;margin:0 auto;padding:24px;color:#98a2b3;font-size:13px}
</style>"""

def render(host, out):
    term = ""
    if host:
        term = f"""<div class="termhead"><span class="dot d1"></span><span class="dot d2"></span><span class="dot d3"></span><span>ping {escape(host)}</span></div>
        <pre>{escape(out)}</pre>"""
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Network Diagnostics · Meridian</title>{STYLE}</head>
<body>
<header class="nav">
  <a class="brand" href="/"><span class="logo">M</span> Meridian <span class="tag">Ops Console</span></a>
</header>
<main class="container">
  <h1>Network Diagnostics</h1>
  <p class="sub">Run a quick reachability check from our edge network to any host.</p>
  <div class="card">
    <form method="GET" class="row">
      <div class="field"><label>Host or IP address</label>
        <input class="input" name="host" value="{escape(host) if host else '127.0.0.1'}"></div>
      <button class="btn">Run ping</button>
    </form>
    {term}
  </div>
</main>
<footer class="footer">© 2026 Meridian, Inc. · Ops Console</footer>
</body></html>"""

@app.route("/")
def index():
    host = request.args.get("host", "")
    out = ""
    if host:
        # VULNERABLE: user input passed to shell
        cmd = f"ping -c 1 {host}"
        try:
            out = subprocess.check_output(cmd, shell=True,
                    stderr=subprocess.STDOUT, timeout=5).decode()
        except Exception as e:
            out = str(e)
    return render(host, out)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
