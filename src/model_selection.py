from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier

def get_model(name="logistic"):
    if name == "logistic":
        return LogisticRegression(max_iter=1000)
    elif name == "random_forest":
        return RandomForestClassifier(n_estimators=100, random_state=42)
    elif name == "gbm":
        return GradientBoostingClassifier()
    else:
        raise ValueError("Model not supported")
