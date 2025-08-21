# trader.py
import ccxt, json

with open("config.json", encoding="utf-8") as f:
    CFG = json.load(f)

def build_exchange_for_trade():
    ex = ccxt.okx({
        "apiKey": CFG.get("apiKey"),
        "secret": CFG.get("secret"),
        "password": CFG.get("password"),
        "enableRateLimit": True,
        "options": {"defaultType": "swap"},
        "urls": {"api": CFG.get("api_base", "https://okx.com")}
    })
    proxy = CFG.get("proxy")
    if proxy:
        ex.proxies = {"http": proxy, "https": proxy}
    if CFG.get("sandbox"):
        ex.set_sandbox_mode(True)
    ex.load_markets()
    return ex

def place_order(side: str, amount: float, posSide: str):
    """
    side: "buy" 开多, "sell" 开空
    posSide: "long" 或 "short"
    amount: 下单数量（以币为单位，先用很小的数）
    """
    ex = build_exchange_for_trade()
    params = {
        "tdMode": CFG.get("tdMode", "isolated"),
        "posSide": posSide,
        "lever":  CFG.get("leverage", "5"),
    }
    symbol = CFG.get("symbol", "ETH/USDT:USDT")
    # ⚠️ 实盘前请确认 amount 语义（OKX 合约数量与合约面值有关）
    order = ex.create_order(symbol, "market", side, amount, params=params)
    return order
