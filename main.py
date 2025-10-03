from src.data_prep import load_and_preprocess
from src.split_data import split_data
from src.feature_selection import select_features
from src.model_selection import get_model
from src.train_model import train_model
from src.evaluate_model import evaluate

def main():
    # Step 1: Load and preprocess
    df = load_and_preprocess("data/Customer_Churn.csv")

    # Step 2: Split
    X_train, X_test, y_train, y_test = split_data(df)

    # Step 3: Feature selection
    selected_features = select_features(X_train, y_train, k=10)
    X_train, X_test = X_train[selected_features], X_test[selected_features]

    # Step 4: Choose model
    model = get_model("random_forest")

    # Step 5: Train model
    model = train_model(model, X_train, y_train)

    # Step 6: Evaluate
    results = evaluate(model, X_test, y_test)
    print("Evaluation Results:", results)

if __name__ == "__main__":
    main()
