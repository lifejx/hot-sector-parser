import sys
sys.path.insert(0, '.')

from sector_parser import get_default_sectors, CONCEPT_SECTORS

print("Testing default concept sectors...")

# 获取默认概念板块
result = get_default_sectors("concept", 3)

# 准备输出内容
output_lines = []
output_lines.append("=" * 60)
output_lines.append("测试结果 - 默认概念板块")
output_lines.append("=" * 60)
output_lines.append(f"板块数量: {len(result)}")
output_lines.append("")
output_lines.append("板块数据:")

for idx, sector in enumerate(result, 1):
    output_lines.append(f"{idx} {sector['name']}")
    output_lines.append(f"   涨跌幅: {sector['change']}%")
    output_lines.append(f"   成交额: {sector['amount']}亿")
    output_lines.append(f"   成分股数量: {len(sector['stocks'])}")
    if sector['stocks']:
        stocks_str = " ".join(sector['stocks'])
        output_lines.append(f"   成分股: {stocks_str}")
    output_lines.append("")

output_lines.append("=" * 60)

# 写入文件
with open('test_default_result.txt', 'w', encoding='utf-8') as f:
    for line in output_lines:
        f.write(line + '\n')

print("测试完成！结果已写入 test_default_result.txt")
