import sys
sys.path.insert(0, '.')

from sector_parser import get_sector_data, format_output

# 测试概念板块
print("Testing concept sectors...")
result = get_sector_data("concept", 3)

# 准备输出内容
output_lines = []
output_lines.append("=" * 60)
output_lines.append("测试结果 - 概念板块")
output_lines.append("=" * 60)
output_lines.append(f"数据源: {result['source']}")
output_lines.append(f"状态: {result['status']}")
output_lines.append(f"错误信息: {result.get('errors', [])}")
output_lines.append("")
output_lines.append("板块数据:")

for idx, sector in enumerate(result["data"], 1):
    output_lines.append(f"{idx} {sector['name']}")
    output_lines.append(f"   涨跌幅: {sector['change']}%")
    output_lines.append(f"   成交额: {sector['amount']}亿")
    output_lines.append(f"   成分股数量: {len(sector['stocks'])}")
    if sector['stocks']:
        stocks_str = " ".join(sector['stocks'][:10])
        output_lines.append(f"   成分股: {stocks_str}")
        if len(sector['stocks']) > 10:
            output_lines.append(f"   ... 还有{len(sector['stocks']) - 10}只股票")
    output_lines.append("")

output_lines.append("=" * 60)

# 写入文件
with open('sector_test_result.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(output_lines))

# 输出到控制台
print('\n'.join(output_lines))
print("\n测试完成！结果已写入 sector_test_result.txt")
