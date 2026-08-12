# Day 8 - AI Use Case Document

## 1. AI Cash Flow & Business Risk Predictor Top Feature

### Problem Statement
Small-business users can record income, expenses, receivables, payables, and transactions, but raw records do not automatically tell them whether their future cash position may become risky.

### Proposed AI Solution
Build an AI/ML service that analyzes historical financial transactions and predicts future cash-flow conditions. It can classify the expected risk as Low, Medium, or High and provide the main factors contributing to the prediction.

### Input Data Required
- Transaction date
- Transaction type
- Amount
- Customer/supplier information where appropriate
- Current balance
- Outstanding receivables
- Outstanding payables
- Historical monthly totals

### Expected Output
```json
{
  "risk_level": "Medium",
  "expected_cash_flow": 72000,
  "main_factors": [
    "Outstanding receivables are increasing",
    "Monthly expenses increased compared with the previous period"
  ]
}
```

### AI/ML Technology
- Python
- Pandas
- Scikit-learn
- Feature engineering
- Classification and/or regression
- Time-series analysis as the project grows

### Possible Model/API
- Logistic Regression for an initial risk classifier
- Random Forest / Gradient Boosting for comparison
- Regression model for future cash-flow amount
- Later: time-series models if enough historical data becomes available

### Integration
- Website: Dashboard risk card and financial insights
- Web Application: Analytics/risk section
- Mobile Application: Home-screen alert and detailed insight page

---

## 2. AI Financial Business Assistant ⭐ Top Feature

### Problem Statement
Users may have financial information in HisabDo but still need to manually search reports and calculate answers to common questions.

### Proposed AI Solution
Create an assistant that converts a user's natural-language financial question into an answer based on the user's authorized HisabDo data.

### Input Data Required
- User question
- Relevant transaction records
- Income and expense summaries
- Customer balances
- Receivables/payables
- Date range
- Categories

### Expected Output
Example question:
> How much did I spend this month?

Example response:
> You spent PKR 180,000 this month. Transportation was the largest expense category.

### AI/ML Technology
- NLP
- LLM
- Prompt engineering
- Retrieval/structured-data querying
- Python backend

### Possible Model/API
- OpenAI-compatible LLM API
- Other approved LLM provider
- A rule/query layer should validate financial calculations before the final response

### Integration
- Website: Chat/assistant panel
- Web Application: Financial assistant page
- Mobile Application: Chat interface and optional voice input

---

## 3. Receipt OCR & Transaction Extraction

### Problem Statement
Manually entering receipt information is time-consuming and can cause typing errors.

### Proposed AI Solution
Allow the user to upload or capture a receipt image. OCR extracts merchant, date, total, and available item information, then prepares a draft transaction for user confirmation.

### Input Data Required
- Receipt image
- Optional currency
- Optional transaction type

### Expected Output
```json
{
  "merchant": "Example Store",
  "date": "2026-08-12",
  "total": 4500,
  "currency": "PKR"
}
```

### AI/ML Technology
- OCR
- Computer Vision
- Document understanding

### Possible Model/API
- Google Cloud Vision / Document AI
- Azure Document Intelligence
- Tesseract for a local/open-source POC

### Integration
- Website: Upload receipt
- Web Application: Expense entry
- Mobile Application: Camera-based receipt capture

---

## 4. Intelligent Financial Insights

### Problem Statement
Users can see analytics, but they may not immediately understand the most important changes in their financial activity.

### Proposed AI Solution
Automatically identify meaningful trends and generate short explanations.

### Input Data Required
- Historical transactions
- Income
- Expenses
- Categories
- Customer balances
- Previous-period comparisons

### Expected Output
> Your transportation expenses increased by 18% compared with last month.

### AI/ML Technology
- Statistical analysis
- Anomaly detection
- Trend analysis
- Natural-language generation

### Possible Model/API
- Isolation Forest for anomaly detection
- Statistical rules for trend detection
- LLM for converting validated findings into readable explanations

### Integration
- Website: Analytics dashboard
- Web Application: Reports/Insights
- Mobile Application: Insight cards and notifications

---

## 5. Customer Payment Risk Prediction

### Problem Statement
Businesses may have customers with different payment behaviors, and it can be difficult to identify which outstanding balances need attention first.

### Proposed AI Solution
Estimate the likelihood that an outstanding customer balance will remain unpaid or become overdue, using historical payment behavior.

### Input Data Required
- Customer transaction history
- Amount due
- Payment dates
- Average payment delay
- Number of previous late payments
- Outstanding balance

### Expected Output
```json
{
  "customer": "Customer A",
  "risk_level": "High",
  "reason": "Average payment delay increased during the last 3 periods"
}
```

### AI/ML Technology
- Classification
- Feature engineering
- Behavioral analytics

### Possible Model/API
- Logistic Regression
- Decision Tree
- Random Forest

### Integration
- Website: Customer dashboard
- Web Application: Customer details
- Mobile Application: Customer risk indicator

# Top 2 Selection

## 1. AI Cash Flow & Business Risk Predictor
Selected as the primary feature because it directly supports business decision-making and can grow into a substantial ML project.

## 2. AI Financial Business Assistant
Selected as the secondary feature because it makes financial data easier to access through natural language and can later use the outputs of the prediction/analytics services.

# Why These Two?
Together they create a useful flow:

**Financial Data → ML Analysis → Risk/Insights → AI Assistant → User Action**
