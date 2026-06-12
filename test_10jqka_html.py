import requests
import re
import sys

# 禁用Windows终端Unicode输出
sys.stdout.reconfigure(encoding='utf-8', errors='ignore')
sys.stderr.reconfigure(encoding='utf-8', errors='ignore')

print("Testing 10jqka HTML Parsing...")
print("=" * 80)

# 测试同花顺HTML页面解析
url = 'https://q.10jqka.com.cn/gn/detail/code/308614/'
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Referer': 'https://www.10jqka.com.cn/'
}

try:
    print(f"URL: {url}")
    response = requests.get(url, headers=headers, timeout=10)
    print(f"Status: {response.status_code}")
    
    if response.status_code == 200:
        # 检查编码
        print(f"Detected encoding: {response.encoding}")
        
        # 尝试用GBK解码
        try:
            html = response.content.decode('gbk')
            print("✓ Successfully decoded with GBK")
        except:
            print("✗ GBK decode failed, trying other methods")
            html = response.text
        
        # 写入原始HTML用于调试
        with open('ths_html_raw.txt', 'w', encoding='utf-8') as f:
            f.write("同花顺HTML原始内容\n")
            f.write("=" * 80 + "\n\n")
            f.write(f"URL: {url}\n")
            f.write(f"Status: {response.status_code}\n")
            f.write(f"Encoding: {response.encoding}\n\n")
            f.write("=" * 80 + "\n")
            f.write("HTML Content:\n")
            f.write("=" * 80 + "\n\n")
            f.write(html[:5000])  # 只写入前5000字符
        
        # 使用用户提供的正则表达式
        # /stockpage\.10jqka\.com\.cn\/(\d{6})(?!\/)"[^>]*>([^<]{2,6})</g
        pattern = r'stockpage\.10jqka\.com\.cn\/(\d{6})(?!\/)"[^>]*>([^<]{2,6})'
        matches = re.findall(pattern, html)
        
        print(f"\nFound {len(matches)} stock matches with regex")
        
        # 另一种模式：匹配带斜杠的代码和不带斜杠的名称
        pattern2 = r'<a href="[^"]*?stockpage\.10jqka\.com\.cn\/(\d{6})/?"[^>]*>([^<]+)</a>'
        matches2 = re.findall(pattern2, html)
        
        print(f"Found {len(matches2)} matches with pattern2")
        
        # 写入解析结果
        with open('ths_parsing_result.txt', 'w', encoding='utf-8') as f:
            f.write("同花顺HTML解析结果\n")
            f.write("=" * 80 + "\n\n")
            f.write(f"URL: {url}\n")
            f.write(f"Status: {response.status_code}\n")
            f.write(f"Encoding: {response.encoding}\n\n")
            
            f.write("=" * 80 + "\n")
            f.write("Pattern 1 (User's regex):\n")
            f.write("=" * 80 + "\n")
            f.write(f"Pattern: {pattern}\n")
            f.write(f"Matches: {len(matches)}\n\n")
            
            if matches:
                f.write("解析出的股票:\n")
                for i, (code, name) in enumerate(matches[:30], 1):
                    f.write(f"{i}. {code} {name}\n")
            else:
                f.write("无匹配\n")
            
            f.write("\n" + "=" * 80 + "\n")
            f.write("Pattern 2 (Alternative):\n")
            f.write("=" * 80 + "\n")
            f.write(f"Pattern: {pattern2}\n")
            f.write(f"Matches: {len(matches2)}\n\n")
            
            if matches2:
                f.write("解析出的股票:\n")
                for i, (code, name) in enumerate(matches2[:30], 1):
                    f.write(f"{i}. {code} {name}\n")
            else:
                f.write("无匹配\n")
        
        # 显示结果
        if matches:
            print("\n✓ Pattern 1 (User's regex) worked:")
            for i, (code, name) in enumerate(matches[:10], 1):
                print(f"  {i}. {code} {name}")
        elif matches2:
            print("\n✓ Pattern 2 worked:")
            for i, (code, name) in enumerate(matches2[:10], 1):
                print(f"  {i}. {code} {name}")
        else:
            print("\n✗ No matches found with either pattern")
            print("\nSearching for stock links in HTML...")
            
            # 尝试找到所有包含股票代码的链接
            all_links = re.findall(r'<a[^>]+href="[^"]*?(\d{6})[^"]*"[^>]*>([^<]+)</a>', html)
            print(f"Found {len(all_links)} potential links")
            
            if all_links:
                with open('ths_all_links.txt', 'w', encoding='utf-8') as f:
                    f.write("所有找到的链接\n")
                    f.write("=" * 80 + "\n\n")
                    for i, (code, text) in enumerate(all_links[:50], 1):
                        f.write(f"{i}. Code: {code}, Text: {text}\n")
                
                print("\nFirst 10 links:")
                for i, (code, text) in enumerate(all_links[:10], 1):
                    print(f"  {i}. {code} {text}")
    
    else:
        print(f"✗ HTTP Error: {response.status_code}")
        with open('ths_error.txt', 'w', encoding='utf-8') as f:
            f.write(f"HTTP错误: {response.status_code}\n")
            f.write(f"响应: {response.text[:500]}")
            
except Exception as e:
    print(f"✗ Error: {e}")
    import traceback
    traceback.print_exc()
    with open('ths_test_error.txt', 'w', encoding='utf-8') as f:
        f.write(f"错误: {str(e)}\n")
        f.write(traceback.format_exc())

print("\n" + "=" * 80)
print("Test completed! Check the result files.")
