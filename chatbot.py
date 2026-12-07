from flask import Flask, render_template, request, jsonify
from bot_engine import get_reply

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    message = str(data.get("message", ""))
    return jsonify(get_reply(message))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)