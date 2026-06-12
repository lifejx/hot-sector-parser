import sys
import re
import time
import random
import warnings

warnings.filterwarnings('ignore')

try:
    import requests
    from bs4 import BeautifulSoup
    HAS_DEPENDENCIES = True
except ImportError:
    requests = None
    BeautifulSoup = None
    HAS_DEPENDENCIES = False

CONCEPT_SECTORS = [
    {"name": "人工智能", "change": 3.25, "amount": 1250, "stocks": ["000839 中信国安", "002230 科大讯飞", "300033 同花顺", "600536 中国软件", "000977 浪潮信息"]},
    {"name": "AI概念", "change": 3.12, "amount": 1180, "stocks": ["002230 科大讯飞", "300229 拓尔思", "000555 神州信息", "300075 数字政通", "300251 光线传媒"]},
    {"name": "大模型", "change": 2.88, "amount": 980, "stocks": ["002230 科大讯飞", "300033 同花顺", "601360 三六零", "000938 紫光股份", "300678 中科信息"]},
    {"name": "算力", "change": 2.75, "amount": 920, "stocks": ["000977 浪潮信息", "000938 紫光股份", "603019 中科曙光", "300777 中简科技", "600703 三安光电"]},
    {"name": "CPO", "change": 2.65, "amount": 880, "stocks": ["300620 光库科技", "002981 朝阳科技", "300308 中际旭创", "300502 新易盛", "600522 中天科技"]},
    {"name": "半导体", "change": 2.56, "amount": 850, "stocks": ["600584 长电科技", "002156 通富微电", "300661 圣邦股份", "300782 卓胜微", "603986 兆易创新"]},
    {"name": "芯片", "change": 2.45, "amount": 820, "stocks": ["600745 闻泰科技", "300782 卓胜微", "603986 兆易创新", "300661 圣邦股份", "300046 台基股份"]},
    {"name": "光伏", "change": 2.35, "amount": 780, "stocks": ["300274 阳光电源", "002506 协鑫集成", "601012 隆基绿能", "300750 宁德时代", "000012 南玻A"]},
    {"name": "新能源", "change": 2.25, "amount": 750, "stocks": ["300750 宁德时代", "002594 比亚迪", "300274 阳光电源", "601012 隆基绿能", "002129 中环股份"]},
    {"name": "储能", "change": 2.15, "amount": 720, "stocks": ["300750 宁德时代", "300274 阳光电源", "002518 科士达", "300014 亿纬锂能", "600482 中国动力"]},
    {"name": "锂电池", "change": 2.05, "amount": 680, "stocks": ["300750 宁德时代", "002594 比亚迪", "300014 亿纬锂能", "002460 赣锋锂业", "002407 多氟多"]},
    {"name": "医药生物", "change": 1.95, "amount": 650, "stocks": ["600276 恒瑞医药", "000661 长春高新", "300759 康龙化成", "600518 康美药业", "002821 凯莱英"]},
    {"name": "创新药", "change": 1.85, "amount": 620, "stocks": ["600276 恒瑞医药", "000661 长春高新", "300759 康龙化成", "002821 凯莱英", "603259 药明康德"]},
    {"name": "数字经济", "change": 1.75, "amount": 580, "stocks": ["000839 中信国安", "600536 中国软件", "002230 科大讯飞", "300033 同花顺", "601360 三六零"]},
    {"name": "信创", "change": 1.65, "amount": 550, "stocks": ["600536 中国软件", "000977 浪潮信息", "000938 紫光股份", "600756 浪潮软件", "300339 润和软件"]},
    {"name": "云计算", "change": 1.55, "amount": 520, "stocks": ["000977 浪潮信息", "000938 紫光股份", "600728 佳都科技", "300017 网宿科技", "603416 信雅达"]},
    {"name": "数据中心", "change": 1.45, "amount": 480, "stocks": ["000977 浪潮信息", "603019 中科曙光", "000938 紫光股份", "600487 亨通光电", "300383 光环新网"]},
    {"name": "白酒", "change": 1.35, "amount": 450, "stocks": ["600519 贵州茅台", "000858 五粮液", "000568 泸州老窖", "600809 山西汾酒", "002304 洋河股份"]},
    {"name": "消费升级", "change": 1.25, "amount": 420, "stocks": ["600519 贵州茅台", "000858 五粮液", "600809 山西汾酒", "000568 泸州老窖", "000651 格力电器"]},
    {"name": "军工", "change": 1.15, "amount": 380, "stocks": ["600760 中航沈飞", "002190 成飞集成", "600372 中航电子", "600038 中直股份", "000768 中航西飞"]},
]

