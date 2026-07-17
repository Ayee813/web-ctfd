from flask import Flask, request, make_response
import base64, json, hmac, hashlib
app = Flask(__name__)
FLAG = "CEITcyber{jwt_n0n3_alg_1s_d4ng3r0us}"
SECRET = b"super-secret-signing-key-9f3a"

def b64url(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode()

def b64url_decode(s: str) -> bytes:
    s += "=" * (-len(s) % 4)
    return base64.urlsafe_b64decode(s)

def make_token(payload: dict) -> str:
    header = {"alg": "HS256", "typ": "JWT"}
    h = b64url(json.dumps(header).encode())
    p = b64url(json.dumps(payload).encode())
    sig = hmac.new(SECRET, f"{h}.{p}".encode(), hashlib.sha256).digest()
    return f"{h}.{p}.{b64url(sig)}"

def verify(token: str):
    try:
        h, p, s = token.split(".")
        header = json.loads(b64url_decode(h))
        payload = json.loads(b64url_decode(p))
        alg = header.get("alg", "").lower()
        # VULNERABLE: trusts the alg field; accepts "none" with no signature
        if alg == "none":
            return payload
        if alg == "hs256":
            expected = b64url(hmac.new(SECRET, f"{h}.{p}".encode(),
                                       hashlib.sha256).digest())
            if hmac.compare_digest(expected, s):
                return payload
        return None
    except Exception:
        return None

@app.route("/")
def index():
    token = request.cookies.get("session")
    if not token:
        payload = {"user": "guest", "admin": False}
        resp = make_response(
            "<h1>Welcome guest</h1>"
            "<p>You are not an admin. Only admins see the flag.</p>"
            "<p>A session token was just set in your cookies. Inspect it.</p>")
        resp.set_cookie("session", make_token(payload))
        return resp
    data = verify(token)
    if data and data.get("admin") is True:
        return f"<h1>Welcome admin!</h1><p>{FLAG}</p>"
    return ("<h1>Welcome guest</h1>"
            "<p>Token accepted, but you are not admin.</p>"
            "<p>Can you forge an admin token?</p>")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
