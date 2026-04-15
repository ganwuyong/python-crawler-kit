#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
新闻网站爬虫
爬取新闻标题、链接、来源、时间

用法: python news_crawler.py
"""

import requests
from bs4 import BeautifulSoup
import json
import time
import os

def get_headers():
    return {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
    }

def crawl_tencent_news():
    """爬取腾讯新闻"""
    url = "https://news.qq.com/"
    print(f"正在抓取: {url}")

    try:
        response = requests.get(url, headers=get_headers(), timeout=10)
        response.encoding = 'utf-8'
        soup = BeautifulSoup(response.text, "html.parser")

        news_list = []

        # 腾讯新闻的标题在多种标签里
        selectors = [
            "a.news_title",
            "a[class*='title']",
            "a[class*='news']",
            ".news-title a",
            "h3 a",
        ]

        for selector in selectors:
            for a in soup.select(selector)[:30]:
                title = a.get_text(strip=True)
                link = a.get("href", "")

                # 过滤非新闻链接
                if title and len(title) > 5 and not title.startswith("http"):
                    if link and not link.startswith("http"):
                        link = "https://news.qq.com" + link

                    if link:
                        news_list.append({
                            "title": title,
                            "link": link,
                            "source": "腾讯新闻"
                        })

        # 去重
        seen = set()
        unique_news = []
        for n in news_list:
            if n["title"] not in seen:
                seen.add(n["title"])
                unique_news.append(n)

        return unique_news

    except Exception as e:
        print(f"抓取失败: {e}")
        return []

def crawl_163_news():
    """爬取网易新闻"""
    url = "https://news.163.com/"
    print(f"正在抓取: {url}")

    try:
        response = requests.get(url, headers=get_headers(), timeout=10)
        response.encoding = 'utf-8'
        soup = BeautifulSoup(response.text, "html.parser")

        news_list = []

        for a in soup.select("a.news-title")[:20]:
            title = a.get_text(strip=True)
            link = a.get("href", "")

            if title and len(title) > 5:
                news_list.append({
                    "title": title,
                    "link": link,
                    "source": "网易新闻"
                })

        return news_list

    except Exception as e:
        print(f"抓取失败: {e}")
        return []

def save_results(news_list, filename="output/news.json"):
    """保存结果"""
    os.makedirs("output", exist_ok=True)

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(news_list, f, ensure_ascii=False, indent=2)

    print(f"已保存 {len(news_list)} 条新闻到 {filename}")

def main():
    print("=" * 50)
    print("新闻爬虫")
    print("=" * 50)

    all_news = []

    # 爬取多个新闻源
    tencent_news = crawl_tencent_news()
    all_news.extend(tencent_news)
    print(f"腾讯新闻: {len(tencent_news)} 条\n")

    time.sleep(1)

    # 163_news = crawl_163_news()
    # all_news.extend(163_news)
    # print(f"网易新闻: {len(163_news)} 条\n")

    if all_news:
        save_results(all_news)

        print("最新新闻:")
        print("-" * 50)
        for i, n in enumerate(all_news[:10], 1):
            print(f"{i}. [{n['source']}] {n['title']}")
    else:
        print("未找到任何新闻")

if __name__ == "__main__":
    main()
