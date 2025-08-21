#!/usr/bin/env python3
# 测试ETH永续合约数据获取

print("=== 测试ETH永续合约数据获取 ===")

try:
    from data_loader import fetch_data
    
    # 测试ETH永续合约
    print("\n正在获取 ETH/USDT:USDT 永续合约数据...")
    df = fetch_data(symbol="ETH/USDT:USDT", timeframe="15m", limit=200)
    
    if not df.empty:
        print(f"\n✅ 成功获取 {len(df)} 条数据")
        print("\n最后5条数据:")
        print(df.tail(5).to_string())
        
        print(f"\n数据时间范围:")
        print(f"最早: {df['ts'].min()}")
        print(f"最新: {df['ts'].max()}")
        
        print(f"\n最新价格信息:")
        latest = df.iloc[-1]
        print(f"时间: {latest['ts']}")
        print(f"开盘: {latest['open']}")
        print(f"收盘: {latest['close']}")
        print(f"成交量: {latest['volume']}")
    else:
        print("❌ 未获取到数据")
        
except Exception as e:
    print(f"❌ 错误: {e}")
    import traceback
    traceback.print_exc()

print("\n=== 测试完成 ===")

