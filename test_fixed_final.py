import sys
import os
import io
import json

# 修复Windows编码问题 - 设置控制台输出编码
if sys.platform == 'win32':
    # 设置stdout和stderr为UTF-8编码
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')

# 添加当前目录到路径
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, current_dir)

print("Testing Fixed Eastmoney API...")
print("=" * 80)

try:
    from sector_parser import get_sector_data
    
    print("\nCalling get_sector_data('concept', 3)...")
    result = get_sector_data("concept", 3)
    
    print(f"\nData Source: {result['source']}")
    print(f"Status: {result['status']}")
    
    if result.get('errors'):
        print("\nErrors:")
        for error in result['errors']:
            print(f"  - {error}")
    
    print(f"\nNumber of sectors: {len(result['data'])}")
    
    if result['data']:
        print("\nTop sectors:")
        for idx, sector in enumerate(result['data'][:3], 1):
            print(f"\n{idx}. {sector['name']}")
            print(f"   Change: {sector['change']}%")
            print(f"   Amount: {sector['amount']}亿")
            print(f"   Stocks count: {len(sector['stocks'])}")
            
            if sector['stocks'] and sector['stocks'][0] != "000000 暂无数据":
                print(f"   Sample stocks: {' '.join(sector['stocks'][:5])}")
                if len(sector['stocks']) > 5:
                    print(f"   ... and {len(sector['stocks']) - 5} more")
            else:
                print("   Stocks: 暂无数据")
    
    # 写入完整结果
    with open('final_test_result.txt', 'w', encoding='utf-8') as f:
        f.write("热门板块数据获取测试结果\n")
        f.write("=" * 80 + "\n\n")
        
        f.write(f"数据源: {result['source']}\n")
        f.write(f"状态: {result['status']}\n\n")
        
        if result.get('errors'):
            f.write("错误信息:\n")
            for error in result['errors']:
                f.write(f"  - {error}\n")
            f.write("\n")
        
        f.write(f"板块数量: {len(result['data'])}\n\n")
        
        f.write("详细数据:\n")
        f.write("-" * 80 + "\n")
        
        for idx, sector in enumerate(result['data'], 1):
            f.write(f"\n{idx}. {sector['name']}\n")
            f.write(f"   涨跌幅: {sector['change']}%\n")
            f.write(f"   成交额: {sector['amount']}亿\n")
            f.write(f"   成分股数量: {len(sector['stocks'])}\n")
            
            if sector['stocks'] and sector['stocks'][0] != "000000 暂无数据":
                f.write(f"   成分股示例: {' '.join(sector['stocks'][:10])}")
                if len(sector['stocks']) > 10:
                    f.write(f"\n   ... 还有{len(sector['stocks']) - 10}只股票\n")
                else:
                    f.write("\n")
            else:
                f.write(f"   成分股: 暂无数据\n")
    
    print("\n" + "=" * 80)
    print("Test completed successfully! Results written to final_test_result.txt")
    
except Exception as e:
    print(f"\nError: {type(e).__name__}: {e}")
    import traceback
    traceback.print_exc()
    
    # 写入错误信息
    with open('final_test_error.txt', 'w', encoding='utf-8') as f:
        f.write("测试错误\n")
        f.write("=" * 80 + "\n\n")
        f.write(f"错误类型: {type(e).__name__}\n")
        f.write(f"错误信息: {str(e)}\n\n")
        f.write("详细错误:\n")
        f.write(traceback.format_exc())
    
    print("Error details written to final_test_error.txt")
