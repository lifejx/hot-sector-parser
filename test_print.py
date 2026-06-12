import sys

print("Python version:", sys.version)
print("sys.stdout encoding:", sys.stdout.encoding)

# 测试中文输出
try:
    print("中文测试")
    print("测试成功")
except Exception as e:
    print(f"Error: {e}")

# 尝试写入文件
with open('test_result.txt', 'w', encoding='utf-8') as f:
    f.write("中文测试\n")
    f.write("测试成功\n")
    f.write("Python version: " + sys.version + "\n")

print("结果已写入文件 test_result.txt")
