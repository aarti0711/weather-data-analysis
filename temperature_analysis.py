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

# Calculate yearly average temperature
df["ANNUAL_AVG"] = df[months].mean(axis=1)

print(df[["YEAR", "ANNUAL_AVG"]])

# Hottest year
hottest = df.loc[df["ANNUAL_AVG"].idxmax()]

print("\nHottest Year:")
print(hottest["YEAR"])
print(hottest["ANNUAL_AVG"])

# Coldest year
coldest = df.loc[df["ANNUAL_AVG"].idxmin()]

print("\nColdest Year:")
print(coldest["YEAR"])
print(coldest["ANNUAL_AVG"])

df[months].mean(axis=1)
period1 = df[
    (df["YEAR"] >= 1901) &
    (df["YEAR"] <= 1950)
]

period2 = df[
    (df["YEAR"] >= 1951) &
    (df["YEAR"] <= 2000)
]

period3 = df[
    (df["YEAR"] >= 2001) &
    (df["YEAR"] <= 2017)
]

print("1901-1950 Average:",
      period1["ANNUAL_AVG"].mean())

print("1951-2000 Average:",
      period2["ANNUAL_AVG"].mean())

print("2001-2017 Average:",
      period3["ANNUAL_AVG"].mean())

os.makedirs("output", exist_ok=True)

plt.figure(figsize=(14, 6))
plt.plot(
    df["YEAR"],
    df["ANNUAL_AVG"],
    label="Annual Average Temperature"
)

plt.xlabel("Year")
plt.ylabel("Temperature (°C)")

plt.title("India Historical Temperature Trend (1901-2017)")

plt.legend()

plt.grid(True)

plt.savefig(
    "output/temperature_trend.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
monthly_avg = df[months].mean()

plt.figure(figsize=(12, 6))

plt.bar(
    months,
    monthly_avg
)

plt.xlabel("Months")
plt.ylabel("Average Temperature (°C)")

plt.title("Average Monthly Temperature in India")

plt.savefig("output/monthly_comparison.png")

plt.show()