import requests
import json

print("Testing Eastmoney Push2 API directly")
print("=" * 80)

# 测试东方财富API
url = 'http://push2.eastmoney.com/api/qt/clist/get?fid=f3&po=1&pz=5&pn=1&np=1&fltt=2&invt=2&fs=m:90+t3&fields=f12,f14,f3,f2,f15,f18'
headers = {
    'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 16_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.0 Mobile/15E148 Safari/604.1',
    'Referer': 'https://wap.eastmoney.com/'
}

try:
    print("Making request to Eastmoney API...")
    response = requests.get(url, headers=headers, timeout=10)
    print(f"Status Code: {response.status_code}")
    
    if response.status_code == 200:
        print("Success! Parsing response...")
        data = response.json()
        
        # 写入完整响应
        with open('eastmoney_api_response.txt', 'w', encoding='utf-8') as f:
            f.write("东方财富 API 完整响应\n")
            f.write("=" * 80 + "\n\n")
            f.write(f"状态码: {response.status_code}\n")
            f.write(f"响应长度: {len(response.text)} bytes\n\n")
            f.write("JSON 数据:\n")
            f.write(json.dumps(data, ensure_ascii=False, indent=2))
        
        print(f"\nData found!")
        print(f"Total sectors: {len(data.get('data', {}).get('diff', []))}")
        
        print("\nTop 5 sectors:")
        for i, item in enumerate(data.get('data', {}).get('diff', [])[:5]):
            name = item.get('f14', 'Unknown')
            change = item.get('f3', 0)
            code = item.get('f12', '')
            print(f"{i+1}. {name} ({code}): {change}%")
        
        print("\n✓ Test successful! Results saved to eastmoney_api_response.txt")
        
    else:
        print(f"Failed! Status: {response.status_code}")
        print(f"Response: {response.text[:500]}")
        
        with open('eastmoney_api_error.txt', 'w', encoding='utf-8') as f:
            f.write("东方财富 API 错误\n")
            f.write("=" * 80 + "\n\n")
            f.write(f"状态码: {response.status_code}\n")
            f.write(f"错误信息: {response.text}\n")
            
except requests.exceptions.Timeout:
    print("✗ Timeout error! The API took too long to respond.")
    with open('eastmoney_api_error.txt', 'w', encoding='utf-8') as f:
        f.write("东方财富 API 超时\n")
        f.write("=" * 80 + "\n\n")
        f.write("请求超时，请检查网络连接。\n")
        
except requests.exceptions.ConnectionError as e:
    print(f"✗ Connection error! {e}")
    with open('eastmoney_api_error.txt', 'w', encoding='utf-8') as f:
        f.write("东方财富 API 连接错误\n")
        f.write("=" * 80 + "\n\n")
        f.write(f"错误类型: ConnectionError\n")
        f.write(f"错误信息: {str(e)}\n")
        
except Exception as e:
    print(f"✗ Unexpected error: {e}")
    with open('eastmoney_api_error.txt', 'w', encoding='utf-8') as f:
        f.write("东方财富 API 未知错误\n")
        f.write("=" * 80 + "\n\n")
        f.write(f"错误类型: {type(e).__name__}\n")
        f.write(f"错误信息: {str(e)}\n")

print("\n" + "=" * 80)
print("Test completed. Check the output files for details.")
