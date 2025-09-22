from flask import Flask, request, render_template

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    mensaje = None
    if request.method == "POST":
        nombre = request.form["nombre"]
        mensaje = f"¡Hola {nombre}, bienvenido a tu aplicativo web!"
    return render_template("index.html", mensaje=mensaje)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
