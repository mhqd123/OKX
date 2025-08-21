import ccxt
import json

print("=== CCXT 调试测试 ===")

# 读取配置
with open("config.json", encoding="utf-8") as f:
    cfg = json.load(f)

print("1. 创建交易所对象...")
exchange = ccxt.okx({
    "apiKey": cfg.get("apiKey"),
    "secret": cfg.get("secret"),
    "password": cfg.get("password"),
    "enableRateLimit": True,
    "options": {"defaultType": "swap"}
})

print("2. 测试基本连接...")
try:
    time_response = exchange.fetch_time()
    print(f"✅ 时间API成功: {time_response}")
except Exception as e:
    print(f"❌ 时间API失败: {e}")

print("3. 测试市场加载...")
try:
    exchange.load_markets()
    print(f"✅ 市场加载成功，共 {len(exchange.markets)} 个市场")
    
    # 检查ETH相关市场
    eth_markets = [s for s in exchange.symbols if 'ETH' in s][:5]
    print(f"ETH相关市场: {eth_markets}")
    
except Exception as e:
    print(f"❌ 市场加载失败: {e}")

print("4. 测试OHLCV数据获取...")
try:
    ohlcv = exchange.fetch_ohlcv("ETH/USDT", "15m", limit=5)
    print(f"✅ OHLCV获取成功，数据条数: {len(ohlcv)}")
    if ohlcv:
        print(f"最新数据: {ohlcv[-1]}")
except Exception as e:
    print(f"❌ OHLCV获取失败: {e}")

print("=== 调试完成 ===")

