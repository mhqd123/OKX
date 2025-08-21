# main.py
from data_loader import fetch_data
from features import add_features
from model import train_model, load_model, predict_prob_up
import os
import pandas as pd

MODEL_PATH = "model.pkl"

def run_once():
    # 只在新K线时才跑（避免 15m 内重复交易）
    df = fetch_data()
    last_ts = df["ts"].iloc[-1]
    import datetime as dt, time
    while True:
        df = fetch_data()
        if df["ts"].iloc[-1] > last_ts:
            break
        time.sleep(3)  # 等待新K线生成
    
    # 严格断言无缺口（生产环境建议）
    assert (df["ts"].diff().iloc[1:] == pd.Timedelta(minutes=15)).all(), "K线有缺口，停止交易！"
    
    df = add_features(df)

    if not os.path.exists(MODEL_PATH):
        print("[INFO] 训练模型...")
        model = train_model(df, MODEL_PATH)
    else:
        model = load_model(MODEL_PATH)

    prob_up = predict_prob_up(model, df)
    price = float(df["close"].iloc[-1])
    print(f"[PRED] 现价={price:.2f} 上涨概率={prob_up:.3f}")

    if prob_up > 0.6:
        print("→ 建议：开多 (long)")
        # from trader import place_order
        # place_order("buy", amount=0.01, posSide="long")
    elif prob_up < 0.4:
        print("→ 建议：开空 (short)")
        # from trader import place_order
        # place_order("sell", amount=0.01, posSide="short")
    else:
        print("→ 建议：观望")

if __name__ == "__main__":
    run_once()
