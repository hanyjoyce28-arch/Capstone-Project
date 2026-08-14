from flask import Flask, request, jsonify

from predictor import predict
from validation import validate_input

from flask import Flask, request, jsonify

app = Flask(__name__)


# Home Page
@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "AI Cash Flow & Business Risk Predictor API is running.",
        "status": "success"
    })


# Predict Endpoint
@app.route("/predict", methods=["GET", "POST"])
def predict():

    if request.method == "GET":
        return jsonify({
            "company": "ABC Store",
            "income": 120000,
            "expenses": 85000,
            "receivables": 18000,
            "payables": 12000,
            "cash_flow": 41000,
            "risk_level": "Low",
            "recommendation": "Monitor expenses and improve receivable collection."
        })

    data = request.get_json()

    if not data:
        return jsonify({
            "status": "error",
            "message": "No input data provided."
        }), 400

    required_fields = [
        "company",
        "income",
        "expenses",
        "receivables",
        "payables"
    ]

    for field in required_fields:
        if field not in data:
            return jsonify({
                "status": "error",
                "message": f"Missing field: {field}"
            }), 400

    income = data["income"]
    expenses = data["expenses"]
    receivables = data["receivables"]
    payables = data["payables"]

    cash_flow = income - expenses + receivables - payables

    if cash_flow >= 50000:
        risk = "Low"
    elif cash_flow >= 10000:
        risk = "Medium"
    else:
        risk = "High"

    return jsonify({
        "status": "success",
        "prediction": {
            "company": data["company"],
            "cash_flow": cash_flow,
            "risk_level": risk,
            "recommendation": "Monitor expenses and improve receivable collection."
        }
    })


if __name__ == "__main__":
    app.run(debug=True)