# HisabDo Capstone - Day 9

## AI Cash Flow & Business Risk Predictor

This Day 9 POC:
- loads synthetic financial data,
- checks missing values,
- creates Net Cash Flow,
- splits training/testing data,
- scales features,
- trains Logistic Regression,
- evaluates the model,
- predicts Low/Medium/High risk,
- shows prediction probabilities.

## Structure
```text
day9/
├── feature_specification.md
├── architecture.md
├── README.md
└── poc/
    ├── main.py
    ├── sample_data.csv
    └── requirements.txt
```

## Run
Open the `poc` folder in the terminal:

```bash
cd poc
python -m pip install -r requirements.txt
python main.py
```

The dataset is synthetic and contains no real HisabDo customer data.