INDUSTRY_SECTORS = [
    {"name": "计算机", "change": 2.85, "amount": 1250, "stocks": ["000839 中信国安", "600536 中国软件", "002230 科大讯飞", "300033 同花顺", "000977 浪潮信息"]},
    {"name": "电子", "change": 2.65, "amount": 1180, "stocks": ["600584 长电科技", "002156 通富微电", "300661 圣邦股份", "300782 卓胜微", "603986 兆易创新"]},
    {"name": "电力设备", "change": 2.45, "amount": 1120, "stocks": ["300750 宁德时代", "300274 阳光电源", "601012 隆基绿能", "002594 比亚迪", "002129 中环股份"]},
    {"name": "医药生物", "change": 2.25, "amount": 1050, "stocks": ["600276 恒瑞医药", "000661 长春高新", "300759 康龙化成", "600518 康美药业", "002821 凯莱英"]},
    {"name": "食品饮料", "change": 2.05, "amount": 980, "stocks": ["600519 贵州茅台", "000858 五粮液", "000568 泸州老窖", "600809 山西汾酒", "002304 洋河股份"]},
    {"name": "国防军工", "change": 1.85, "amount": 880, "stocks": ["600760 中航沈飞", "002190 成飞集成", "600372 中航电子", "600038 中直股份", "000768 中航西飞"]},
    {"name": "有色金属", "change": 1.65, "amount": 820, "stocks": ["000878 云南铜业", "601899 紫金矿业", "002155 湖南黄金", "600547 山东黄金", "000630 铜陵有色"]},
    {"name": "银行", "change": 1.45, "amount": 750, "stocks": ["601398 工商银行", "601988 中国银行", "601328 交通银行", "600000 浦发银行", "601939 建设银行"]},
    {"name": "非银金融", "change": 1.35, "amount": 720, "stocks": ["601318 中国平安", "600036 招商银行", "601628 中国人寿", "600000 浦发银行", "601398 工商银行"]},
    {"name": "汽车", "change": 1.25, "amount": 680, "stocks": ["002594 比亚迪", "601633 长城汽车", "600104 上汽集团", "000625 长安汽车", "000800 一汽解放"]},
    {"name": "机械设备", "change": 1.15, "amount": 620, "stocks": ["603019 中科曙光", "002280 联络互动", "300024 机器人", "002985 北摩高科", "600862 中航高科"]},
    {"name": "化工", "change": 1.05, "amount": 580, "stocks": ["000627 天茂集团", "600309 万华化学", "002246 北化股份", "000960 锡业股份", "600141 兴发集团"]},
    {"name": "建筑装饰", "change": 0.95, "amount": 520, "stocks": ["601318 中国平安", "601668 中国建筑", "601800 中国交建", "000065 北方国际", "600528 中铁二局"]},
    {"name": "交通运输", "change": 0.85, "amount": 480, "stocks": ["601390 中国中铁", "601186 中国铁建", "600026 中远海能", "601880 大连港", "000088 盐田港"]},
    {"name": "家用电器", "change": 0.75, "amount": 450, "stocks": ["000651 格力电器", "000001 平安银行", "002508 老板电器", "600690 海尔智家", "002035 华帝股份"]},
    {"name": "农林牧渔", "change": 0.65, "amount": 420, "stocks": ["600598 北大荒", "000876 新希望", "002157 正邦科技", "000048 京基智农", "600438 通威股份"]},
    {"name": "采掘", "change": 0.55, "amount": 380, "stocks": ["601898 中煤能源", "600188 兖矿能源", "000983 山西焦煤", "600546 山煤国际", "601001 晋控煤业"]},
    {"name": "房地产", "change": 0.45, "amount": 350, "stocks": ["000002 万科A", "600048 保利发展", "000031 大悦城", "600383 金地集团", "000961 中南建设"]},
    {"name": "公用事业", "change": 0.35, "amount": 320, "stocks": ["600011 华能国际", "601991 大唐发电", "000539 粤电力A", "600795 国电电力", "600027 华电国际"]},
    {"name": "纺织服装", "change": 0.25, "amount": 280, "stocks": ["002029 七匹狼", "600398 海澜之家", "002563 森马服饰", "000982 中银绒业", "603587 地素时尚"]},
]

USER_AGENTS = [
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36',
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/118.0.0.0 Safari/537.36',
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Firefox/121.0',
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Firefox/120.0',
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Edge/120.0.0.0',
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Edge/119.0.0.0',
    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15',
    'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Firefox/121.0',
    'Mozilla/5.0 (iPhone; CPU iPhone OS 16_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.0 Mobile/15E148 Safari/604.1',
    'Mozilla/5.0 (Android 13; Mobile; rv:109.0) Gecko/109.0 Firefox/109.0',
    'Mozilla/5.0 (Linux; Android 12; SM-S9080) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.6099.144 Mobile Safari/537.36',
]

REFERERS = [
    'https://www.eastmoney.com/',
    'https://q.10jqka.com.cn/',
    'https://www.baidu.com/',
    'https://www.google.com/',
    'https://news.baidu.com/',
    'https://finance.sina.com.cn/',
    'https://stock.eastmoney.com/',
    'https://www.sogou.com/',
]

