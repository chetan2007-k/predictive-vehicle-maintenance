import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# Load dataset
data = pd.read_csv("../data/sample_vehicle_data.csv")

# Features and target
X = data[["engine_temp", "battery_health", "mileage", "vibration"]]
y = data["failure"]

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)

# Train model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Evaluate
predictions = model.predict(X_test)
accuracy = accuracy_score(y_test, predictions)

print(f"Model Accuracy: {accuracy * 100:.2f}%")

# Predict risk for a new vehicle
new_vehicle = [[96, 58, 68000, 0.70]]
risk = model.predict(new_vehicle)

if risk[0] == 1:
    print("⚠️ High Failure Risk Detected")
else:
    print("✅ Vehicle Condition Normal")
