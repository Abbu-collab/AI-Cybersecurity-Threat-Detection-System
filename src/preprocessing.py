from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder

def preprocess_data(data):
    print("\n🔹 Preprocessing Data...")

    # ✅ Fix column name issue
    if 'class' in data.columns:
        data.rename(columns={'class': 'label'}, inplace=True)
    elif 'attack' in data.columns:
        data.rename(columns={'attack': 'label'}, inplace=True)

    # Handle missing values
    data = data.dropna()

    # Encode categorical columns
    le = LabelEncoder()
    for col in data.select_dtypes(include=['object']).columns:
        data[col] = le.fit_transform(data[col])

    # Check label column
    if "label" not in data.columns:
        raise Exception(f"Columns found: {list(data.columns)}")

    X = data.drop("label", axis=1)
    y = data["label"]

    return train_test_split(X, y, test_size=0.2, random_state=42)