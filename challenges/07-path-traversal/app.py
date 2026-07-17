from flask import Flask, request
import os
app = Flask(__name__)

os.makedirs("/app/pages", exist_ok=True)
open("/app/pages/home.txt", "w").write("Welcome to our site!")
open("/app/pages/about.txt", "w").write("We are a fake company.")
open("/flag.txt", "w").write("CEITcyber{p4th_tr4v3rs4l_d0t_dot_sl4sh}\n")

MENU = """<h1>Page Viewer</h1>
<p><a href="/?file=home.txt">home</a> |
   <a href="/?file=about.txt">about</a></p>
<pre>{out}</pre>"""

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
    return MENU.format(out=out)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
