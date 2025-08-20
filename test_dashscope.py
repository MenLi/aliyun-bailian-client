#!/usr/bin/env python3
"""
测试DashScope SDK的百炼服务调用
"""

from dashscope_client import DashScopeClient

def test_dashscope_basic():
    """测试DashScope基本功能"""
    print("🚀 测试DashScope SDK基本功能")
    print("=" * 50)
    
    # 创建客户端
    client = DashScopeClient()
    
    # 测试连接
    print("\n1️⃣ 测试连接...")
    if client.test_connection():
        print("✅ 连接测试成功")
    else:
        print("❌ 连接测试失败")
        return
    
    # 测试获取模型列表
    print("\n2️⃣ 测试获取模型列表...")
    models = client.list_models()
    if models:
        print("✅ 获取模型列表成功")
    else:
        print("❌ 获取模型列表失败")
    
    # 测试聊天推理
    print("\n3️⃣ 测试聊天推理...")
    messages = [
        {'role': 'user', 'content': '你好，请介绍一下你自己'}
    ]
    chat_result = client.chat_completion(messages)
    if chat_result.get('success'):
        print("✅ 聊天推理成功")
    else:
        print("❌ 聊天推理失败")
    
    # 测试文本推理
    print("\n4️⃣ 测试文本推理...")
    prompt = "写一首关于春天的诗"
    text_result = client.text_completion(prompt)
    if text_result.get('success'):
        print("✅ 文本推理成功")
    else:
        print("❌ 文本推理失败")

def test_different_models():
    """测试不同的模型"""
    print("\n🔍 测试不同的模型...")
    print("=" * 50)
    
    client = DashScopeClient()
    
    models_to_test = ['qwen-turbo', 'qwen-plus', 'qwen-max']
    
    for model in models_to_test:
        print(f"\n测试模型: {model}")
        messages = [{'role': 'user', 'content': f'请用一句话介绍{model}模型'}]
        
        result = client.chat_completion(messages, model_name=model)
        if result.get('success'):
            print(f"✅ {model} 测试成功")
        else:
            print(f"❌ {model} 测试失败")

def test_parameter_tuning():
    """测试参数调优"""
    print("\n🔧 测试参数调优...")
    print("=" * 50)
    
    client = DashScopeClient()
    
    # 测试不同的温度参数
    temperatures = [0.1, 0.5, 0.9]
    
    for temp in temperatures:
        print(f"\n测试温度参数: {temp}")
        messages = [{'role': 'user', 'content': '写一个创意故事'}]
        
        result = client.chat_completion(
            messages, 
            temperature=temp,
            max_tokens=100
        )
        
        if result.get('success'):
            print(f"✅ 温度 {temp} 测试成功")
        else:
            print(f"❌ 温度 {temp} 测试失败")

def main():
    """主函数"""
    print("🤖 DashScope SDK测试工具")
    print("=" * 60)
    
    # 基本功能测试
    test_dashscope_basic()
    
    # 不同模型测试
    test_different_models()
    
    # 参数调优测试
    test_parameter_tuning()
    
    print("\n📋 测试完成")
    print("如果测试失败，请检查:")
    print("1. 百炼服务是否已开通")
    print("2. API Key是否正确")
    print("3. 网络连接是否正常")
    print("4. DashScope SDK是否正确安装")

if __name__ == "__main__":
    main()
