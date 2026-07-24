from flask import Flask, request, jsonify
from seed import seed
from agent import handle_message

app = Flask(__name__)


@app.route("/chat", methods=["POST"])
def chat():
    body = request.get_json(force=True)
    message = body.get("message", "")
    return jsonify({"reply": handle_message(message)})


if __name__ == "__main__":
    seed()
    print(handle_message("Does Midnight Swirl have any allergens?"))
    print(handle_message("Order 2 Midnight Swirl for Alice"))
    app.run(host="0.0.0.0", port=8080, debug=True)
