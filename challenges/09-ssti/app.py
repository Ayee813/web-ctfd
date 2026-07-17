from flask import Flask, request, render_template_string
app = Flask(__name__)

# The real flag lives on disk so SSTI -> RCE is needed to read it
with open("/flag.txt", "w") as f:
    f.write("CEITcyber{sst1_jinj4_2_rc3_pwn3d}\n")

@app.route("/")
def index():
    name = request.args.get("name", "stranger")
    # VULNERABLE: user input concatenated straight into the template
    template = f"""
    <h1>Greeting Card Generator</h1>
    <form method="GET"><input name="name" value="{{{{ request.args.name }}}}">
    <button>Greet</button></form>
    <h2>Hello, {name}!</h2>
    <p>Try entering your name above.</p>
    """
    return render_template_string(template)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
