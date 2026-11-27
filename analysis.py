import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Create output folder if it doesn't exist
os.makedirs("output", exist_ok=True)

df = pd.read_csv("dataset/weather.csv")

df = df.loc[:, ~df.columns.str.contains("^Unnamed")]

months = [
    "JAN", "FEB", "MAR", "APR",
    "MAY", "JUN", "JUL", "AUG",
    "SEP", "OCT", "NOV", "DEC"
]

plt.figure(figsize=(15, 12))

sns.heatmap(
    df.set_index("YEAR")[months],
    cmap="coolwarm",
    annot=False
)

plt.title("India Historical Monthly Temperature (1901-2017)")
plt.xlabel("Month")
plt.ylabel("Year")

# Save image
plt.savefig("output/temperature_heatmap.png", dpi=300, bbox_inches="tight")

plt.show()

print("Heatmap successfully generated!")