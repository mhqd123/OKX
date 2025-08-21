#!/usr/bin/env python3
# -*- coding: utf-8 -*-

print("=== 测试数据获取 ===")

try:
    print("1. 导入模块...")
    from data_loader import fetch_data
    print("✅ 模块导入成功")
    
    print("\n2. 获取数据...")
    df = fetch_data()
    print("✅ 数据获取成功")
    
    print(f"\n3. 数据基本信息:")
    print(f"   数据行数: {len(df)}")
    print(f"   数据列数: {len(df.columns)}")
    print(f"   列名: {list(df.columns)}")
    
    print(f"\n4. 数据类型:")
    print(df.dtypes)
    
    print(f"\n5. 最后5行数据:")
    print(df.tail())
    
    print(f"\n6. 最新价格信息:")
    latest = df.iloc[-1]
    print(f"   时间: {latest['ts']}")
    print(f"   开盘: {latest['open']}")
    print(f"   最高: {latest['high']}")
    print(f"   最低: {latest['low']}")
    print(f"   收盘: {latest['close']}")
    print(f"   成交量: {latest['volume']}")
    
except Exception as e:
    print(f"❌ 错误: {e}")
    import traceback
    traceback.print_exc()

print("\n=== 测试完成 ===")