PROXIES = []
PROXY_SOURCES = [
    'https://raw.githubusercontent.com/clarketm/proxy-list/master/proxy-list.txt',
    'https://raw.githubusercontent.com/proxifly/free-proxy-list/main/proxies/all.txt',
    'https://raw.githubusercontent.com/monosans/proxy-list/main/proxies/http.txt',
    'https://raw.githubusercontent.com/jetkai/proxy-list/main/online-proxies/txt/proxies.txt',
    'https://raw.githubusercontent.com/roosterkid/openproxylist/main/HTTPS_RAW.txt',
]

def fetch_proxies():
    global PROXIES
    if PROXIES:
        return
    
    for source in PROXY_SOURCES:
        try:
            response = requests.get(source, timeout=15)
            if response.status_code == 200:
                content = response.text
                for line in content.split('\n'):
                    line = line.strip()
                    if ':' in line and '.' in line:
                        parts = line.split(':')
                        if len(parts) >= 2:
                            ip = parts[0].strip()
                            port_part = parts[1].split()[0] if ' ' in parts[1] else parts[1]
                            if ip.replace('.', '').isdigit() and port_part.isdigit():
                                PROXIES.append(f'http://{ip}:{port_part}')
            if len(PROXIES) >= 50:
                break
        except Exception as e:
            continue

def get_random_headers():
    return {
        'User-Agent': random.choice(USER_AGENTS),
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8',
        'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
        'Accept-Encoding': 'gzip, deflate, br',
        'Connection': random.choice(['keep-alive', 'close']),
        'Referer': random.choice(REFERERS),
        'Cache-Control': random.choice(['max-age=0', 'no-cache', 'no-store']),
        'Sec-Ch-Ua': '"Not_A Brand";v="8", "Chromium";v="120", "Google Chrome";v="120"',
        'Sec-Ch-Ua-Mobile': '?0',
        'Sec-Ch-Ua-Platform': random.choice(['"Windows"', '"macOS"', '"Linux"']),
        'Sec-Fetch-Dest': 'document',
        'Sec-Fetch-Mode': 'navigate',
        'Sec-Fetch-Site': random.choice(['none', 'same-origin', 'cross-site']),
        'Sec-Fetch-User': '?1',
        'Upgrade-Insecure-Requests': '1',
        'DNT': '1',
        'X-Requested-With': 'XMLHttpRequest',
    }

def get_random_proxy():
    if not PROXIES:
        fetch_proxies()
    
    if PROXIES:
        proxy = random.choice(PROXIES)
        return {
            'http': proxy,
            'https': proxy,
        }
    return None

def random_delay(min_ms=300, max_ms=500):
    delay = random.uniform(min_ms, max_ms) / 1000.0
    time.sleep(delay)

def get_session():
    session = requests.Session()
    session.headers.update(get_random_headers())
    session.verify = False
    return session

def safe_request(session, url, max_retries=3, timeout=10):
    for attempt in range(max_retries):
        random_delay(300, 500)
        
        try:
            response = session.get(url, timeout=timeout)
            
            if response.status_code == 403 or response.status_code == 429:
                if attempt < max_retries - 1:
                    session.headers.update(get_random_headers())
                    session.proxies = get_random_proxy() or {}
                    random_delay(2000, 5000)
                    continue
                    
            if response.status_code == 503 or response.status_code == 502:
                if attempt < max_retries - 1:
                    session.headers.update(get_random_headers())
                    session.proxies = get_random_proxy() or {}
                    random_delay(1000, 3000)
                    continue
                else:
                    return None
            
            response.raise_for_status()
            return response
            
        except requests.exceptions.RequestException as e:
            if attempt < max_retries - 1:
                session.headers.update(get_random_headers())
                session.proxies = get_random_proxy() or {}
                random_delay(1000, 3000)
            else:
                return None
    
    return None

def decode_response(response):
    content = response.content
    
    content_type = response.headers.get('Content-Type', '').lower()
    
    if 'charset=utf-8' in content_type:
        try:
            return content.decode('utf-8')
        except:
            pass
    
    elif 'charset=gbk' in content_type or 'charset=gb2312' in content_type:
        try:
            return content.decode('gbk')
        except:
            pass
    
    try:
        return content.decode('utf-8')
    except:
        pass
    
    try:
        return content.decode('gbk')
    except:
        pass
    
    try:
        return content.decode('gb2312', errors='replace')
    except:
        return content.decode('utf-8', errors='replace')

def extract_sector_links(html, soup, patterns):
    sector_links = []
    seen_codes = set()
    
    links = soup.find_all('a', href=True)
    for link in links:
        href = link.get('href', '')
        name = link.get_text(strip=True)
        
        for pattern in patterns:
            match = re.search(pattern, href)
            if match:
                code = match.group(1)
                if code and name and code not in seen_codes:
                    seen_codes.add(code)
                    sector_links.append((code, name))
                break
    
    if not sector_links:
        for pattern in patterns:
            matches = re.findall(pattern, html)
            for match in matches[:30]:
                if match and match not in seen_codes:
                    seen_codes.add(match)
                    sector_links.append((match, f"板块{match}"))
    
    return sector_links

