from flask import Flask, request
import sqlite3, os
app = Flask(__name__)
FLAG = "CEITcyber{sql_1nj3ct10n_l0g1n_byp4ss_101}"
DB = "/tmp/app.db"

def init_db():
    if os.path.exists(DB):
        os.remove(DB)
    con = sqlite3.connect(DB)
    con.execute("CREATE TABLE users(username TEXT, password TEXT)")
    con.execute("INSERT INTO users VALUES('admin', 'S3cur3P4ssw0rd!x9')")
    con.commit(); con.close()

STYLE = """<style>
*{box-sizing:border-box}
body{margin:0;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;color:#1a1d23;background:#f6f7f9;line-height:1.55;-webkit-font-smoothing:antialiased;display:flex;flex-direction:column;min-height:100vh}
a{color:#4f46e5;text-decoration:none}a:hover{text-decoration:underline}
.nav{display:flex;align-items:center;padding:0 24px;height:60px;background:#fff;border-bottom:1px solid #e4e7ec}
.brand{display:flex;align-items:center;gap:10px;font-weight:650;font-size:16px;color:#1a1d23}.brand:hover{text-decoration:none}
.logo{width:28px;height:28px;border-radius:7px;background:linear-gradient(135deg,#4f46e5,#7c74f0);display:flex;align-items:center;justify-content:center;color:#fff;font-weight:700;font-size:15px}
.wrap{flex:1;display:flex;align-items:center;justify-content:center;padding:40px 24px}
.card{background:#fff;border:1px solid #e4e7ec;border-radius:14px;padding:36px;box-shadow:0 4px 16px rgba(16,24,40,.06);width:100%;max-width:400px}
h1{font-size:22px;font-weight:700;margin:0 0 4px;letter-spacing:-.01em;text-align:center}
.sub{color:#667085;text-align:center;margin:0 0 26px;font-size:14px}
.field{margin-bottom:16px}
.field label{display:block;font-size:13px;font-weight:560;margin-bottom:6px;color:#344054}
.input{width:100%;padding:11px 12px;border:1px solid #d0d5dd;border-radius:8px;font-size:14px;font-family:inherit;background:#fff}
.input:focus{outline:none;border-color:#4f46e5;box-shadow:0 0 0 3px rgba(79,70,229,.12)}
.btn{width:100%;background:#4f46e5;color:#fff;border:none;border-radius:8px;padding:11px 16px;font-size:15px;font-weight:560;cursor:pointer;font-family:inherit;margin-top:4px}.btn:hover{background:#4338ca}
.msg{margin-top:16px;padding:11px 14px;border-radius:8px;font-size:13px;background:#fef3f2;border:1px solid #fecdca;color:#b42318;word-break:break-word}
.success{background:#fff;border:1px solid #e4e7ec;border-radius:14px;padding:36px;box-shadow:0 4px 16px rgba(16,24,40,.06);width:100%;max-width:440px;text-align:center}
.flag{background:#ecfdf3;border:1px solid #a6f4c5;color:#05603a;padding:14px 16px;border-radius:8px;font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:14px;word-break:break-all;margin-top:18px}
.footer{padding:20px 24px;color:#98a2b3;font-size:13px;text-align:center}
</style>"""

def shell(inner):
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Sign in · Meridian</title>{STYLE}</head>
<body>
<header class="nav"><a class="brand" href="/"><span class="logo">M</span> Meridian</a></header>
<div class="wrap">{inner}</div>
<footer class="footer">© 2026 Meridian, Inc.</footer>
</body></html>"""

@app.route("/", methods=["GET", "POST"])
def index():
    msg = ""
    if request.method == "POST":
        u = request.form.get("username", "")
        p = request.form.get("password", "")
        # VULNERABLE: string concatenation, no parameterization
        q = f"SELECT * FROM users WHERE username='{u}' AND password='{p}'"
        con = sqlite3.connect(DB)
        try:
            row = con.execute(q).fetchone()
        except Exception as e:
            row = None
            msg = f"SQL error: {e}"
        con.close()
        if row:
            inner = f"""<div class="success">
              <h1>Welcome, {row[0]}!</h1>
              <p class="sub" style="margin-bottom:0">You are now signed in to your Meridian workspace.</p>
              <div class="flag">{FLAG}</div>
            </div>"""
            return shell(inner)
        elif not msg:
            msg = "Invalid username or password."

    msg_html = f'<div class="msg">{msg}</div>' if msg else ""
    inner = f"""<form class="card" method="POST">
      <h1>Sign in to Meridian</h1>
      <p class="sub">Enter your credentials to continue</p>
      <div class="field"><label>Username</label>
        <input class="input" name="username" placeholder="you@company.com" autocomplete="off"></div>
      <div class="field"><label>Password</label>
        <input class="input" name="password" type="password" placeholder="••••••••"></div>
      <button class="btn">Sign in</button>
      {msg_html}
    </form>"""
    return shell(inner)

init_db()
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
