import sys
sys.path.insert(0, '.')

from sector_parser import get_sector_data

# 测试概念板块
result = get_sector_data("concept", 3)

# 准备输出内容
output_lines = []
output_lines.append("=" * 80)
output_lines.append("测试结果 - 概念板块 (使用新API)")
output_lines.append("=" * 80)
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
    if sector['stocks'] and sector['stocks'][0] != "000000 暂无数据":
        stocks_str = " ".join(sector['stocks'][:10])
        output_lines.append(f"   成分股: {stocks_str}")
        if len(sector['stocks']) > 10:
            output_lines.append(f"   ... 还有{len(sector['stocks']) - 10}只股票")
    else:
        output_lines.append(f"   成分股: 暂无数据")
    output_lines.append("")

output_lines.append("=" * 80)

# 测试行业板块
result2 = get_sector_data("industry", 3)

output_lines.append("")
output_lines.append("=" * 80)
output_lines.append("测试结果 - 行业板块 (使用新API)")
output_lines.append("=" * 80)
output_lines.append(f"数据源: {result2['source']}")
output_lines.append(f"状态: {result2['status']}")
output_lines.append(f"错误信息: {result2.get('errors', [])}")
output_lines.append("")
output_lines.append("板块数据:")

for idx, sector in enumerate(result2["data"], 1):
    output_lines.append(f"{idx} {sector['name']}")
    output_lines.append(f"   涨跌幅: {sector['change']}%")
    output_lines.append(f"   成交额: {sector['amount']}亿")
    output_lines.append(f"   成分股数量: {len(sector['stocks'])}")
    if sector['stocks'] and sector['stocks'][0] != "000000 暂无数据":
        stocks_str = " ".join(sector['stocks'][:10])
        output_lines.append(f"   成分股: {stocks_str}")
        if len(sector['stocks']) > 10:
            output_lines.append(f"   ... 还有{len(sector['stocks']) - 10}只股票")
    else:
        output_lines.append(f"   成分股: 暂无数据")
    output_lines.append("")

output_lines.append("=" * 80)

# 写入文件
with open('api_test_result.txt', 'w', encoding='utf-8') as f:
    for line in output_lines:
        f.write(line + '\n')

print("测试完成！结果已写入 api_test_result.txt")