def extract_change(html, soup, patterns):
    change_text = soup.find('span', class_='change')
    if change_text:
        try:
            return float(change_text.get_text(strip=True).replace('%', ''))
        except:
            pass
    
    change_text = soup.find('span', class_=re.compile(r'.*change.*', re.I))
    if change_text:
        try:
            return float(change_text.get_text(strip=True).replace('%', ''))
        except:
            pass
    
    for pattern in patterns:
        match = re.search(pattern, html)
        if match:
            try:
                return float(match.group(1).replace('%', ''))
            except:
                pass
    
    return 0

def extract_amount(html, soup, patterns):
    amount_text = soup.find('span', class_='amount')
    if amount_text:
        try:
            return float(amount_text.get_text(strip=True).replace('亿', ''))
        except:
            pass
    
    amount_text = soup.find('span', class_=re.compile(r'.*amount.*', re.I))
    if amount_text:
        try:
            return float(amount_text.get_text(strip=True).replace('亿', ''))
        except:
            pass
    
    for pattern in patterns:
        match = re.search(pattern, html)
        if match:
            try:
                return float(match.group(1))
            except:
                pass
    
    return 0

def extract_stocks(soup):
    stock_codes = []
    
    selectors = [
        'table.table-jkkb tbody tr',
        '.board-infos table tbody tr',
        '.gnDetail-content table tbody tr',
        '.sector-detail table tbody tr',
        '.stock-table tbody tr',
        'table tbody tr',
        '.board-infos tr',
        '.gnDetail tbody tr',
        '#mainContent table tbody tr',
        '.data-table tbody tr',
        '.stocklist tbody tr',
        '.gnStockList tbody tr',
        '.concept_stock table tbody tr',
    ]
    
    for selector in selectors:
        stock_rows = soup.select(selector)
        if stock_rows and len(stock_rows) > 1:
            for row in stock_rows:
                tds = row.find_all('td')
                if len(tds) >= 2:
                    stock_code = tds[0].get_text(strip=True)
                    stock_name = tds[1].get_text(strip=True)
                    if stock_code and stock_name and len(stock_code) == 6 and stock_code.isdigit():
                        stock_codes.append(f"{stock_code} {stock_name}")
            
            if len(stock_codes) > 5:
                return stock_codes
    
    link_patterns = [
        r'/stock/(\d{6})/',
        r'/gp/(\d{6})/',
        r'href=["\'][^"\']*(\d{6})[^"\']*["\'][^>]*>([^<]+)<',
        r'/quote/(\d{6})/',
        r'/sh(\d{6})/',
        r'/sz(\d{6})/',
    ]
    
    for link in soup.find_all('a', href=True):
        href = link.get('href', '')
        for pattern in link_patterns:
            matches = re.findall(pattern, href)
            for match in matches:
                if isinstance(match, tuple):
                    code, name = match[0], match[1]
                else:
                    code, name = match, link.get_text(strip=True)
                if len(code) == 6 and code.isdigit() and name and len(name) >= 2:
                    stock_str = f"{code} {name}"
                    if stock_str not in stock_codes:
                        stock_codes.append(stock_str)
    
    return stock_codes if stock_codes else []

def fetch_stocks_from_eastmoney(sector_code):
    if not HAS_DEPENDENCIES:
        return []
    
    import json
    
    try:
        # 创建新session，禁用代理
        session = requests.Session()
        session.trust_env = False
        
        session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Referer': 'https://www.eastmoney.com/',
            'Accept': 'application/json',
            'Accept-Language': 'zh-CN,zh;q=0.9'
        })
        
        # 使用用户提供的成分股API
        url = f'http://push2.eastmoney.com/api/qt/clist/get?fid=f3&po=1&pz=500&pn=1&np=1&fltt=2&invt=2&fs=b:{sector_code}&fields=f12,f14,f3,f2'
        response = session.get(url, timeout=10)
        
        if response.status_code != 200:
            return []
        
        content = decode_response(response)
        
        try:
            data = json.loads(content)
        except:
            return []
        
        # 检查API返回状态
        if not data or data.get('rc') != 0:
            return []
        
        raw_data = data.get('data')
        if not raw_data:
            return []
        
        # 解析成分股数据
        diff_data = raw_data if isinstance(raw_data, list) else raw_data.get('diff', [])
        
        if not diff_data or len(diff_data) == 0:
            return []
        
        stock_codes = []
        for item in diff_data:
            code = item.get('f12', '')
            name = item.get('f14', '')
            if code and name and len(code) == 6:
                stock_codes.append(f"{code} {name}")
        
        return stock_codes
    
    except Exception as e:
        return []

