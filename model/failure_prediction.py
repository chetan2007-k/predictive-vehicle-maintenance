import os
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# Get project root directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Build correct path to CSV
DATA_PATH = os.path.join(BASE_DIR, "data", "sample_vehicle_data.csv")

print("Loading data from:", DATA_PATH)

# Load dataset
data = pd.read_csv(DATA_PATH)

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
new_vehicle = pd.DataFrame(
    [[96, 58, 68000, 0.70]],
    columns=["engine_temp", "battery_health", "mileage", "vibration"]
)

risk = model.predict(new_vehicle)

if risk[0] == 1:
    print("⚠️ High Failure Risk Detected")
else:
    print("✅ Vehicle Condition Normal")
