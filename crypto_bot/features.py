# features.py
import pandas as pd

def ema(series: pd.Series, span=20) -> pd.Series:
    return series.ewm(span=span, adjust=False).mean()

def rsi(series: pd.Series, period=14) -> pd.Series:
    delta = series.diff()
    gain  = delta.clip(lower=0)
    loss  = -delta.clip(upper=0)
    avg_gain = gain.rolling(period).mean()
    avg_loss = loss.rolling(period).mean()
    rs = avg_gain / avg_loss
    return 100 - (100 / (1 + rs))

def add_features(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["returns"] = df["close"].pct_change()
    df["ema20"]   = ema(df["close"], 20)
    df["rsi14"]   = rsi(df["close"], 14)
    df["target"]  = (df["close"].shift(-1) > df["close"]).astype(int)
    df = df.dropna()
    return df