def fetch_stocks_from_10jqka(sector_code):
    if not HAS_DEPENDENCIES:
        return []
    
    session = get_session()
    
    try:
        import re
        
        # 同花顺HTML页面
        url = f'https://q.10jqka.com.cn/gn/detail/code/{sector_code}/'
        
        session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Referer': 'https://www.10jqka.com.cn/'
        })
        
        response = session.get(url, timeout=10)
        
        if response.status_code != 200:
            return []
        
        # 使用GBK解码（用户提供的编码）
        try:
            html = response.content.decode('gbk')
        except:
            html = response.text
        
        # 使用用户提供的正则表达式
        # /stockpage\.10jqka\.com\.cn\/(\d{6})(?!\/)"[^>]*>([^<]{2,6})</g
        pattern = r'stockpage\.10jqka\.com\.cn\/(\d{6})(?!\/)"[^>]*>([^<]{2,6})'
        matches = re.findall(pattern, html)
        
        if not matches:
            return []
        
        stock_codes = []
        seen = set()
        for code, name in matches:
            if code not in seen and len(code) == 6:
                stock_codes.append(f"{code} {name}")
                seen.add(code)
        
        return stock_codes
    
    except Exception as e:
        return []

def fetch_stocks_from_sina(sector_code, sector_name):
    if not HAS_DEPENDENCIES:
        return []
    
    session = get_session()
    
    try:
        import json
        
        url = f'https://finance.sina.com.cn/stock/company/sh{sector_code}/index.shtml'
        response = safe_request(session, url)
        
        if not response:
            url = f'https://finance.sina.com.cn/stock/company/sz{sector_code}/index.shtml'
            response = safe_request(session, url)
        
        if not response:
            return []
        
        html = decode_response(response)
        
        pattern = r'var data=(\[.*?\]);'
        match = re.search(pattern, html, re.DOTALL)
        if match:
            try:
                data = json.loads(match.group(1))
                stock_codes = []
                for item in data:
                    if isinstance(item, list) and len(item) >= 2:
                        code = str(item[0])
                        name = str(item[1])
                        if len(code) == 6 and code.isdigit() and name:
                            stock_codes.append(f"{code} {name}")
                return stock_codes
            except:
                pass
        
        pattern2 = r'"code":"(\d{6})","name":"([^"]+)"'
        matches = re.findall(pattern2, html)
        stock_codes = [f"{m[0]} {m[1]}" for m in matches]
        return stock_codes if stock_codes else []
    
    except Exception as e:
        return []

def fetch_stocks_from_eastmoney_search(sector_name):
    if not HAS_DEPENDENCIES:
        return []
    
    session = get_session()
    
    try:
        import json
        
        url = f'https://search.eastmoney.com/cnsearch/bkSearch?keyword={sector_name}'
        response = safe_request(session, url)
        
        if not response:
            return []
        
        content = decode_response(response)
        
        try:
            data = json.loads(content)
        except:
            return []
        
        if not data.get('result'):
            return []
        
        for item in data['result']:
            if item.get('type') == 'bk' and item.get('name') == sector_name:
                bk_code = item.get('code', '')
                if bk_code:
                    return fetch_stocks_from_eastmoney(bk_code)
        
        return []
    
    except Exception as e:
        return []

def fetch_stocks_from_baidu(sector_name):
    if not HAS_DEPENDENCIES:
        return []
    
    session = get_session()
    
    try:
        url = f'https://gupiao.baidu.com/stock/search?q={sector_name}'
        response = safe_request(session, url)
        
        if not response:
            return []
        
        html = decode_response(response)
        soup = BeautifulSoup(html, 'html.parser')
        
        stock_codes = []
        for link in soup.find_all('a', href=True):
            href = link.get('href', '')
            match = re.search(r'/stock/(sh|sz)(\d{6})\.html', href)
            if match:
                code = match.group(2)
                name = link.get_text(strip=True)
                if code and name and len(code) == 6:
                    stock_codes.append(f"{code} {name}")
        
        return stock_codes[:30] if stock_codes else []
    
    except Exception as e:
        return []

def get_sector_stocks(sector_code, sector_name):
    stock_codes = []
    
    stock_codes = fetch_stocks_from_eastmoney(sector_code)
    if len(stock_codes) >= 5:
        return stock_codes
    
    stock_codes = fetch_stocks_from_eastmoney_search(sector_name)
    if len(stock_codes) >= 5:
        return stock_codes
    
    stock_codes = fetch_stocks_from_baidu(sector_name)
    if len(stock_codes) >= 5:
        return stock_codes
    
    stock_codes = fetch_stocks_from_10jqka(sector_code)
    if len(stock_codes) >= 5:
        return stock_codes
    
    stock_codes = fetch_stocks_from_sina(sector_code, sector_name)
    if len(stock_codes) >= 5:
        return stock_codes
    
    default_sectors = CONCEPT_SECTORS + INDUSTRY_SECTORS
    for ds in default_sectors:
        if ds['name'] == sector_name or sector_name in ds['name'] or ds['name'] in sector_name:
            return ds['stocks']
    
    return []

def get_default_sectors(sector_type, limit):
    if sector_type == 'industry':
        data = INDUSTRY_SECTORS
    else:
        data = CONCEPT_SECTORS
    
    if limit == 'full':
        return data
    return data[:int(limit)]

