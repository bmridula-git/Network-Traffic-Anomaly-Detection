import pandas as pd
from sklearn.tree import DecisionTreeClassifier

print("=" * 55)
print("      Network Traffic Anomaly Detection Demo")
print("=" * 55)

# Sample Network Traffic Dataset
# 0 = Normal Traffic
# 1 = Anomalous / Attack Traffic

data = {
    "duration": [10, 20, 15, 100, 120],
    "src_bytes": [500, 600, 450, 5000, 7000],
    "dst_bytes": [300, 250, 280, 100, 80],
    "label": [0, 0, 0, 1, 1]
}

df = pd.DataFrame(data)

print("\nSample Dataset:")
print(df)

# Feature Selection

X = df.drop("label", axis=1)
y = df["label"]

# Train Decision Tree Model

model = DecisionTreeClassifier(random_state=42)
model.fit(X, y)

print("\nModel Training Completed Successfully.")

# Test Samples

normal_sample = [[15, 500, 300]]
attack_sample = [[90, 5500, 150]]

normal_prediction = model.predict(normal_sample)
attack_prediction = model.predict(attack_sample)

# Display Results

print("\nPrediction Results")
print("-" * 30)

print("\nSample 1")

if normal_prediction[0] == 0:
    print("Status : Normal Network Activity")
else:
    print("Status : Potential Attack Detected")

print("\nSample 2")

if attack_prediction[0] == 1:
    print("Status : Potential Attack Detected")
else:
    print("Status : Normal Network Activity")