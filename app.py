from flask import Flask, render_template, request

app = Flask(__name__)

correctpass = 141236


@app.route("/", methods=["GET", "POST"])
def index():
    return render_template("hello.html")

@app.route("/second.html", methods=["GET", "POST"])
def second():
    if request.method == "POST":
        parole = request.form.get("input1")
        if parole == str(correctpass):
            return render_template("third.html")
    return render_template("second.html")


@app.route("/third.html")
def third():
    return render_template("third.html")


