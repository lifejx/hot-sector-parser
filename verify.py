import sys
sys.path.insert(0, '.')

from sector_parser import get_sector_data, format_output

# 测试概念板块
print("=== 测试概念板块 ===")
result = get_sector_data("concept", 5)
print(f"数据源: {result['source']}")
print(f"状态: {result['status']}")
print(f"错误信息: {result.get('errors', [])}")
print()
print("板块数据:")
for sector in result["data"]:
    print(f"  {sector['name']}: {len(sector['stocks'])}只成分股")
    if sector['stocks']:
        print(f"    前5只: {sector['stocks'][:5]}")
print()

# 测试行业板块
print("=== 测试行业板块 ===")
result = get_sector_data("industry", 5)
print(f"数据源: {result['source']}")
print(f"状态: {result['status']}")
print(f"错误信息: {result.get('errors', [])}")
print()
print("板块数据:")
for sector in result["data"]:
    print(f"  {sector['name']}: {len(sector['stocks'])}只成分股")
    if sector['stocks']:
        print(f"    前5只: {sector['stocks'][:5]}")
