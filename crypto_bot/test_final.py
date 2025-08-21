try:
    from data_loader import fetch_data
    
    print("开始测试数据加载...")
    df = fetch_data(symbol="ETH/USDT", timeframe="15m", limit=200)
    print(f"数据获取完成，形状: {df.shape}")
    print("最后5行数据:")
    print(df.tail(5))
except Exception as e:
    print(f"错误: {e}")
    import traceback
    traceback.print_exc()
