from flask import Flask, request
import subprocess
app = Flask(__name__)

# flag stored on the filesystem, not in the app
with open("/flag.txt", "w") as f:
    f.write("CEITcyber{c0mm4nd_1nj3ct10n_rc3_ftw}\n")

FORM = """<h1>Network Ping Tool</h1>
<form method="GET">
  Host to ping: <input name="host" value="127.0.0.1">
  <button>Ping</button>
</form>
<pre>{out}</pre>"""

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
    return FORM.format(out=out)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
