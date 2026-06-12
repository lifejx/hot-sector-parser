import requests
import json

print("Testing APIs directly...")

# 测试东方财富API
print("\n1. Testing Eastmoney API...")
url = 'http://push2.eastmoney.com/api/qt/clist/get?fid=f3&po=1&pz=5&pn=1&np=1&fltt=2&invt=2&fs=m:90+t3&fields=f12,f14,f3,f2,f15,f18'
headers = {
    'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 16_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.0 Mobile/15E148 Safari/604.1',
    'Referer': 'https://wap.eastmoney.com/'
}

try:
    response = requests.get(url, headers=headers, timeout=10)
    print(f"Status: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        if data.get('data') and data['data'].get('diff'):
            print(f"Success! Found {len(data['data']['diff'])} sectors")
            with open('api_test_1.txt', 'w', encoding='utf-8') as f:
                f.write("东方财富API测试结果\n")
                f.write("=" * 80 + "\n\n")
                f.write(f"状态码: {response.status_code}\n")
                f.write(f"板块数量: {len(data['data']['diff'])}\n\n")
                for item in data['data']['diff'][:5]:
                    f.write(f"- {item.get('f14', 'Unknown')}: {item.get('f3', 0)}%\n")
                f.write("\n完整数据:\n")
                f.write(json.dumps(data, ensure_ascii=False, indent=2))
        else:
            print("No data found")
            print(json.dumps(data, ensure_ascii=False)[:500])
    else:
        print(f"Failed with status {response.status_code}")
        print(response.text[:500])
        
except Exception as e:
    print(f"Error: {e}")
    with open('api_test_1_error.txt', 'w', encoding='utf-8') as f:
        f.write(f"东方财富API测试错误\n")
        f.write("=" * 80 + "\n\n")
        f.write(f"错误类型: {type(e).__name__}\n")
        f.write(f"错误信息: {str(e)}\n")

# 测试同花顺API
print("\n2. Testing 10jqka API...")
url = 'http://data.10jqka.com.cn/ifa/bkgn/gnlist'
try:
    response = requests.get(url, timeout=10)
    print(f"Status: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        if data.get('data'):
            print(f"Success! Found {len(data['data'])} sectors")
            with open('api_test_2.txt', 'w', encoding='utf-8') as f:
                f.write("同花顺API测试结果\n")
                f.write("=" * 80 + "\n\n")
                f.write(f"状态码: {response.status_code}\n")
                f.write(f"板块数量: {len(data['data'])}\n\n")
                for item in data['data'][:5]:
                    f.write(f"- {item.get('name', 'Unknown')}: {item.get('zdf', 0)}%\n")
                f.write("\n完整数据:\n")
                f.write(json.dumps(data, ensure_ascii=False, indent=2))
        else:
            print("No data found")
            print(json.dumps(data, ensure_ascii=False)[:500])
    else:
        print(f"Failed with status {response.status_code}")
        
except Exception as e:
    print(f"Error: {e}")
    with open('api_test_2_error.txt', 'w', encoding='utf-8') as f:
        f.write(f"同花顺API测试错误\n")
        f.write("=" * 80 + "\n\n")
        f.write(f"错误类型: {type(e).__name__}\n")
        f.write(f"错误信息: {str(e)}\n")

print("\n" + "=" * 80)
print("API测试完成！请查看生成的测试文件。")
