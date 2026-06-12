import sys
sys.path.insert(0, '.')

from sector_parser import get_sector_data, format_output

# 测试概念板块
result = get_sector_data("concept", 3)

# 将结果写入文件
with open('test_concept_result.txt', 'w', encoding='utf-8') as f:
    f.write(f"数据源: {result['source']}\n")
    f.write(f"状态: {result['status']}\n")
    f.write(f"错误信息: {result.get('errors', [])}\n")
    f.write("\n")
    f.write("板块数据:\n")
    for sector in result["data"]:
        f.write(f"  名称: {sector['name']}\n")
        f.write(f"  涨跌幅: {sector['change']}%\n")
        f.write(f"  成交额: {sector['amount']}亿\n")
        f.write(f"  成分股数量: {len(sector['stocks'])}\n")
        if sector['stocks']:
            f.write(f"  成分股: {' '.join(sector['stocks'][:10])}\n")
            if len(sector['stocks']) > 10:
                f.write(f"  ... 还有{len(sector['stocks']) - 10}只股票\n")
        f.write("\n")

print("测试完成，结果已写入 test_concept_result.txt")
