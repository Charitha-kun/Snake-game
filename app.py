from flask import Flask, request, jsonify

app = Flask(_name_)

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message", "")

    # simple dummy response (can upgrade later)
    response = f"You said: {user_message}"

    return jsonify({
        "response": response
    })

if _name_ == "_main_":
    app.run(debug=True)
