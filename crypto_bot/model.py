# model.py
from sklearn.linear_model import LogisticRegression
import pickle

FEATURES = ["returns", "rsi14", "ema20"]

def train_model(df, path="model.pkl"):
    X = df[FEATURES].iloc[:-1]
    y = df["target"].iloc[:-1]
    model = LogisticRegression()
    model.fit(X, y)
    with open(path, "wb") as f:
        pickle.dump(model, f)
    return model

def load_model(path="model.pkl"):
    with open(path, "rb") as f:
        return pickle.load(f)

def predict_prob_up(model, df):
    latest = df[FEATURES].iloc[-1].values.reshape(1, -1)
    return float(model.predict_proba(latest)[0][1])