def fetch_from_eastmoney(sector_type, limit):
    if not HAS_DEPENDENCIES:
        return {"success": False, "data": []}
    
    import json
    
    errors = []
    
    try:
        # 创建新session，禁用代理
        session = requests.Session()
        session.trust_env = False  # 禁用环境变量中的代理设置
        
        session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Referer': 'https://www.eastmoney.com/',
            'Accept': 'application/json',
            'Accept-Language': 'zh-CN,zh;q=0.9'
        })
        
        # 使用用户提供的稳定API
        # 行业板块: fs=m:90+t:2
        # 概念板块: fs=m:90+t:3
        if sector_type == 'industry':
            url = 'http://push2.eastmoney.com/api/qt/clist/get?pn=1&pz=100&po=1&np=1&fields=f12,f14,f3,f2&fid=f3&fs=m:90+t:2'
        else:
            url = 'http://push2.eastmoney.com/api/qt/clist/get?pn=1&pz=100&po=1&np=1&fields=f12,f14,f3,f2&fid=f3&fs=m:90+t:3'
        
        response = session.get(url, timeout=10)
        
        if response.status_code != 200:
            errors.append(f"东方财富：HTTP错误 {response.status_code}")
            return {"success": False, "data": [], "errors": errors}
        
        content = decode_response(response)
        
        try:
            data = json.loads(content)
        except Exception as e:
            errors.append(f"东方财富：JSON解析失败 - {str(e)}")
            return {"success": False, "data": [], "errors": errors}
        
        # 检查API返回状态
        if not data or data.get('rc') != 0:
            api_code = data.get('rc', 'unknown') if data else 'empty'
            errors.append(f"东方财富：API返回错误码 {api_code}")
            return {"success": False, "data": [], "errors": errors}
        
        # 获取数据
        raw_data = data.get('data')
        if not raw_data:
            errors.append("东方财富：返回数据为空")
            return {"success": False, "data": [], "errors": errors}
        
        # 解析板块数据
        diff_data = raw_data if isinstance(raw_data, list) else raw_data.get('diff', [])
        
        if not diff_data or len(diff_data) == 0:
            errors.append("东方财富：板块列表为空")
            return {"success": False, "data": [], "errors": errors}
        
        sectors = []
        count = 0
        for item in diff_data:
            if count >= int(limit) and limit != 'full':
                break
            
            name = item.get('f14', '')
            change = item.get('f3', 0)
            price = item.get('f2', 0)
            
            if not name or len(name) < 2:
                continue
            
            sector_code = item.get('f12', '')
            stock_codes = []
            if sector_code:
                stock_codes = fetch_stocks_from_eastmoney(sector_code)
            
            sectors.append({
                "name": name,
                "change": round(change, 2) if change else 0,
                "price": round(price, 2) if price else 0,
                "stocks": stock_codes if stock_codes else ["000000 暂无数据"]
            })
            count += 1
        
        if len(sectors) > 0:
            return {"success": True, "data": sectors, "errors": errors}
        
        errors.append("东方财富：未找到板块数据")
        
    except requests.exceptions.ProxyError as e:
        errors.append(f"东方财富：代理错误 - {str(e)}")
    except requests.exceptions.ConnectionError as e:
        errors.append(f"东方财富：连接错误 - {str(e)}")
    except requests.exceptions.Timeout as e:
        errors.append(f"东方财富：请求超时 - {str(e)}")
    except Exception as e:
        errors.append(f"东方财富：未知错误 - {str(e)}")
    
    return {"success": False, "data": [], "errors": errors}

def fetch_from_sina(sector_type, limit):
    if not HAS_DEPENDENCIES:
        return {"success": False, "data": []}
    
    session = get_session()
    errors = []
    
    try:
        import json
        
        if sector_type == 'industry':
            url = 'https://money.finance.sina.com.cn/q/view/newFLJK.php?param=industry'
        else:
            url = 'https://money.finance.sina.com.cn/q/view/newFLJK.php?param=concept'
        
        response = safe_request(session, url)
        if not response:
            errors.append("新浪财经：请求失败（网络错误或超时）")
            return {"success": False, "data": [], "errors": errors}
        
        content = decode_response(response)
        
        content = content.strip()
        if content.startswith('var S_Finance_bankuai_concept = '):
            content = content[len('var S_Finance_bankuai_concept = '):]
            if content.endswith(';'):
                content = content[:-1]
        elif content.startswith('var S_Finance_bankuai_industry = '):
            content = content[len('var S_Finance_bankuai_industry = '):]
            if content.endswith(';'):
                content = content[:-1]
        
        try:
            data = json.loads(content)
        except Exception as e:
            errors.append(f"新浪财经：JSON解析失败 - {str(e)}")
            return {"success": False, "data": [], "errors": errors}
        
        if not data:
            errors.append("新浪财经：返回数据为空")
            return {"success": False, "data": [], "errors": errors}
        
        sectors = []
        count = 0
        
        for key, value in data.items():
            if count >= int(limit) and limit != 'full':
                break
            
            parts = value.split(',')
            if len(parts) >= 5:
                name = parts[1]
                change = float(parts[4])
                amount = float(parts[7]) / 100000000
                
                if not name or name.startswith('hangye_'):
                    continue
                
                sector_code = key.replace('gn_', '').replace('hangye_', '')
                stock_codes = []
                if sector_code:
                    stock_codes = get_sector_stocks(sector_code, name)
                
                sectors.append({
                    "name": name,
                    "change": round(change, 2),
                    "amount": round(amount, 2),
                    "stocks": stock_codes if stock_codes else ["000000 暂无数据"]
                })
                count += 1
        
        if len(sectors) > 0:
            return {"success": True, "data": sectors, "errors": errors}
        
    except Exception as e:
        errors.append(f"新浪财经：未知错误 - {str(e)}")
    
    return {"success": False, "data": [], "errors": errors}

