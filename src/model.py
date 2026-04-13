from sklearn.linear_model import LogisticRegression

def train_model(X_train, y_train):
    print("\n🔹 Training Model...")
    
    model = LogisticRegression(max_iter=1000)
    model.fit(X_train, y_train)

    print("✅ Model Training Completed")
    return model

def predict(model, X_test):
    print("\n🔹 Making Predictions...")
    return model.predict(X_test)