import requests
import json

print("Testing Eastmoney Encoding...")
print("=" * 80)

# 测试1：直接获取板块列表
print("\n[1] Testing Eastmoney Sector API (with requests default)...")
url = 'http://push2.eastmoney.com/api/qt/clist/get?pn=1&pz=5&po=1&np=1&fields=f12,f14,f3,f2&fid=f3&fs=m:90+t:2'
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Referer': 'https://www.eastmoney.com/'
}

try:
    response = requests.get(url, headers=headers, timeout=10)
    print(f"Status: {response.status_code}")
    print(f"Encoding from headers: {response.encoding}")
    print(f"Content-Type: {response.headers.get('Content-Type', 'Not set')}")
    
    # 检查是否为乱码
    text = response.text
    has_garbled = '�' in text or '锛' in text or '涓' in text
    
    with open('encoding_test_result.txt', 'w', encoding='utf-8') as f:
        f.write("东方财富编码测试\n")
        f.write("=" * 80 + "\n\n")
        f.write(f"状态码: {response.status_code}\n")
        f.write(f"Headers编码: {response.encoding}\n")
        f.write(f"Content-Type: {response.headers.get('Content-Type', 'Not set')}\n")
        f.write(f"是否有乱码: {'是' if has_garbled else '否'}\n\n")
        
        if response.status_code == 200:
            data = response.json()
            if data.get('data'):
                f.write("数据示例（前3个板块）:\n")
                f.write("-" * 80 + "\n")
                
                sectors = data['data']
                if isinstance(sectors, dict):
                    sectors = sectors.get('diff', [])
                
                for i, sector in enumerate(sectors[:3], 1):
                    f.write(f"{i}. {sector.get('f14', 'Unknown')} ({sector.get('f12', 'N/A')})\n")
                    f.write(f"   涨跌幅: {sector.get('f3', 0)}%\n\n")
                
                f.write("\n✓ 数据正常，无乱码问题\n")
            else:
                f.write("✗ 数据为空\n")
        
        f.write("\n完整响应:\n")
        f.write(json.dumps(data, ensure_ascii=False, indent=2))
    
    if has_garbled:
        print("✗ 发现乱码字符")
    else:
        print("✓ 数据正常，无乱码")
    
    print(f"\nResponse text preview: {text[:200]}...")
    
except Exception as e:
    print(f"✗ Error: {e}")
    with open('encoding_test_error.txt', 'w', encoding='utf-8') as f:
        f.write(f"错误: {str(e)}\n")

print("\n" + "=" * 80)
print("Encoding test completed!")
