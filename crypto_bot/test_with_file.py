import sys
from data_loader import fetch_data

# 写入文件而不是标准输出
with open("test_output.txt", "w", encoding="utf-8") as f:
    f.write("开始测试数据加载...\n")
    f.flush()
    
    try:
        df = fetch_data(symbol="ETH/USDT", timeframe="15m", limit=10)
        f.write(f"数据获取成功，形状: {df.shape}\n")
        f.write("最后3行数据:\n")
        f.write(str(df.tail(3)))
        f.write("\n测试完成\n")
    except Exception as e:
        f.write(f"错误: {e}\n")
        import traceback
        f.write(traceback.format_exc())
    
    f.flush()

print("测试完成，请查看 test_output.txt 文件")

