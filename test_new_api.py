import requests
import json

print("Testing Eastmoney APIs...")
print("=" * 80)

# 测试1：板块列表API
print("\n[1] Testing Sector List API...")
url = 'http://push2.eastmoney.com/api/qt/clist/get?pn=1&pz=30&po=1&np=1&fields=f12,f14,f3,f2&fid=f3&fs=m:90+t:2'
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Referer': 'https://www.eastmoney.com/'
}

try:
    response = requests.get(url, headers=headers, timeout=10)
    print(f"Status: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        
        with open('api_test_sectors.txt', 'w', encoding='utf-8') as f:
            f.write("东方财富板块列表API测试\n")
            f.write("=" * 80 + "\n\n")
            f.write(f"状态码: {response.status_code}\n")
            f.write(f"API: {url}\n\n")
            
            if data.get('data'):
                f.write(f"成功获取板块数据!\n\n")
                f.write("前10个板块:\n")
                f.write("-" * 80 + "\n")
                
                # 处理数据
                sectors = data['data']
                if isinstance(sectors, dict):
                    sectors = sectors.get('diff', [])
                
                for i, sector in enumerate(sectors[:10], 1):
                    f.write(f"{i}. {sector.get('f14', 'Unknown')} ({sector.get('f12', 'N/A')})\n")
                    f.write(f"   涨跌幅: {sector.get('f3', 0)}%\n")
                    f.write(f"   最新价: {sector.get('f2', 0)}\n\n")
                
                f.write("\n完整数据:\n")
                f.write(json.dumps(data, ensure_ascii=False, indent=2))
                
                print(f"Success! Found {len(sectors)} sectors")
                print("\nTop 5 sectors:")
                for i, sector in enumerate(sectors[:5], 1):
                    print(f"{i}. {sector.get('f14', 'Unknown')} ({sector.get('f12', 'N/A')}): {sector.get('f3', 0)}%")
            else:
                f.write("No data found\n")
                f.write("Response:\n")
                f.write(json.dumps(data, ensure_ascii=False, indent=2))
                print("No data in response")
                
    else:
        print(f"HTTP Error: {response.status_code}")
        with open('api_test_sectors.txt', 'w', encoding='utf-8') as f:
            f.write(f"HTTP错误: {response.status_code}\n")
            f.write(f"响应: {response.text}")
            
except Exception as e:
    print(f"Error: {e}")
    with open('api_test_sectors.txt', 'w', encoding='utf-8') as f:
        f.write(f"错误: {str(e)}\n")

# 测试2：成分股API
print("\n" + "=" * 80)
print("\n[2] Testing Stock List API...")
url = 'http://push2.eastmoney.com/api/qt/clist/get?fid=f3&po=1&pz=50&pn=1&np=1&fltt=2&invt=2&fs=b:BK1625&fields=f12,f14,f3,f2'

try:
    response = requests.get(url, headers=headers, timeout=10)
    print(f"Status: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        
        with open('api_test_stocks.txt', 'w', encoding='utf-8') as f:
            f.write("东方财富成分股API测试\n")
            f.write("=" * 80 + "\n\n")
            f.write(f"状态码: {response.status_code}\n")
            f.write(f"API: {url}\n\n")
            
            if data.get('data'):
                f.write(f"成功获取成分股数据!\n\n")
                f.write("前20只股票:\n")
                f.write("-" * 80 + "\n")
                
                # 处理数据
                stocks = data['data']
                if isinstance(stocks, dict):
                    stocks = stocks.get('diff', [])
                
                for i, stock in enumerate(stocks[:20], 1):
                    f.write(f"{i}. {stock.get('f14', 'Unknown')} ({stock.get('f12', 'N/A')})\n")
                    f.write(f"   涨跌幅: {stock.get('f3', 0)}%\n")
                    f.write(f"   最新价: {stock.get('f2', 0)}\n\n")
                
                f.write(f"\n总计: {len(stocks)} 只股票\n\n")
                f.write("完整数据:\n")
                f.write(json.dumps(data, ensure_ascii=False, indent=2))
                
                print(f"Success! Found {len(stocks)} stocks")
                print("\nTop 10 stocks:")
                for i, stock in enumerate(stocks[:10], 1):
                    print(f"{i}. {stock.get('f14', 'Unknown')} ({stock.get('f12', 'N/A')}): {stock.get('f3', 0)}%")
            else:
                f.write("No data found\n")
                f.write("Response:\n")
                f.write(json.dumps(data, ensure_ascii=False, indent=2))
                print("No data in response")
                
    else:
        print(f"HTTP Error: {response.status_code}")
        with open('api_test_stocks.txt', 'w', encoding='utf-8') as f:
            f.write(f"HTTP错误: {response.status_code}\n")
            f.write(f"响应: {response.text}")
            
except Exception as e:
    print(f"Error: {e}")
    with open('api_test_stocks.txt', 'w', encoding='utf-8') as f:
        f.write(f"错误: {str(e)}\n")

print("\n" + "=" * 80)
print("Test completed! Check api_test_sectors.txt and api_test_stocks.txt")
