#!/usr/bin/env python3
"""
简化的百炼平台API测试
"""

import requests
import json
from config import Config

def test_simple_api():
    """测试简单的API调用"""
    print("🔍 测试简单API调用...")
    
    # 方法1: 不带签名的简单调用
    try:
        response = requests.get(Config.BAILIAN_ENDPOINT)
        print(f"方法1 - 无参数: 状态码 {response.status_code}")
        print(f"响应: {response.text[:200]}...")
    except Exception as e:
        print(f"方法1失败: {e}")
    
    print("-" * 50)
    
    # 方法2: 带基本参数的调用
    try:
        params = {
            'Action': 'ListModels',
            'Format': 'JSON',
            'Version': Config.BAILIAN_API_VERSION,
            'AccessKeyId': Config.ACCESS_KEY_ID
        }
        response = requests.get(Config.BAILIAN_ENDPOINT, params=params)
        print(f"方法2 - 基本参数: 状态码 {response.status_code}")
        print(f"响应: {response.text}")
    except Exception as e:
        print(f"方法2失败: {e}")
    
    print("-" * 50)
    
    # 方法3: 尝试不同的端点
    endpoints = [
        'https://bailian.aliyuncs.com',
        'https://bailian.cn-hangzhou.aliyuncs.com',
        'https://bailian.cn-beijing.aliyuncs.com',
        'https://bailian.cn-shanghai.aliyuncs.com'
    ]
    
    for endpoint in endpoints:
        try:
            print(f"测试端点: {endpoint}")
            response = requests.get(endpoint, timeout=10)
            print(f"状态码: {response.status_code}")
            if response.status_code == 200:
                print(f"响应: {response.text[:100]}...")
            print()
        except Exception as e:
            print(f"失败: {e}")
            print()

def test_credentials():
    """测试凭证信息"""
    print("🔑 测试凭证信息...")
    print(f"AccessKey ID: {Config.ACCESS_KEY_ID[:10]}...")
    print(f"AccessKey Secret: {Config.ACCESS_KEY_SECRET[:10]}...")
    print(f"端点: {Config.BAILIAN_ENDPOINT}")
    print(f"API版本: {Config.BAILIAN_API_VERSION}")
    print()

if __name__ == "__main__":
    test_credentials()
    test_simple_api()
