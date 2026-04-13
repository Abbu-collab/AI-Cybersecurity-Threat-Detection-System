from src.data_loader import load_data
from src.preprocessing import preprocess_data
from src.model import train_model, predict
from src.evaluate import evaluate_model
from src.visualize import plot_results
from src.alert import generate_alerts

def main():
    # Step 1: Load Data
    data = load_data("data/kdd.csv")

    # Step 2: Preprocess Data
    X_train, X_test, y_train, y_test = preprocess_data(data)

    # Step 3: Train Model
    model = train_model(X_train, y_train)

    # Step 4: Predict
    y_pred = predict(model, X_test)

    # Step 5: Evaluate
    evaluate_model(y_test, y_pred)

    # Step 6: Alerts
    generate_alerts(y_pred)

    # Step 7: Visualization
    plot_results(y_test, y_pred)

if __name__ == "__main__":
    main()