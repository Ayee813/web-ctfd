from flask import Flask, request
app = Flask(__name__)
FLAG = "CEITcyber{cust0m_h34d3rs_unl0ck_th3_d00r}"

@app.route("/")
def index():
    ua = request.headers.get("User-Agent", "")
    secret = request.headers.get("X-Secret-Access", "")
    if secret == "letmein":
        return f"<h1>Access Granted</h1><p>{FLAG}</p>"
    hint = ("<h1>403-ish</h1>"
            "<p>Access denied. Employees send a special HTTP header.</p>"
            "<p>Hint: the header is <code>X-Secret-Access</code>. "
            "Its value? Something you'd say to a bouncer.</p>"
            f"<p>Your User-Agent was: {ua}</p>")
    return hint

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
