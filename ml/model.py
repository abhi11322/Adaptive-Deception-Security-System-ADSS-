import psycopg2
import pandas as pd
from config import DB_CONFIG
import re

from sklearn.ensemble import RandomForestClassifier



def extract_features(df):
    df['length'] = df['password'].apply(len)

    df['has_quote'] = df['password'].apply(
        lambda x: int("'" in x)
    )

    df['has_semicolon'] = df['password'].apply(
        lambda x: int(";" in x)
    )

    df['has_comment'] = df['password'].apply(
        lambda x: int("--" in x)
    )

    df['has_sql_keywords'] = df['password'].apply(
        lambda x: int(bool(re.search(
            r"\b(or|and|select|drop|union|delete|update)\b",
            x.lower()
        )))
    )

    return df[
        [
            'length',
            'has_quote',
            'has_semicolon',
            'has_comment',
            'has_sql_keywords'
        ]
    ], df['attack_type']

def train_model():
    df = pd.read_csv(r"D:\new proj\adss\ml\training_data.csv")

    if df.empty:
        return None

    X, y = extract_features(df)

    model = RandomForestClassifier(
        n_estimators=100,
        random_state=42
    )

    model.fit(X, y)

    return model

def predict_attack(model, username, password):
    if model is None:
        return "Normal"

    features = [[
        len(password),
        int("'" in password),
        int(";" in password),
        int("--" in password),
        int(bool(re.search(
            r"\b(or|and|select|drop|union|delete|update)\b",
            password.lower()
        )))
    ]]

    return model.predict(features)[0]

def get_risk_score(attack_type):
    if attack_type == "SQL Injection":
        return 90

    elif attack_type == "Suspicious Input":
        return 60

    elif attack_type == "Weak Attempt":
        return 40

    elif attack_type == "Normal":
        return 10

    return 20