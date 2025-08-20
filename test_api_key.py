#!/usr/bin/env python3
"""
测试百炼服务API Key
"""

from bailian_api_client import BailianAPIClient

def test_api_key_connection():
    """测试API Key连接"""
    print("🚀 测试百炼服务API Key连接")
    print("=" * 50)
    
    try:
        client = BailianAPIClient()
        
        # 测试连接
        if client.test_connection():
            print("\n🔍 测试获取模型列表...")
            models = client.list_models()
            print(f"模型列表: {models}")
            
            print("\n🔍 测试聊天完成...")
            messages = [{'role': 'user', 'content': '你好，请介绍一下你自己'}]
            response = client.chat_completion(messages, model_name='qwen-turbo')
            print(f"聊天响应: {response}")
            
            print("\n🔍 测试文本完成...")
            text_response = client.text_completion('写一首关于春天的诗', model_name='qwen-turbo')
            print(f"文本响应: {text_response}")
            
        else:
            print("❌ 连接测试失败")
            
    except Exception as e:
        print(f"❌ 测试异常: {e}")

def test_different_endpoints():
    """测试不同的端点"""
    print("\n🔍 测试不同的端点...")
    
    endpoints = [
        'https://bailian.aliyuncs.com',
        'https://bailian.cn-hangzhou.aliyuncs.com',
        'https://bailian.cn-beijing.aliyuncs.com'
    ]
    
    for endpoint in endpoints:
        print(f"\n测试端点: {endpoint}")
        try:
            # 临时修改端点进行测试
            client = BailianAPIClient()
            client.endpoint = endpoint
            
            if client.test_connection():
                print(f"✅ 端点 {endpoint} 可用")
            else:
                print(f"❌ 端点 {endpoint} 不可用")
        except Exception as e:
            print(f"❌ 测试端点 {endpoint} 失败: {e}")

if __name__ == "__main__":
    test_api_key_connection()
    test_different_endpoints()
    
    print("\n📋 测试完成")
    print("如果仍然失败，请检查:")
    print("1. 是否已开通百炼服务")
    print("2. API Key是否正确")
    print("3. 是否有相应的访问权限")
    print("4. 是否需要使用特定的区域端点")
