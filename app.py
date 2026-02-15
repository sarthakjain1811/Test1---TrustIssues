from orchestrator import Orchestrator
from flask import Flask, request, jsonify

app = Flask(__name__)
orchestrator = Orchestrator()

@app.route("/chat", methods=["POST"])
def chat():
    user_input = request.json.get("message")
    response = orchestrator.route(user_input)
    return jsonify({"response": response})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
