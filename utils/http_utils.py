#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
HTTP 请求工具
封装常用的请求功能，处理代理、超时、重试等
"""

import requests
import time
import random

# 常用 User-Agent 列表
USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:121.0) Gecko/20100101 Firefox/121.0",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.2 Safari/605.1.15",
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
]

# 免费代理 IP（示例，实际使用时请购买付费代理）
FREE_PROXIES = [
    # {"http": "http://1.2.3.4:8080", "https": "https://1.2.3.4:8080"},
]

class HTTPHelper:
    """HTTP 请求辅助类"""

    def __init__(self, use_proxy=False, timeout=10, retry=3):
        self.timeout = timeout
        self.retry = retry
        self.use_proxy = use_proxy
        self.session = requests.Session()

    def get_headers(self):
        """获取随机 headers"""
        return {
            "User-Agent": random.choice(USER_AGENTS),
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
        }

    def get_proxy(self):
        """获取随机代理"""
        if self.use_proxy and FREE_PROXIES:
            return random.choice(FREE_PROXIES)
        return None

    def get(self, url, **kwargs):
        """
        发送 GET 请求，带重试机制

        参数:
            url: 请求 URL
            **kwargs: 其他 requests.get 参数

        返回:
            Response 对象或 None
        """
        proxies = self.get_proxy() if self.use_proxy else None

        for attempt in range(self.retry):
            try:
                response = self.session.get(
                    url,
                    headers=self.get_headers(),
                    timeout=self.timeout,
                    proxies=proxies,
                    **kwargs
                )
                return response
            except requests.RequestException as e:
                print(f"请求失败 (尝试 {attempt + 1}/{self.retry}): {e}")
                if attempt < self.retry - 1:
                    time.sleep(random.uniform(1, 3))
                else:
                    return None

        return None

    def post(self, url, data=None, json=None, **kwargs):
        """发送 POST 请求"""
        proxies = self.get_proxy() if self.use_proxy else None

        try:
            return self.session.post(
                url,
                headers=self.get_headers(),
                data=data,
                json=json,
                timeout=self.timeout,
                proxies=proxies,
                **kwargs
            )
        except requests.RequestException as e:
            print(f"POST 请求失败: {e}")
            return None

def simple_get(url, encoding=None):
    """
    简单的 GET 请求

    参数:
        url: 请求 URL
        encoding: 响应编码，如 'utf-8' 或 'gbk'

    返回:
        (状态码, 内容) 或 (状态码, None)
    """
    try:
        response = requests.get(
            url,
            headers={"User-Agent": random.choice(USER_AGENTS)},
            timeout=10
        )
        if encoding:
            response.encoding = encoding
        return response.status_code, response.text
    except requests.RequestException as e:
        print(f"请求失败: {e}")
        return None, None
