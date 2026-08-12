def predict(data):
    required=["company","income","expenses","receivables","payables"]
    for key in required:
        if key not in data:
            return {"error":f"Missing field: {key}"}

    try:
        income=float(data["income"])
        expenses=float(data["expenses"])
        receivables=float(data["receivables"])
        payables=float(data["payables"])
    except:
        return {"error":"Numeric fields are invalid"}

    if min(income,expenses,receivables,payables)<0:
        return {"error":"Values cannot be negative"}

    cash_flow=income+receivables-expenses-payables

    if cash_flow>=50000:
        status,risk="Excellent","Very Low"
    elif cash_flow>=20000:
        status,risk="Healthy","Low"
    elif cash_flow>=0:
        status,risk="Average","Medium"
    else:
        status,risk="Negative","High"

    return {
        "company":data["company"],
        "cash_flow":cash_flow,
        "status":status,
        "risk":risk
    }

if __name__=="__main__":
    sample={
        "company":"ABC Store",
        "income":120000,
        "expenses":85000,
        "receivables":18000,
        "payables":12000
    }
    print(predict(sample))
