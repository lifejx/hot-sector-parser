import sys
import os

# 禁用Windows终端Unicode输出
sys.stdout.reconfigure(encoding='utf-8', errors='ignore')
sys.stderr.reconfigure(encoding='utf-8', errors='ignore')

current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, current_dir)

print("=" * 80)
print("Testing All Data Sources")
print("=" * 80)

from sector_parser import fetch_from_eastmoney, fetch_from_ths, fetch_from_sina

# 测试1：东方财富
print("\n[1] Testing Eastmoney (东方财富)...")
result1 = fetch_from_eastmoney("concept", 2)
if result1["success"]:
    print(f"✓ Eastmoney: SUCCESS - {len(result1['data'])} sectors")
    print(f"  Source: {result1.get('source', 'N/A')}")
    print(f"  Errors: {result1.get('errors', [])}")
else:
    print(f"✗ Eastmoney: FAILED")
    print(f"  Errors: {result1.get('errors', [])}")

# 测试2：同花顺
print("\n[2] Testing 10jqka (同花顺)...")
result2 = fetch_from_ths("concept", 2)
if result2["success"]:
    print(f"✓ 10jqka: SUCCESS - {len(result2['data'])} sectors")
    print(f"  Source: {result2.get('source', 'N/A')}")
    print(f"  Errors: {result2.get('errors', [])}")
else:
    print(f"✗ 10jqka: FAILED")
    print(f"  Errors: {result2.get('errors', [])}")

# 测试3：新浪财经
print("\n[3] Testing Sina (新浪财经)...")
result3 = fetch_from_sina("industry", 2)
if result3["success"]:
    print(f"✓ Sina: SUCCESS - {len(result3['data'])} sectors")
    print(f"  Source: {result3.get('source', 'N/A')}")
    print(f"  Errors: {result3.get('errors', [])}")
else:
    print(f"✗ Sina: FAILED")
    print(f"  Errors: {result3.get('errors', [])}")

print("\n" + "=" * 80)

# 写入总结
with open('datasource_status.txt', 'w', encoding='utf-8') as f:
    f.write("数据源状态测试报告\n")
    f.write("=" * 80 + "\n\n")
    
    f.write("1. 东方财富 (Eastmoney)\n")
    f.write("-" * 80 + "\n")
    f.write(f"状态: {'可用' if result1['success'] else '不可用'}\n")
    f.write(f"板块数量: {len(result1['data'])}\n")
    f.write(f"错误信息: {result1.get('errors', [])}\n\n")
    
    f.write("2. 同花顺 (10jqka)\n")
    f.write("-" * 80 + "\n")
    f.write(f"状态: {'可用' if result2['success'] else '不可用'}\n")
    f.write(f"板块数量: {len(result2['data'])}\n")
    f.write(f"错误信息: {result2.get('errors', [])}\n\n")
    
    f.write("3. 新浪财经 (Sina)\n")
    f.write("-" * 80 + "\n")
    f.write(f"状态: {'可用' if result3['success'] else '不可用'}\n")
    f.write(f"板块数量: {len(result3['data'])}\n")
    f.write(f"错误信息: {result3.get('errors', [])}\n\n")
    
    available = sum([result1['success'], result2['success'], result3['success']])
    f.write("=" * 80 + "\n")
    f.write(f"总结: {available}/3 个数据源可用\n")
    
    if available >= 2:
        f.write("\n✓ 多数据源降级策略可以正常工作\n")
    else:
        f.write("\n✗ 需要检查数据源配置\n")

print("\nStatus report written to datasource_status.txt")
