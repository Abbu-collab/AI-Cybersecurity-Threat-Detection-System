import matplotlib.pyplot as plt
from sklearn.metrics import ConfusionMatrixDisplay

def plot_results(y_test, y_pred):
    print("\n🔹 Generating Visualization...")

    ConfusionMatrixDisplay.from_predictions(y_test, y_pred)
    plt.title("Confusion Matrix")
    plt.show()