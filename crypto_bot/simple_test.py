print("开始测试...")

try:
    from data_loader import fetch_data
    print("导入成功")
    
    df = fetch_data()
    print(f"获取到 {len(df)} 行数据")
    print("最后3行:")
    print(df.tail(3))
    
    # 写入文件
    with open("test_result.txt", "w", encoding="utf-8") as f:
        f.write(f"数据行数: {len(df)}\n")
        f.write("最后5行数据:\n")
        f.write(str(df.tail()))
    
    print("结果已保存到 test_result.txt")
    
except Exception as e:
    print(f"错误: {e}")
    with open("error.txt", "w", encoding="utf-8") as f:
        f.write(str(e))

