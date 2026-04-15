# Python Crawler Kit

实用的 Python 爬虫工具箱，包含多种常见爬虫模板。

## 功能

- GitHub 仓库数据爬取
- 新闻网站爬取
- 电商商品数据爬取
- 代理 IP 验证
- 简单反爬虫处理

## 安装

```bash
pip install requests beautifulsoup4 pandas openpyxl
```

## 快速开始

```bash
# 爬取 GitHub 热门仓库
python examples/github_repos.py

# 爬取新闻
python examples/news_crawler.py

# 导出数据为 Excel
python examples/export_excel.py
```

## 目录结构

```
python-crawler-kit/
├── examples/              # 示例代码
│   ├── github_repos.py    # GitHub 仓库爬虫
│   ├── news_crawler.py    # 新闻网站爬虫
│   └── export_excel.py    # 数据导出 Excel
├── utils/                 # 工具函数
│   ├── http_utils.py      # HTTP 请求封装
│   └── parse_utils.py     # 解析工具
├── requirements.txt       # 依赖
└── README.md
```

## 示例输出

### GitHub 仓库

```json
[
  {
    "name": "donnemartin/system-design-primer",
    "description": "Learn how to design large-scale systems",
    "stars": "Star343k"
  }
]
```

### 新闻数据

```json
[
  {
    "title": "新闻标题",
    "link": "https://example.com/news/123"
  }
]
```

## 常见问题

**Q: 爬虫被封了怎么办？**
A: 使用代理 IP，降低请求频率，设置合理的 User-Agent。

**Q: 数据乱码怎么办？**
A: 尝试指定编码：response.encoding = 'utf-8' 或 'gbk'

**Q: 需要登录怎么办？**
A: 使用 Selenium 处理登录后的页面。

## 许可证

MIT License
