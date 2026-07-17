from flask import Flask, request, make_response
app = Flask(__name__)
FLAG = "CEITcyber{c00k13s_4r3_cl13nt_s1d3_n3v3r_trust}"

@app.route("/")
def index():
    role = request.cookies.get("role", "guest")
    if role == "admin":
        body = f"<h1>Admin Dashboard</h1><p>Welcome, admin!</p><p>{FLAG}</p>"
    else:
        body = ("<h1>User Dashboard</h1>"
                "<p>You are logged in as <b>guest</b>.</p>"
                "<p>Only admins can see the flag.</p>")
    resp = make_response(body)
    # set a default cookie the first time
    if "role" not in request.cookies:
        resp.set_cookie("role", "guest")
    return resp

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
