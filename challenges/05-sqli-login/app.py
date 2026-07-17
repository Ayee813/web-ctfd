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

FORM = """<h1>Login</h1>
<form method="POST">
  Username: <input name="username"><br>
  Password: <input name="password" type="password"><br>
  <button>Login</button>
</form>
<p>{msg}</p>"""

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
            return f"<h1>Welcome, {row[0]}!</h1><p>{FLAG}</p>"
        elif not msg:
            msg = "Invalid credentials."
    return FORM.format(msg=msg)

init_db()
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
