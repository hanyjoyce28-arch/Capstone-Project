# Day 9 - Architecture

## Complete Workflow
```text
User
  ↓
HisabDo Website / Web App / Mobile App
  ↓
Backend / API
  ↓
Financial Data
  ↓
Data Cleaning
  ↓
Feature Engineering
  ↓
Feature Scaling
  ↓
ML Model
  ↓
Risk Prediction + Probability
  ↓
Backend / API
  ↓
Application
  ↓
User
```

## POC Workflow
```text
sample_data.csv
      ↓
Pandas
      ↓
Missing-value check
      ↓
Net Cash Flow feature
      ↓
Train/Test Split
      ↓
StandardScaler
      ↓
Logistic Regression
      ↓
Prediction
      ↓
Low / Medium / High
```

## Model/API Research
- Logistic Regression: baseline classification model.
- Scikit-learn: preprocessing, splitting, training and evaluation.
- Future API: expose the trained model through FastAPI.
- Future LLM: explain validated ML results; it should not calculate financial numbers.

## Integration
- Website: dashboard risk card.
- Web Application: Analytics and Reports.
- Mobile Application: risk notification and detailed insight.

## Security
Use authorized data only, isolate users' financial data, minimize sensitive data sent to external AI services, and validate calculations in the backend.
