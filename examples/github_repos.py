#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
GitHub 仓库爬虫
爬取指定话题下的热门仓库

用法: python github_repos.py [topic]
示例: python github_repos.py python
      python github_repos.py unity
"""

import requests
from bs4 import BeautifulSoup
import json
import sys
import time
import os

def get_headers():
    return {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
        "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
    }

def crawl_github_topics(topic="python", max_pages=2):
    """
    爬取 GitHub 上某个话题下的热门仓库

    参数:
        topic: 话题名称
        max_pages: 最多爬取页数

    返回:
        list: 仓库列表 [{name, description, stars, url}]
    """
    all_repos = []

    for page in range(1, max_pages + 1):
        url = f"https://github.com/topics/{topic}?page={page}"
        print(f"[{page}/{max_pages}] 正在抓取: {url}")

        try:
            response = requests.get(url, headers=get_headers(), timeout=10)
            if response.status_code != 200:
                print(f"  请求失败，状态码: {response.status_code}")
                continue

            soup = BeautifulSoup(response.text, "html.parser")
            repo_cards = soup.select("article.border")

            if not repo_cards:
                print(f"  未找到仓库，可能已到最后一页")
                break

            for card in repo_cards:
                try:
                    # 仓库名
                    h3 = card.select_one("h3")
                    if not h3:
                        continue
                    repo_name = h3.get_text(strip=True)

                    # 获取仓库链接
                    link_tag = h3.select_one("a")
                    repo_url = f"https://github.com{link_tag['href']}" if link_tag else ""

                    # 描述
                    p = card.select_one("p")
                    desc = p.get_text(strip=True) if p else ""

                    # Star 数
                    stars = ""
                    for a in card.select("a"):
                        text = a.get_text(strip=True)
                        if "star" in text.lower():
                            stars = text.replace(",", "").strip()
                            break

                    all_repos.append({
                        "name": repo_name,
                        "description": desc,
                        "stars": stars,
                        "url": repo_url
                    })
                except Exception as e:
                    print(f"  解析卡片错误: {e}")
                    continue

            # 避免请求过快
            time.sleep(1)

        except requests.RequestException as e:
            print(f"  请求异常: {e}")
            continue

    return all_repos

def save_results(repos, topic):
    """保存结果到 JSON 文件"""
    os.makedirs("output", exist_ok=True)
    filename = f"output/github_{topic}_repos.json"

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(repos, f, ensure_ascii=False, indent=2)

    print(f"\n已保存 {len(repos)} 个仓库到 {filename}")
    return filename

def main():
    topic = sys.argv[1] if len(sys.argv) > 1 else "python"
    max_pages = int(sys.argv[2]) if len(sys.argv) > 2 else 2

    print("=" * 50)
    print(f"GitHub 仓库爬虫 - 话题: {topic}")
    print("=" * 50)

    repos = crawl_github_topics(topic, max_pages)

    if repos:
        save_results(repos, topic)

        print(f"\n前 10 个仓库:")
        print("-" * 50)
        for i, r in enumerate(repos[:10], 1):
            print(f"{i}. {r['name']}")
            print(f"   Stars: {r['stars']}")
            print(f"   {r['description'][:60]}...")
            print()
    else:
        print("未找到任何仓库")

if __name__ == "__main__":
    main()
