from flask import Flask, request
app = Flask(__name__)
FLAG = "CEITcyber{1d0r_just_ch4ng3_th3_numb3r}"

USERS = {
    "1": {"name": "Alice", "note": "Buy milk"},
    "2": {"name": "Bob",   "note": "Call mom"},
    "3": {"name": "Carol", "note": "Dentist at 3pm"},
    "1337": {"name": "admin", "note": FLAG},
}

@app.route("/")
def index():
    uid = request.args.get("id", "1")
    u = USERS.get(uid)
    if not u:
        return f"<h1>No such user</h1><p>Try another id. You are viewing id={uid}.</p>"
    return (f"<h1>Profile</h1>"
            f"<p>You are logged in as user id=1 (Alice).</p>"
            f"<p><b>Name:</b> {u['name']}</p>"
            f"<p><b>Private note:</b> {u['note']}</p>"
            f'<p><a href="/?id=1">back to my profile</a></p>')

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
