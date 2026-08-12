print("="*50)
print("AI Cash Flow & Business Risk Predictor")
print("="*50)

def get_number(message):
    while True:
        value=input(message).strip()
        if value=="":
            print("Value cannot be empty.")
            continue
        try:
            number=float(value)
            if number<0:
                print("Value cannot be negative.")
                continue
            return number
        except:
            print("Please enter a valid number.")

company=input("Company Name: ").strip()
if company=="":
    company="Unknown Company"

income=get_number("Monthly Income: ")
expenses=get_number("Monthly Expenses: ")
receivables=get_number("Pending Receivables: ")
payables=get_number("Pending Payables: ")

cash_flow=income+receivables-expenses-payables

if cash_flow>=50000:
    status="Excellent"
    risk="Very Low"
    recommendation="Business is financially strong."
elif cash_flow>=20000:
    status="Healthy"
    risk="Low"
    recommendation="Maintain current strategy."
elif cash_flow>=0:
    status="Average"
    risk="Medium"
    recommendation="Reduce unnecessary expenses."
else:
    status="Negative"
    risk="High"
    recommendation="Immediate financial action required."

print("\n===== RESULT =====")
print("Company:",company)
print("Cash Flow:",cash_flow)
print("Status:",status)
print("Risk:",risk)
print("Recommendation:",recommendation)
