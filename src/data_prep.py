import pandas as pd
from sklearn.preprocessing import LabelEncoder

def load_and_preprocess(filepath):
    df = pd.read_csv(filepath)

    # Handle missing values
    df = df.ffill()

    # Encode categorical variables
    label_enc = LabelEncoder()
    for col in df.select_dtypes(include=["object"]).columns:
        df[col] = label_enc.fit_transform(df[col])

    return df
