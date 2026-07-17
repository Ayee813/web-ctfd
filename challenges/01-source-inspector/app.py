from flask import Flask
app = Flask(__name__)
FLAG = "CEITcyber{v13w_s0urc3_1s_y0ur_fr13nd}"

@app.route("/")
def index():
    return f"""<!DOCTYPE html>
<html>
<head><title>Welcome</title></head>
<body>
  <h1>My First Website</h1>
  <p>There is nothing to see here. Or is there?</p>
  <!-- TODO: remove this before launch: {FLAG} -->
  <script>
    // debug value, do not ship:
    var secretDebug = "not the flag, keep looking in the HTML :)";
  </script>
</body>
</html>"""

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
