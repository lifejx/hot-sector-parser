import sys
import os

# 添加当前目录到路径
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, current_dir)

# 直接导入并测试
try:
    from sector_parser import get_sector_data
    
    print("Import successful!", file=sys.stderr)
    print("Testing get_sector_data...", file=sys.stderr)
    
    # 测试概念板块
    result = get_sector_data("concept", 3)
    
    # 写入结果到文件
    with open('test_result_direct.txt', 'w', encoding='utf-8') as f:
        f.write("=" * 80 + "\n")
        f.write("测试结果\n")
        f.write("=" * 80 + "\n\n")
        
        f.write(f"数据源: {result['source']}\n")
        f.write(f"状态: {result['status']}\n")
        f.write(f"错误信息: {result.get('errors', [])}\n\n")
        
        f.write("板块数据:\n")
        f.write("-" * 80 + "\n")
        
        for idx, sector in enumerate(result["data"], 1):
            f.write(f"\n{idx}. {sector['name']}\n")
            f.write(f"   涨跌幅: {sector['change']}%\n")
            f.write(f"   成交额: {sector['amount']}亿\n")
            f.write(f"   成分股数量: {len(sector['stocks'])}\n")
            
            if sector['stocks'] and sector['stocks'][0] != "000000 暂无数据":
                stocks_str = " ".join(sector['stocks'][:10])
                f.write(f"   成分股: {stocks_str}\n")
                if len(sector['stocks']) > 10:
                    f.write(f"   ... 还有{len(sector['stocks']) - 10}只股票\n")
            else:
                f.write(f"   成分股: 暂无数据\n")
        
        f.write("\n" + "=" * 80 + "\n")
    
    print("Test completed! Results written to test_result_direct.txt", file=sys.stderr)
    
except Exception as e:
    error_msg = f"Error: {str(e)}\n"
    print(error_msg, file=sys.stderr)
    
    # 写入错误信息到文件
    with open('test_error.txt', 'w', encoding='utf-8') as f:
        f.write("测试错误\n")
        f.write("=" * 80 + "\n\n")
        f.write(f"错误类型: {type(e).__name__}\n")
        f.write(f"错误信息: {str(e)}\n\n")
        f.write("详细错误:\n")
        import traceback
        f.write(traceback.format_exc())
    
    print("Error details written to test_error.txt", file=sys.stderr)
