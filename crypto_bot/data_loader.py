# data_loader.py
import ccxt
import pandas as pd
import json

with open("config.json", encoding="utf-8") as f:
    CFG = json.load(f)

def build_exchange():
    ex = ccxt.okx({
        "apiKey": CFG.get("apiKey"),
        "secret": CFG.get("secret"),
        "password": CFG.get("password"),
        "enableRateLimit": True,
        "options": {"defaultType": "swap"},  # 永续
        "urls": {"api": {"rest": CFG.get("api_base", "https://okx.com")}}
    })
    # 代理
    proxy = CFG.get("proxy")
    if proxy:
        ex.proxies = {"http": proxy, "https": proxy}
    # 沙盒
    if CFG.get("sandbox"):
        # ccxt 的 okx 支持沙盒切换；注意沙盒资产与行情有限
        ex.set_sandbox_mode(True)
    ex.load_markets()
    return ex

def _tf_ms(tf: str) -> int:
    table = {"1m":60000, "5m":300000, "15m":900000, "30m":1800000,
             "1h":3600000, "4h":14400000, "1d":86400000}
    return table[tf]

def fetch_data(symbol=None, timeframe=None, limit=None):
    ex = build_exchange()
    symbol    = symbol    or CFG.get("symbol", "ETH/USDT:USDT")
    timeframe = timeframe or CFG.get("timeframe", "15m")
    limit     = int(limit or CFG.get("train_limit", 500))

    # ① 自己算 since，多抓一点（多 20 根缓冲），避免尾部缺口
    buf = 20
    since = ex.milliseconds() - (limit + buf) * _tf_ms(timeframe)

    rows = ex.fetch_ohlcv(symbol, timeframe=timeframe, since=since, limit=limit+buf)
    df = pd.DataFrame(rows, columns=["ts","open","high","low","close","volume"])
    df["ts"] = pd.to_datetime(df["ts"], unit="ms")

    # ② 去重+排序，只保留最后 limit 根
    df = df.drop_duplicates(subset=["ts"]).sort_values("ts").tail(limit).reset_index(drop=True)

    # ③ 连续性校验：若有缺口，给出警告（不强行填充，训练前你就能发现）
    gap = df["ts"].diff().iloc[1:]
    exp = pd.Timedelta(minutes=15)
    if (gap != exp).any():
        miss_idx = (gap != exp).to_numpy().nonzero()[0]
        print(f"[WARN] 发现 {len(miss_idx)} 处 15m 缺口，比如在：{df.loc[miss_idx,'ts'].dt.strftime('%H:%M:%S').tolist()}")
        # 也可以选择：return fetch_data(symbol, timeframe, limit) 递归再抓一次
    
    return df

if __name__ == "__main__":
    df = fetch_data()
    print(df.tail(5))