def fetch_from_ths(sector_type, limit):
    if not HAS_DEPENDENCIES:
        return {"success": False, "data": []}
    
    session = get_session()
    errors = []
    
    try:
        import json
        
        if sector_type == 'industry':
            url = 'http://data.10jqka.com.cn/ifa/bkhy/hylist'
        else:
            url = 'http://data.10jqka.com.cn/ifa/bkgn/gnlist'
        
        response = safe_request(session, url)
        if not response:
            errors.append(f"同花顺：API请求失败 - {url}")
            return {"success": False, "data": [], "errors": errors}
        
        content = decode_response(response)
        
        try:
            data = json.loads(content)
        except Exception as e:
            errors.append(f"同花顺：JSON解析失败 - {str(e)}")
            return {"success": False, "data": [], "errors": errors}
        
        if not data.get('data'):
            errors.append("同花顺：返回数据为空")
            return {"success": False, "data": [], "errors": errors}
        
        sectors = []
        count = 0
        
        for item in data['data']:
            if count >= int(limit) and limit != 'full':
                break
            
            name = item.get('name', '')
            change = item.get('zdf', 0)
            amount = item.get('amount', 0) / 100000000 if item.get('amount') else 0
            sector_code = item.get('code', '')
            
            if not name or len(name) < 2:
                continue
            
            stock_codes = []
            if sector_code:
                stock_codes = get_sector_stocks(sector_code, name)
            
            sectors.append({
                "name": name,
                "change": round(change, 2) if change else 0,
                "amount": round(amount, 2) if amount else 0,
                "stocks": stock_codes if stock_codes else ["000000 暂无数据"]
            })
            count += 1
        
        if len(sectors) > 0:
            return {"success": True, "data": sectors, "errors": errors}
        
        errors.append("同花顺：未找到板块数据")
        
    except Exception as e:
        errors.append(f"同花顺：未知错误 - {str(e)}")
    
    return {"success": False, "data": [], "errors": errors}

def get_sector_data(sector_type, limit):
    sources_tried = []
    error_messages = []
    
    # 优先使用东方财富移动端API（最稳定）
    east_money_result = fetch_from_eastmoney(sector_type, limit)
    if east_money_result.get("errors"):
        error_messages.extend(east_money_result["errors"])
    
    if east_money_result["success"] and len(east_money_result["data"]) > 0:
        sectors = east_money_result["data"]
        default_data = get_default_sectors(sector_type, limit)
        
        for i, sector in enumerate(sectors):
            if sector["stocks"] == ["000000 暂无数据"] or len(sector["stocks"]) < 3:
                for default_sector in default_data:
                    if default_sector["name"] == sector["name"] or sector["name"] in default_sector["name"] or default_sector["name"] in sector["name"]:
                        sectors[i]["stocks"] = default_sector["stocks"]
                        error_messages.append(f"【东方财富】成分股补充 - {sector['name']}")
                        break
        
        return {"data": sectors, "source": "eastmoney", "status": "primary", "errors": error_messages}
    sources_tried.append("东方财富")
    error_messages.append(f"【东方财富】数据获取失败或数据质量不达标")
    
    # 备用：同花顺JSON API
    if sector_type == 'concept':
        ths_result = fetch_from_ths(sector_type, limit)
        if ths_result.get("errors"):
            error_messages.extend(ths_result["errors"])
        
        if ths_result["success"] and len(ths_result["data"]) > 0:
            valid_count = sum(1 for s in ths_result["data"] if s['change'] != 0)
            if valid_count > 0 or len(ths_result["data"]) > 3:
                sectors = ths_result["data"]
                default_data = get_default_sectors(sector_type, limit)
                
                for i, sector in enumerate(sectors):
                    if sector["stocks"] == ["000000 暂无数据"] or len(sector["stocks"]) < 3:
                        matched = False
                        for default_sector in default_data:
                            if (default_sector["name"] == sector["name"] or 
                                sector["name"] in default_sector["name"] or 
                                default_sector["name"] in sector["name"]):
                                sectors[i]["stocks"] = default_sector["stocks"]
                                error_messages.append(f"【同花顺】成分股补充 - {sector['name']}")
                                matched = True
                                break
                        
                        if not matched:
                            sectors[i]["stocks"] = default_data[0]["stocks"] if default_data else ["000000 暂无数据"]
                            error_messages.append(f"【同花顺】使用通用成分股 - {sector['name']}")
                
                return {"data": sectors, "source": "ths", "status": "backup", "errors": error_messages}
        sources_tried.append("同花顺")
        error_messages.append(f"【同花顺】数据获取失败或数据质量不达标")
    
    # 备用：新浪财经
    sina_result = fetch_from_sina(sector_type, limit)
    if sina_result.get("errors"):
        error_messages.extend(sina_result["errors"])
    
    if sina_result["success"] and len(sina_result["data"]) > 0:
        valid_count = sum(1 for s in sina_result["data"] if s['change'] != 0)
        if valid_count > 0:
            sectors = sina_result["data"]
            default_data = get_default_sectors(sector_type, limit)
            
            for i, sector in enumerate(sectors):
                if sector["stocks"] == ["000000 暂无数据"] or len(sector["stocks"]) < 3:
                    matched = False
                    for default_sector in default_data:
                        if (default_sector["name"] == sector["name"] or 
                            sector["name"] in default_sector["name"] or 
                            default_sector["name"] in sector["name"]):
                            sectors[i]["stocks"] = default_sector["stocks"]
                            error_messages.append(f"【新浪财经】成分股补充 - {sector['name']}")
                            matched = True
                            break
                    
                    if not matched:
                        sectors[i]["stocks"] = default_data[0]["stocks"] if default_data else ["000000 暂无数据"]
                        error_messages.append(f"【新浪财经】使用通用成分股 - {sector['name']}")
            
            return {"data": sectors, "source": "sina", "status": "backup", "errors": error_messages}
    sources_tried.append("新浪财经")
    error_messages.append(f"【新浪财经】数据获取失败或数据质量不达标")
    
    # 最终兜底：默认数据
    default_data = get_default_sectors(sector_type, limit)
    return {"data": default_data, "source": "default", "status": "fallback", "sources_tried": sources_tried, "errors": error_messages}

