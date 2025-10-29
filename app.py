import os
from flask import Flask, render_template, request, jsonify
app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/greet", methods=["POST"])
def greet():
    data = request.get_json()
    name = data.get("name", "Friend")
    message = f"Hello {name}! You're awesome and capable of great things!"
    return jsonify({"greeting": message})

if __name__ == "__main__":
    port = int(os.getenv("PORT", 8000))
    app.run(host="0.0.0.0", port=port)
