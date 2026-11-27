import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv("dataset/weather.csv")

# Remove unwanted index column
df = df.loc[:, ~df.columns.str.contains("^Unnamed")]

# Display dataset
print(df.head())

# Check missing values
print(df.isnull().sum())

# Dataset information
print(df.info())

# Statistical analysis
print(df.describe())