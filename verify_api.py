import sys
import json
import requests

print("Testing Eastmoney API...")

# 测试东方财富概念板块接口
url = 'http://push2.eastmoney.com/api/qt/clist/get?fid=f3&po=1&pz=5&pn=1&np=1&fltt=2&invt=2&fs=m:90+t3&fields=f12,f14,f3,f2,f15,f18'
headers = {
    'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 16_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.0 Mobile/15E148 Safari/604.1',
    'Referer': 'https://wap.eastmoney.com/'
}

try:
    response = requests.get(url, headers=headers, timeout=10)
    print(f"Eastmoney API Status: {response.status_code}")
    
    data = response.json()
    if data.get('data') and data['data'].get('diff'):
        print(f"Success! Found {len(data['data']['diff'])} sectors")
        for item in data['data']['diff'][:3]:
            name = item.get('f14', 'Unknown')
            change = item.get('f3', 0)
            print(f"  - {name}: {change}%")
    else:
        print("No data found")
        
except Exception as e:
    print(f"Error: {e}")

print()
print("Testing 10jqka API...")

# 测试同花顺概念板块接口
url = 'http://data.10jqka.com.cn/ifa/bkgn/gnlist'
try:
    response = requests.get(url, timeout=10)
    print(f"10jqka API Status: {response.status_code}")
    
    data = response.json()
    if data.get('data'):
        print(f"Success! Found {len(data['data'])} sectors")
        for item in data['data'][:3]:
            name = item.get('name', 'Unknown')
            change = item.get('zdf', 0)
            print(f"  - {name}: {change}%")
    else:
        print("No data found")
        
except Exception as e:
    print(f"Error: {e}")

# 写入测试结果
with open('api_verify_result.txt', 'w', encoding='utf-8') as f:
    f.write("API Verification Results\n")
    f.write("=======================\n\n")
    
    # 测试东方财富
    try:
        response = requests.get('http://push2.eastmoney.com/api/qt/clist/get?fid=f3&po=1&pz=5&pn=1&np=1&fltt=2&invt=2&fs=m:90+t3&fields=f12,f14,f3,f2,f15,f18', 
                              headers=headers, timeout=10)
        f.write(f"东方财富概念板块 API: Status {response.status_code}\n")
        if response.status_code == 200:
            data = response.json()
            if data.get('data') and data['data'].get('diff'):
                f.write(f"  ✓ 成功获取 {len(data['data']['diff'])} 个板块\n")
                for item in data['data']['diff'][:3]:
                    f.write(f"    - {item.get('f14', 'Unknown')}: {item.get('f3', 0)}%\n")
            else:
                f.write("  ✗ 无数据返回\n")
    except Exception as e:
        f.write(f"  ✗ 错误: {e}\n")
    
    f.write("\n")
    
    # 测试同花顺
    try:
        response = requests.get('http://data.10jqka.com.cn/ifa/bkgn/gnlist', timeout=10)
        f.write(f"同花顺概念板块 API: Status {response.status_code}\n")
        if response.status_code == 200:
            data = response.json()
            if data.get('data'):
                f.write(f"  ✓ 成功获取 {len(data['data'])} 个板块\n")
                for item in data['data'][:3]:
                    f.write(f"    - {item.get('name', 'Unknown')}: {item.get('zdf', 0)}%\n")
            else:
                f.write("  ✗ 无数据返回\n")
    except Exception as e:
        f.write(f"  ✗ 错误: {e}\n")

print()
print("测试完成！结果已写入 api_verify_result.txt")
