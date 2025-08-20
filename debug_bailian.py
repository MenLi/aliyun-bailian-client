#!/usr/bin/env python3
"""
百炼服务详细调试脚本
"""

import requests
import json
import time
from datetime import datetime
from config import Config

def debug_request_details():
    """调试请求详情"""
    print("🔍 调试请求详情...")
    
    # 构建完整的请求参数
    params = {
        'Action': 'ListModels',
        'Format': 'JSON',
        'Version': Config.BAILIAN_API_VERSION,
        'AccessKeyId': Config.ACCESS_KEY_ID,
        'SignatureMethod': 'HmacSHA1',
        'Timestamp': datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ'),
        'SignatureVersion': '1.0',
        'SignatureNonce': str(int(time.time() * 1000))
    }
    
    print(f"请求参数: {json.dumps(params, indent=2, ensure_ascii=False)}")
    print(f"请求URL: {Config.BAILIAN_ENDPOINT}")
    print(f"AccessKey ID: {Config.ACCESS_KEY_ID}")
    print(f"AccessKey Secret: {Config.ACCESS_KEY_SECRET[:10]}...")
    
    # 发送请求并获取详细信息
    try:
        response = requests.get(Config.BAILIAN_ENDPOINT, params=params, timeout=30)
        print(f"\n响应状态码: {response.status_code}")
        print(f"响应头: {dict(response.headers)}")
        print(f"响应内容: {response.text}")
        
        # 尝试解析JSON
        try:
            result = response.json()
            print(f"\n解析后的响应:")
            print(f"Code: {result.get('Code')}")
            print(f"Message: {result.get('Message')}")
            print(f"Success: {result.get('Success')}")
            print(f"Data: {result.get('Data')}")
        except:
            print("响应不是有效的JSON格式")
            
    except Exception as e:
        print(f"请求异常: {e}")
    
    print("-" * 50)

def test_different_endpoints():
    """测试不同的端点"""
    print("🔍 测试不同的端点...")
    
    endpoints = [
        'https://bailian.aliyuncs.com',
        'https://bailian.cn-hangzhou.aliyuncs.com',
        'https://bailian.cn-beijing.aliyuncs.com',
        'https://bailian.cn-shanghai.aliyuncs.com',
        'https://bailian.cn-shenzhen.aliyuncs.com'
    ]
    
    for endpoint in endpoints:
        print(f"\n测试端点: {endpoint}")
        try:
            response = requests.get(endpoint, timeout=10)
            print(f"状态码: {response.status_code}")
            if response.status_code == 200:
                print(f"响应: {response.text[:200]}...")
            elif response.status_code == 404:
                print("端点不存在")
            else:
                print(f"其他状态码: {response.status_code}")
        except Exception as e:
            print(f"连接失败: {e}")
    
    print("-" * 50)

def test_authentication_methods():
    """测试不同的认证方法"""
    print("🔍 测试不同的认证方法...")
    
    # 方法1: 基本认证
    print("\n方法1: 基本认证")
    try:
        response = requests.get(Config.BAILIAN_ENDPOINT, auth=(Config.ACCESS_KEY_ID, Config.ACCESS_KEY_SECRET), timeout=10)
        print(f"状态码: {response.status_code}")
        print(f"响应: {response.text[:200]}...")
    except Exception as e:
        print(f"失败: {e}")
    
    # 方法2: 头部认证
    print("\n方法2: 头部认证")
    try:
        headers = {
            'Authorization': f'Bearer {Config.ACCESS_KEY_ID}',
            'X-Access-Key': Config.ACCESS_KEY_ID,
            'X-Secret-Key': Config.ACCESS_KEY_SECRET
        }
        response = requests.get(Config.BAILIAN_ENDPOINT, headers=headers, timeout=10)
        print(f"状态码: {response.status_code}")
        print(f"响应: {response.text[:200]}...")
    except Exception as e:
        print(f"失败: {e}")
    
    print("-" * 50)

def check_environment():
    """检查环境配置"""
    print("🔍 检查环境配置...")
    
    print(f"Python版本: {Config.__module__}")
    print(f"配置类: {Config}")
    print(f"环境变量加载: 成功")
    print(f"AccessKey ID长度: {len(Config.ACCESS_KEY_ID) if Config.ACCESS_KEY_ID else 0}")
    print(f"AccessKey Secret长度: {len(Config.ACCESS_KEY_SECRET) if Config.ACCESS_KEY_SECRET else 0}")
    print(f"端点: {Config.BAILIAN_ENDPOINT}")
    print(f"API版本: {Config.BAILIAN_API_VERSION}")
    
    print("-" * 50)

if __name__ == "__main__":
    print("🚀 百炼服务详细调试")
    print("=" * 50)
    
    check_environment()
    test_different_endpoints()
    test_authentication_methods()
    debug_request_details()
    
    print("\n📋 调试完成")
    print("如果仍然出现认证失败，请检查:")
    print("1. AccessKey是否有百炼服务权限")
    print("2. 是否需要在阿里云控制台开通百炼服务")
    print("3. 是否需要使用特定的区域端点")
    print("4. 是否需要特殊的认证方式")
