from flask import Flask, request, jsonify
from predict import predict_email

app = Flask(__name__)

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()
    email = data.get("email", "")

    if not email:
        return jsonify({"error": "email field is required"}), 400

    result = predict_email(email)
    return jsonify(result)

if __name__ == "__main__":
    app.run(port=5000)