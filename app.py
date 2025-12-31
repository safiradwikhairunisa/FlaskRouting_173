from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        nama = request.form.get("nm")
        return redirect(url_for("result", nama=nama))
    return render_template("index.html")

@app.route("/result/<nama>")
def result(nama):
    return render_template("result.html", nama=nama)

if __name__ == "__main__":
    app.run(debug=True)
