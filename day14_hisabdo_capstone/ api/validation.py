def validate_input(data):

    required = [
        "company",
        "income",
        "expenses",
        "receivables",
        "payables"
    ]

    for field in required:

        if field not in data:
            return False, f"Missing field: {field}"

    try:

        income = float(data["income"])
        expenses = float(data["expenses"])
        receivables = float(data["receivables"])
        payables = float(data["payables"])

    except:

        return False, "Numeric values are required."

    if income < 0 or expenses < 0 or receivables < 0 or payables < 0:

        return False, "Negative values are not allowed."

    return True, "Valid"