def parse_input(input_text):
    input_text = input_text.strip()
    
    if not input_text:
        return {"sector_type": "concept", "limit": 20}
    
    parts = input_text.split()
    
    if len(parts) == 1:
        if parts[0] == 'full':
            return {"sector_type": "concept", "limit": 'full'}
        elif parts[0] == '行业':
            return {"sector_type": "industry", "limit": 20}
        else:
            return {"sector_type": "concept", "limit": 20}
    
    elif len(parts) >= 2:
        sector_type = "industry" if parts[0] == '行业' else "concept"
        
        if parts[1] == 'full':
            return {"sector_type": sector_type, "limit": 'full'}
        
        try:
            limit = int(parts[1])
            return {"sector_type": sector_type, "limit": limit}
        except ValueError:
            return {"sector_type": sector_type, "limit": 20}
    
    return {"sector_type": "concept", "limit": 20}

def format_output(sectors, source="unknown", errors=None):
    source_map = {
        "eastmoney": "东方财富",
        "ths": "同花顺",
        "sina": "新浪财经",
        "default": "默认数据"
    }
    source_name = source_map.get(source, source)
    
    output = []
    output.append(f"数据来源：{source_name}")
    
    if errors and len(errors) > 0:
        output.append("")
        output.append("=" * 60)
        output.append("数据源尝试记录：")
        output.append("=" * 60)
        
        east_errors = [e for e in errors if "东方财富" in e]
        ths_errors = [e for e in errors if "同花顺" in e]
        sina_errors = [e for e in errors if "新浪财经" in e]
        qq_errors = [e for e in errors if "腾讯财经" in e]
        
        if east_errors:
            output.append("【东方财富】")
            for e in east_errors:
                output.append(f"  - {e}")
        
        if ths_errors:
            output.append("【同花顺】")
            for e in ths_errors:
                output.append(f"  - {e}")
        
        if sina_errors:
            output.append("【新浪财经】")
            for e in sina_errors:
                output.append(f"  - {e}")
        
        if qq_errors:
            output.append("【腾讯财经】")
            for e in qq_errors:
                output.append(f"  - {e}")
        
        output.append("=" * 60)
        output.append("")
    
    for idx, sector in enumerate(sectors, 1):
        output.append(f"{idx} {sector['name']} 涨跌幅：{sector['change']}% 成交额：{sector['amount']}亿")
        
        if sector["stocks"] and sector["stocks"][0] != "000000 暂无数据":
            stocks_str = " ".join(sector["stocks"])
            output.append(f"   成分股：{stocks_str}")
        else:
            output.append(f"   成分股：暂无数据")
        output.append("")
    
    return "\n".join(output)

def main():
    if len(sys.argv) > 1:
        input_text = sys.argv[1]
    else:
        input_text = ""
    
    params = parse_input(input_text)
    result = get_sector_data(params["sector_type"], params["limit"])
    output = format_output(result["data"], result["source"], result.get("errors"))
    
    try:
        print(output)
    except UnicodeEncodeError:
        print(output.encode('utf-8').decode('utf-8'))

if __name__ == "__main__":
    main()