import pandas as pd

print("="*50)
print("AI Cash Flow & Business Risk Predictor")
print("="*50)

income=float(input("Monthly Income: "))
expenses=float(input("Monthly Expenses: "))
receivables=float(input("Pending Receivables: "))
payables=float(input("Pending Payables: "))

cash_flow=income+receivables-expenses-payables

if cash_flow>=50000:
    status="Excellent"
    risk="Very Low"
    rec="Business is financially strong."
elif cash_flow>=20000:
    status="Healthy"
    risk="Low"
    rec="Maintain current financial strategy."
elif cash_flow>=0:
    status="Average"
    risk="Medium"
    rec="Reduce unnecessary expenses."
else:
    status="Negative"
    risk="High"
    rec="Immediate financial action is required."

print("\n----- Prediction -----")
print("Net Cash Flow:",cash_flow)
print("Financial Status:",status)
print("Business Risk:",risk)
print("Recommendation:",rec)
