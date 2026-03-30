from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html", response=None)

@app.route("/contact", methods=["POST"])
def contact():
    name = request.form.get("name", "").strip()
    message = request.form.get("message", "").strip()

    if not name or not message:
        return render_template("index.html", response="Please fill all fields!")

    return render_template("index.html", response=f"Thanks {name}, we received your message!")

if __name__ == "__main__":
    app.run(debug=True)