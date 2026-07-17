from flask import Flask, request
from markupsafe import escape
app = Flask(__name__)
FLAG = "CEITcyber{1d0r_just_ch4ng3_th3_numb3r}"

USERS = {
    "1": {"name": "Alice", "note": "Buy milk"},
    "2": {"name": "Bob",   "note": "Call mom"},
    "3": {"name": "Carol", "note": "Dentist at 3pm"},
    "1337": {"name": "admin", "note": FLAG},
}

STYLE = """<style>
*{box-sizing:border-box}
body{margin:0;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;color:#1a1d23;background:#f6f7f9;line-height:1.55;-webkit-font-smoothing:antialiased}
a{color:#4f46e5;text-decoration:none}a:hover{text-decoration:underline}
.nav{display:flex;align-items:center;justify-content:space-between;padding:0 24px;height:60px;background:#fff;border-bottom:1px solid #e4e7ec}
.brand{display:flex;align-items:center;gap:10px;font-weight:650;font-size:16px;color:#1a1d23}.brand:hover{text-decoration:none}
.logo{width:28px;height:28px;border-radius:7px;background:linear-gradient(135deg,#4f46e5,#7c74f0);display:flex;align-items:center;justify-content:center;color:#fff;font-weight:700;font-size:15px}
.container{max-width:620px;margin:0 auto;padding:40px 24px 64px}
.crumb{font-size:13px;color:#98a2b3;margin-bottom:14px}
.card{background:#fff;border:1px solid #e4e7ec;border-radius:12px;padding:0;box-shadow:0 1px 2px rgba(16,24,40,.05);overflow:hidden}
.phead{display:flex;align-items:center;gap:16px;padding:26px 28px;border-bottom:1px solid #eef0f3}
.pav{width:56px;height:56px;border-radius:50%;background:#e0e7ff;color:#4338ca;display:flex;align-items:center;justify-content:center;font-weight:650;font-size:22px}
.phead h1{font-size:20px;font-weight:700;margin:0}
.phead .id{color:#98a2b3;font-size:13px}
.prow{display:flex;padding:16px 28px;border-bottom:1px solid #f4f5f7}
.prow .k{width:150px;color:#667085;font-size:14px}
.prow .v{flex:1;font-size:14px;word-break:break-word}
.note-flag{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;color:#05603a}
.foot{padding:16px 28px;font-size:14px}
.empty{background:#fff;border:1px solid #e4e7ec;border-radius:12px;padding:32px;text-align:center;box-shadow:0 1px 2px rgba(16,24,40,.05)}
.empty h1{font-size:18px;margin:0 0 6px}.empty p{color:#667085;margin:0}
.footer{max-width:620px;margin:0 auto;padding:24px;color:#98a2b3;font-size:13px}
</style>"""

def shell(inner):
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Account · Meridian</title>{STYLE}</head>
<body>
<header class="nav">
  <a class="brand" href="/"><span class="logo">M</span> Meridian</a>
</header>
<main class="container">{inner}</main>
<footer class="footer">© 2026 Meridian, Inc. · Accounts</footer>
</body></html>"""

@app.route("/")
def index():
    uid = request.args.get("id", "1")
    u = USERS.get(uid)
    if not u:
        inner = f"""<div class="empty">
          <h1>Profile not found</h1>
          <p>No account exists for id={escape(uid)}.</p>
        </div>"""
        return shell(inner)
    is_flag = u["note"] == FLAG
    note_html = (f'<span class="note-flag">{escape(u["note"])}</span>'
                 if is_flag else escape(u["note"]))
    initial = escape(u["name"][:1].upper())
    inner = f"""<div class="crumb">Accounts / Profile #{escape(uid)}</div>
    <div class="card">
      <div class="phead">
        <div class="pav">{initial}</div>
        <div><h1>{escape(u['name'])}</h1><div class="id">User ID: {escape(uid)}</div></div>
      </div>
      <div class="prow"><div class="k">Name</div><div class="v">{escape(u['name'])}</div></div>
      <div class="prow"><div class="k">Private note</div><div class="v">{note_html}</div></div>
      <div class="foot"><a href="/?id=1">← Back to my profile</a></div>
    </div>"""
    return shell(inner)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
