import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

# Load data
data = pd.read_csv("sample_data.csv")

print("========== Dataset ==========")
print(data.head())
print("\nDataset Shape:")
print(data.shape)

print("\n========== Missing Values ==========")
print(data.isnull().sum())

# Feature engineering
data["Net Cash Flow"] = data["Income"] - data["Expenses"]

features = [
    "Income", "Expenses", "Receivables", "Payables",
    "Current Balance", "Transaction Count",
    "Previous Balance", "Net Cash Flow"
]

X = data[features]
y = data["Risk Level"]

# Train/test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42, stratify=y
)

print("\n========== Data Split ==========")
print("Training samples:", len(X_train))
print("Testing samples:", len(X_test))

# Scaling
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Model
model = LogisticRegression(max_iter=1000)
model.fit(X_train_scaled, y_train)

# Evaluation
predictions = model.predict(X_test_scaled)
accuracy = accuracy_score(y_test, predictions)

print("\n========== Model Evaluation ==========")
print("Accuracy:", round(accuracy, 2))
print("\nClassification Report:")
print(classification_report(y_test, predictions, zero_division=0))

# New example
new_data = pd.DataFrame([{
    "Income": 120000,
    "Expenses": 145000,
    "Receivables": 90000,
    "Payables": 100000,
    "Current Balance": 35000,
    "Transaction Count": 80,
    "Previous Balance": 60000,
    "Net Cash Flow": -25000
}])

new_scaled = scaler.transform(new_data[features])
prediction = model.predict(new_scaled)[0]

print("\n========== New Financial Case ==========")
print("Predicted Cash Flow Risk:", prediction)

probabilities = model.predict_proba(new_scaled)[0]
classes = model.classes_

print("\nRisk Probabilities:")
for i in range(len(classes)):
    print(classes[i], ":", round(probabilities[i] * 100, 2), "%")

print("\n========== POC Completed ==========")
