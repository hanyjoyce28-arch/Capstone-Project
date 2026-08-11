# Day 8 - Top 2 Feature Architecture

## Feature 1: AI Cash Flow & Business Risk Predictor

```text
User
  ↓
HisabDo Website / Web App / Mobile App
  ↓
Backend / API
  ↓
Financial Data
  ↓
Data Cleaning & Feature Engineering
  ↓
ML Model
  ↓
Risk Level + Forecast
  ↓
Backend / API
  ↓
Application
  ↓
User
```

### Example
```text
Historical transactions
        ↓
Income / Expenses / Receivables / Payables
        ↓
Feature Engineering
        ↓
ML Model
        ↓
Medium Risk
        ↓
"Receivables are increasing while expenses are rising."
```

---

## Feature 2: AI Financial Business Assistant

```text
User Question
  ↓
HisabDo Website / Web App / Mobile App
  ↓
Backend / API
  ↓
Data Query / Retrieval Layer
  ↓
Authorized Financial Data
  ↓
LLM / AI Service
  ↓
Response Validation
  ↓
Backend / API
  ↓
Application
  ↓
User
```

### Example
```text
User:
"How much did I spend this month?"
        ↓
Backend retrieves monthly expense totals
        ↓
AI Assistant
        ↓
"You spent PKR 180,000 this month.
Transportation was your largest expense."
```

---

# Combined Architecture

```text
                         USER
                           ↓
                 HISABDO APPLICATIONS
                           ↓
                    BACKEND / API
                           ↓
                   FINANCIAL DATA
                    ↙           ↘
                   ↓             ↓
          CASH FLOW ML      QUERY LAYER
              SERVICE             ↓
                   ↓             LLM
                   ↓              ↓
            RISK / FORECAST   AI ANSWER
                   ↘             ↙
                     BACKEND
                        ↓
                   APPLICATION
                        ↓
                       USER
```

## Important Design Considerations
- Financial data should be accessed only with proper authorization.
- The LLM should not be trusted to invent numerical results.
- Calculations should be performed by backend code or verified data services.
- Sensitive financial data should be minimized before being sent to an external AI API.
- Because HisabDo is offline-first, future architecture should consider an optional local/on-device mode or a clearly defined sync/AI-online workflow.
