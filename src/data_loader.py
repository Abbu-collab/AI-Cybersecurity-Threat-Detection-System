import pandas as pd

def load_data(path):
    try:
        data = pd.read_csv(path)
        print("✅ Dataset Loaded Successfully")
        print("Shape:", data.shape)
        print(data.head())
        return data
    except Exception as e:
        print("❌ Error loading dataset:", e)