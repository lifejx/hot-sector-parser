# 热门板块获取器 (Hot Sector Parser)

[![GitHub Stars](https://img.shields.io/github/stars/lifejx/hot-sector-parser.svg)](https://github.com/lifejx/hot-sector-parser/stargazers)
[![GitHub Issues](https://img.shields.io/github/issues/lifejx/hot-sector-parser.svg)](https://github.com/lifejx/hot-sector-parser/issues)
[![License](https://img.shields.io/github/license/lifejx/hot-sector-parser.svg)](https://github.com/lifejx/hot-sector-parser/blob/main/LICENSE)

一个用于获取A股热门板块数据的Python工具，支持实时获取概念板块和行业板块的最新行情数据，以及每个板块下的所有成分股信息。

## ✨ 功能特性

- 📊 **实时板块数据**：获取A股市场最热门的概念板块和行业板块
- 📈 **完整成分股列表**：获取每个板块下的所有成分股（股票代码+名称）
- 🛡️ **多数据源降级**：东方财富 → 同花顺 → 新浪财经 → 默认数据
- 🔄 **防封策略**：User-Agent轮换、请求间隔控制、编码自动识别
- 📦 **简单易用**：提供简洁的API接口，开箱即用

## 📦 安装

```bash
# 克隆仓库
git clone https://github.com/lifejx/hot-sector-parser.git
cd hot-sector-parser

# 安装依赖
pip install -r requirements.txt
```

## 🚀 快速开始

```python
from sector_parser import get_sector_data

# 获取概念板块（前5个）
result = get_sector_data("concept", 5)
print(result)

# 获取行业板块（前10个）
result = get_sector_data("industry", 10)
print(result)
```

## 📖 API 文档

### `get_sector_data(sector_type, limit=20)`

获取热门板块数据

**参数**：
- `sector_type` (str): 板块类型
  - `"concept"` - 概念板块
  - `"industry"` - 行业板块
- `limit` (int/str): 返回数量，默认为20，`"full"`表示全部

**返回值**：

```python
{
    "data": [
        {
            "name": "板块名称",
            "change": 3.5,          # 涨跌幅百分比
            "price": 1250.5,        # 最新价格
            "stocks": [             # 成分股列表
                "600536 中国软件",
                "002230 科大讯飞",
                ...
            ]
        }
    ],
    "source": "eastmoney",           # 数据源名称
    "status": "primary",             # 状态: primary/backup/default
    "errors": []                     # 错误信息列表
}
```

## 📊 数据源

| 优先级 | 数据源 | 接口类型 | 稳定性 |
|--------|--------|----------|--------|
| 1 | 东方财富 | JSON API | ⭐⭐⭐⭐⭐ |
| 2 | 同花顺 | HTML解析 | ⭐⭐⭐⭐ |
| 3 | 新浪财经 | HTML解析 | ⭐⭐⭐ |
| 4 | 默认数据 | 内置数据 | ⭐⭐⭐⭐⭐ |

## 🛡️ 防封策略

- **User-Agent轮换**：模拟多种浏览器请求
- **请求间隔**：随机延迟300-500ms
- **编码处理**：UTF-8/GBK自动识别
- **数据源降级**：自动切换到备用数据源

## 📁 项目结构

```
hot-sector-parser/
├── sector_parser.py    # 核心解析模块
├── SKILL.md            # Skill描述文档
├── SKILL_FUNCTIONS.md  # 功能说明
├── SKILL_PROMPT.md     # 提示词文件
├── requirements.txt    # 依赖列表
└── README.md           # 项目说明
```

## 📋 依赖

| 依赖 | 版本 | 说明 |
|------|------|------|
| requests | >=2.20.0 | HTTP请求 |
| beautifulsoup4 | >=4.9.0 | HTML解析 |

## 🤝 贡献

欢迎提交Issue和Pull Request！

1. Fork项目
2. 创建功能分支 `git checkout -b feature/AmazingFeature`
3. 提交更改 `git commit -m 'Add some AmazingFeature'`
4. 推送到分支 `git push origin feature/AmazingFeature`
5. 创建Pull Request

## 📄 许可证

MIT License - 详见 [LICENSE](LICENSE)

## 📧 联系方式

如有问题或建议，欢迎通过以下方式联系：

- GitHub Issues: [https://github.com/lifejx/hot-sector-parser/issues](https://github.com/lifejx/hot-sector-parser/issues)

---

**注意**：本工具仅用于学习和研究目的，请遵守相关网站的使用条款和robots.txt协议。
