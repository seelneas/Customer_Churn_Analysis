import joblib

def train_model(model, X_train, y_train, save_path="models/churn_model.pkl"):
    model.fit(X_train, y_train)
    joblib.dump(model, save_path)
    return model
