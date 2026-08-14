def predict(data):

    income = float(data["income"])
    expenses = float(data["expenses"])
    receivables = float(data["receivables"])
    payables = float(data["payables"])

    cash_flow = income + receivables - expenses - payables

    if cash_flow >= 50000:

        risk = "Very Low"

    elif cash_flow >= 20000:

        risk = "Low"

    elif cash_flow >= 0:

        risk = "Medium"

    else:

        risk = "High"

    return {

        "company": data["company"],

        "cash_flow": cash_flow,

        "risk_level": risk,

        "recommendation": "Monitor expenses and improve receivable collection."

    }