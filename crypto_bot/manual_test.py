#!/usr/bin/env python3

# 手动测试脚本
import sys
sys.stdout.flush()

print("=== 手动测试开始 ===", flush=True)

# 测试1: 基本导入
print("测试1: 导入基础库", flush=True)
try:
    import ccxt
    import pandas as pd
    import json
    print("✅ 基础库导入成功", flush=True)
except Exception as e:
    print(f"❌ 基础库导入失败: {e}", flush=True)
    sys.exit(1)

# 测试2: 读取配置
print("测试2: 读取配置文件", flush=True)
try:
    with open("config.json") as f:
        cfg = json.load(f)
    print(f"✅ 配置读取成功，symbol: {cfg['symbol']}", flush=True)
except Exception as e:
    print(f"❌ 配置读取失败: {e}", flush=True)
    sys.exit(1)

# 测试3: 创建交易所对象
print("测试3: 创建OKX交易所对象", flush=True)
try:
    exchange = ccxt.okx({
        "apiKey": cfg["apiKey"],
        "secret": cfg["secret"],
        "password": cfg["password"],
        "sandbox": cfg.get("sandbox", True),
        "enableRateLimit": cfg.get("enableRateLimit", True)
    })
    print("✅ 交易所对象创建成功", flush=True)
except Exception as e:
    print(f"❌ 交易所对象创建失败: {e}", flush=True)
    sys.exit(1)

# 测试4: 获取数据
print("测试4: 获取市场数据", flush=True)
try:
    symbol = cfg["symbol"]
    timeframe = cfg["timeframe"] 
    limit = min(cfg["train_limit"], 10)  # 先获取少量数据测试
    
    print(f"正在获取 {symbol} {timeframe} 数据，限制 {limit} 条...", flush=True)
    bars = exchange.fetch_ohlcv(symbol, timeframe=timeframe, limit=limit)
    print(f"✅ 获取到 {len(bars)} 条原始数据", flush=True)
    
    # 转换为DataFrame
    df = pd.DataFrame(bars, columns=["ts","open","high","low","close","volume"])
    df["ts"] = pd.to_datetime(df["ts"], unit="ms")
    
    print(f"✅ DataFrame创建成功，形状: {df.shape}", flush=True)
    print("最新3条数据:", flush=True)
    print(df.tail(3).to_string(), flush=True)
    
except Exception as e:
    print(f"❌ 数据获取失败: {e}", flush=True)
    import traceback
    traceback.print_exc()

print("=== 手动测试完成 ===", flush=True)

