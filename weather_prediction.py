import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os


# Load dataset
df = pd.read_csv("dataset/weather.csv")

# Remove unwanted index column
df = df.loc[:, ~df.columns.str.contains("^Unnamed")]




months = [
    "JAN", "FEB", "MAR", "APR",
    "MAY", "JUN", "JUL", "AUG",
    "SEP", "OCT", "NOV", "DEC"
]

# Calculate annual average temperature
df["ANNUAL_AVG"] = df[months].mean(axis=1)

# Select input and output
X = df[["YEAR"]]
y = df["ANNUAL_AVG"]

print(df[["YEAR", "ANNUAL_AVG"]].head())

print("Dataset prepared successfully!")

from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("Training records:", len(X_train))
print("Testing records:", len(X_test))

from sklearn.linear_model import LinearRegression

# Create model
model = LinearRegression()

# Train model
model.fit(X_train, y_train)

print("Model training completed!")

# Predict test data
predictions = model.predict(X_test)

print("Actual Temperature:")
print(y_test.values)

print("Predicted Temperature:")
print(predictions)

from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error, r2_score

mae = mean_absolute_error(y_test, predictions)

rmse = np.sqrt(mean_squared_error(y_test, predictions))

r2 = r2_score(y_test, predictions)

print("MAE:", mae)
print("RMSE:", rmse)
print("R2 Score:", r2)

future_years = pd.DataFrame({
    "YEAR": range(2018, 2031)
})

future_predictions = model.predict(future_years)

result = pd.DataFrame({
    "YEAR": future_years["YEAR"],
    "PREDICTED_TEMP": future_predictions
})

print(result)


os.makedirs("output", exist_ok=True)

plt.figure(figsize=(12, 6))

plt.scatter(
    X_test["YEAR"],
    y_test,
    label="Actual Temperature"
)

plt.scatter(
    X_test["YEAR"],
    predictions,
    label="Predicted Temperature"
)

plt.xlabel("Year")
plt.ylabel("Temperature (Celsius)")

plt.title("Actual vs Predicted Temperature")

plt.legend()
plt.grid()

plt.savefig("output/prediction.png", dpi=300)

plt.show()