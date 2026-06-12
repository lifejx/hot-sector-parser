import requests
import json
import sys
import io

# 修复Windows编码问题
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

print("Simple Direct API Test")
print("=" * 80)

# 测试1：东方财富API (尝试HTTPS)
print("\n[1] Testing Eastmoney Push2 API (HTTPS)...")
try:
    url = 'https://push2.eastmoney.com/api/qt/clist/get?fid=f3&po=1&pz=5&pn=1&np=1&fltt=2&invt=2&fs=m:90+t3&fields=f12,f14,f3'
    headers = {
        'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 16_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.0 Mobile/15E148 Safari/604.1',
        'Referer': 'https://wap.eastmoney.com/',
        'Accept': 'application/json',
        'Accept-Language': 'zh-CN,zh;q=0.9'
    }
    
    print(f"URL: {url[:80]}...")
    response = requests.get(url, headers=headers, timeout=10)
    
    print(f"Status: {response.status_code}")
    
    if response.status_code == 200:
        try:
            data = response.json()
            
            # 检查数据结构
            if data and 'data' in data and data['data']:
                diff_data = data['data']
                # 可能是字典或列表
                if isinstance(diff_data, dict) and 'diff' in diff_data:
                    sectors = diff_data['diff']
                    print(f"✓ Success! Found {len(sectors)} sectors")
                    with open('test1_result.txt', 'w', encoding='utf-8') as f:
                        f.write("东方财富API测试结果\n")
                        f.write("=" * 80 + "\n\n")
                        f.write(f"状态码: {response.status_code}\n")
                        f.write(f"板块数量: {len(sectors)}\n\n")
                        for item in sectors[:5]:
                            f.write(f"- {item.get('f14', 'Unknown')}: {item.get('f3', 0)}%\n")
                        f.write("\n\n完整数据:\n")
                        f.write(json.dumps(data, ensure_ascii=False, indent=2))
                elif isinstance(diff_data, list):
                    print(f"✓ Success! Found {len(diff_data)} sectors")
                    with open('test1_result.txt', 'w', encoding='utf-8') as f:
                        f.write("东方财富API测试结果\n")
                        f.write("=" * 80 + "\n\n")
                        f.write(f"状态码: {response.status_code}\n")
                        f.write(f"板块数量: {len(diff_data)}\n\n")
                        for item in diff_data[:5]:
                            f.write(f"- {item.get('f14', 'Unknown')}: {item.get('f3', 0)}%\n")
                        f.write("\n\n完整数据:\n")
                        f.write(json.dumps(data, ensure_ascii=False, indent=2))
                else:
                    print(f"✗ Unexpected data structure")
                    with open('test1_result.txt', 'w', encoding='utf-8') as f:
                        f.write("东方财富API测试结果\n")
                        f.write("=" * 80 + "\n\n")
                        f.write(f"状态码: {response.status_code}\n")
                        f.write(f"数据类型: {type(diff_data)}\n")
                        f.write("\n完整数据:\n")
                        f.write(json.dumps(data, ensure_ascii=False, indent=2))
            else:
                print(f"✗ No data in response")
                with open('test1_result.txt', 'w', encoding='utf-8') as f:
                    f.write("东方财富API测试结果\n")
                    f.write("=" * 80 + "\n\n")
                    f.write(f"状态码: {response.status_code}\n")
                    f.write(f"数据为空\n\n")
                    f.write("完整响应:\n")
                    f.write(json.dumps(data, ensure_ascii=False, indent=2))
                
        except json.JSONDecodeError as e:
            print(f"✗ JSON decode error: {e}")
            with open('test1_result.txt', 'w', encoding='utf-8') as f:
                f.write("JSON 解析错误\n")
                f.write(str(e) + "\n\n")
                f.write("响应内容:\n")
                f.write(response.text[:1000])
    else:
        print(f"✗ HTTP Error: {response.status_code}")
        with open('test1_result.txt', 'w', encoding='utf-8') as f:
            f.write("HTTP 错误\n")
            f.write(f"状态码: {response.status_code}\n")
            f.write(f"响应: {response.text[:500]}")
            
except Exception as e:
    print(f"✗ Exception: {type(e).__name__}: {e}")
    with open('test1_result.txt', 'w', encoding='utf-8') as f:
        f.write("请求异常\n")
        f.write(f"类型: {type(e).__name__}\n")
        f.write(f"信息: {str(e)}\n")

# 测试2：同花顺API
print("\n[2] Testing 10jqka API...")
try:
    url = 'http://data.10jqka.com.cn/ifa/bkgn/gnlist'
    print(f"URL: {url}")
    response = requests.get(url, timeout=10)
    
    print(f"Status: {response.status_code}")
    
    if response.status_code == 200:
        try:
            data = response.json()
            print(f"✓ Success! Found {len(data.get('data', []))} sectors")
            
            with open('test2_result.txt', 'w', encoding='utf-8') as f:
                f.write("同花顺API测试结果\n")
                f.write("=" * 80 + "\n\n")
                f.write(f"状态码: {response.status_code}\n")
                f.write(f"板块数量: {len(data.get('data', []))}\n\n")
                for item in data.get('data', [])[:5]:
                    f.write(f"- {item.get('name', 'Unknown')}: {item.get('zdf', 0)}%\n")
                f.write("\n\n完整数据:\n")
                f.write(json.dumps(data, ensure_ascii=False, indent=2))
                
        except json.JSONDecodeError as e:
            print(f"✗ JSON decode error: {e}")
            with open('test2_result.txt', 'w', encoding='utf-8') as f:
                f.write("JSON 解析错误\n")
                f.write(str(e) + "\n\n")
                f.write("响应内容:\n")
                f.write(response.text[:1000])
    else:
        print(f"✗ HTTP Error: {response.status_code}")
        
except Exception as e:
    print(f"✗ Exception: {type(e).__name__}: {e}")

print("\n" + "=" * 80)
print("Test completed! Check test1_result.txt and test2_result.txt for details.")
