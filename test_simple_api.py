import requests

print("Simple API connectivity test")
print("=" * 80)

# 测试东方财富
print("\nTesting Eastmoney...")
try:
    url = 'http://push2.eastmoney.com/api/qt/clist/get?fid=f3&po=1&pz=3&pn=1&np=1&fltt=2&invt=2&fs=m:90+t3&fields=f12,f14,f3'
    headers = {
        'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 16_0 like Mac OS X)',
        'Referer': 'https://wap.eastmoney.com/'
    }
    response = requests.get(url, headers=headers, timeout=5)
    print(f"Eastmoney: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        if data.get('data') and data['data'].get('diff'):
            print(f"Success: {len(data['data']['diff'])} sectors found")
            with open('simple_test_result.txt', 'w', encoding='utf-8') as f:
                f.write("东方财富 API 测试\n")
                f.write("=" * 80 + "\n\n")
                f.write(f"状态码: {response.status_code}\n")
                f.write(f"成功获取 {len(data['data']['diff'])} 个板块\n\n")
                for item in data['data']['diff'][:5]:
                    f.write(f"- {item.get('f14', 'Unknown')}: {item.get('f3', 0)}%\n")
                f.write("\n\n完整响应:\n")
                f.write(str(data)[:2000])
        else:
            print("No data in response")
except Exception as e:
    print(f"Eastmoney Error: {e}")

print("\n" + "=" * 80)
print("测试完成")
