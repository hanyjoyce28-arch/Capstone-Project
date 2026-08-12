# Day 9 - AI Feature Specification

## Primary Feature
AI Cash Flow & Business Risk Predictor

## Objective
Analyze financial data and classify expected cash-flow risk as Low, Medium, or High.

## Problem
Business owners can have many financial records but may not immediately know whether their cash position is becoming risky.

## Input
- Income
- Expenses
- Receivables
- Payables
- Current Balance
- Transaction Count
- Previous Balance

## Processing
1. Load data with Pandas.
2. Check missing values.
3. Create Net Cash Flow.
4. Split data into training and testing sets.
5. Standardize numerical features.
6. Train Logistic Regression.
7. Evaluate the model.
8. Predict risk for new financial data.

## Model
Logistic Regression is the first baseline because it is simple, interpretable, and suitable for classification.

Future models: Decision Tree, Random Forest, Gradient Boosting.

## Output
```json
{"risk_level": "Medium"}
```

The POC also returns class probabilities.

## Integration
- Website: dashboard risk card
- Web Application: Analytics/Reports
- Mobile Application: risk alert and detailed insight

## POC
The POC uses synthetic data only. No real HisabDo customer financial data is used.
