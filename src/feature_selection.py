import pandas as pd
from sklearn.feature_selection import SelectKBest, chi2

def select_features(X_train, y_train, k=10):
    selector = SelectKBest(score_func=chi2, k=k)
    selector.fit(X_train, y_train)
    selected_features = X_train.columns[selector.get_support()]
    return selected_features
