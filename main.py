import pandas as pd

# Load dataset
data = pd.read_csv("diabetes.csv")

# Replace 0 values with mean (important columns)
cols = ['Glucose', 'BloodPressure', 'BMI']

for col in cols:
    data[col] = data[col].replace(0, data[col].mean())

print("Data cleaned successfully!")
print(data.head())

from sklearn.model_selection import train_test_split

# Split into input (X) and output (y)
X = data.drop("Outcome", axis=1)
y = data["Outcome"]

# Split into training and testing data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("Data split done!")

from sklearn.ensemble import RandomForestClassifier

# Create model
model = RandomForestClassifier()

# Train model
model.fit(X_train, y_train)

print("Model trained!")

from sklearn.metrics import accuracy_score

# Make predictions
y_pred = model.predict(X_test)

# Calculate accuracy
accuracy = accuracy_score(y_test, y_pred)

print("Accuracy:", accuracy)

import pickle

# Save model
pickle.dump(model, open("model.pkl", "wb"))

print("Model saved!")