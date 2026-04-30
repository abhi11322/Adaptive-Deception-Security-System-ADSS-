import psycopg2
import pandas as pd
from config import DB_CONFIG

from sklearn.ensemble import RandomForestClassifier

def load_data():
    conn = psycopg2.connect(**DB_CONFIG)
    query = "SELECT username, password, attack_type FROM logs;"
    df = pd.read_sql(query, conn)

    conn.close()
    return df

def extract_features(df):
    df['has_sql_keywords'] = df['password'].apply(
    lambda x: int(any(word in x.lower() for word in ['or', 'and', 'select', 'drop']))
    )

    df['has_special'] = df['password'].apply(
    lambda x: int(any(c in x for c in ["'", ";", "--"]))
    )

    df['length'] = df['password'].apply(len)
    return df[['length', 'has_special', 'has_sql_keywords']], df['attack_type']

def train_model():
    df = load_data()
    X, y = extract_features(df)
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X, y)
    return model

def predict_attack(model, username, password):
    features = [
    len(password),
    int(any(c in password for c in ["'", ";", "--"])),
    int(any(word in password.lower() for word in ['or', 'and', 'select', 'drop']))
    ]

    return model.predict([features])[0]