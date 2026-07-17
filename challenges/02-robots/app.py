from flask import Flask, Response
app = Flask(__name__)
FLAG = "CEITcyber{r0b0ts_txt_r3v34ls_s3cr3ts}"

@app.route("/")
def index():
    return "<h1>Home</h1><p>Welcome. Everything here is public.</p>"

@app.route("/robots.txt")
def robots():
    return Response("User-agent: *\nDisallow: /s3cr3t-admin-p4nel/\n",
                    mimetype="text/plain")

@app.route("/s3cr3t-admin-p4nel/")
def secret():
    return f"<h1>Admin Panel</h1><p>You found the hidden path!</p><p>{FLAG}</p>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
