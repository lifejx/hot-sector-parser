import sys
sys.path.insert(0, '.')

# 先测试默认数据是否正常
from sector_parser import CONCEPT_SECTORS, INDUSTRY_SECTORS, get_default_sectors

print("=== 测试默认数据 ===")
print(f"概念板块数量: {len(CONCEPT_SECTORS)}")
print(f"行业板块数量: {len(INDUSTRY_SECTORS)}")

# 获取前3个概念板块
concept_data = get_default_sectors("concept", 3)
print("\n概念板块示例:")
for sector in concept_data:
    print(f"  {sector['name']}: {len(sector['stocks'])}只成分股")

# 获取前3个行业板块
industry_data = get_default_sectors("industry", 3)
print("\n行业板块示例:")
for sector in industry_data:
    print(f"  {sector['name']}: {len(sector['stocks'])}只成分股")

# 写入文件
with open('simple_test_result.txt', 'w', encoding='utf-8') as f:
    f.write("=== 默认数据测试 ===\n")
    f.write(f"概念板块数量: {len(CONCEPT_SECTORS)}\n")
    f.write(f"行业板块数量: {len(INDUSTRY_SECTORS)}\n")
    f.write("\n概念板块示例:\n")
    for sector in concept_data:
        f.write(f"  {sector['name']}: {len(sector['stocks'])}只成分股\n")
        f.write(f"    {sector['stocks']}\n")
    f.write("\n行业板块示例:\n")
    for sector in industry_data:
        f.write(f"  {sector['name']}: {len(sector['stocks'])}只成分股\n")
        f.write(f"    {sector['stocks']}\n")

print("\n测试完成，结果已写入 simple_test_result.txt")
