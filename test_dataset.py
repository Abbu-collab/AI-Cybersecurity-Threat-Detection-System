import pandas as pd

# Load dataset
data = pd.read_csv("data/kdd.csv")

# Show basic info
print("✅ Dataset Loaded Successfully\n")

print("🔹 First 5 Rows:")
print(data.head())

print("\n🔹 Columns:")
print(data.columns)

print("\n🔹 Info:")
print(data.info())