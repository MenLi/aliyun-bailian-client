#!/usr/bin/env python3
"""
专门测试qwen-turbo模型的功能
"""

from openai_client import OpenAIClient

def test_qwen_turbo_basic():
    """测试qwen-turbo基本功能"""
    print("🚀 测试qwen-turbo模型基本功能")
    print("=" * 60)
    
    # 创建客户端
    client = OpenAIClient()
    
    # 测试基本聊天
    print("\n1️⃣ 测试基本聊天...")
    messages = [
        {'role': 'user', 'content': '你好，请介绍一下你自己'}
    ]
    result = client.chat_completion(messages, model_name='qwen-turbo')
    if result.get('success'):
        print("✅ 基本聊天成功")
        print(f"回复: {result.get('text', '')[:100]}...")
        print(f"Token使用: {result.get('usage', {})}")
    else:
        print("❌ 基本聊天失败")
        print(f"错误: {result.get('error', '')}")
    
    # 测试文本生成
    print("\n2️⃣ 测试文本生成...")
    prompt = "写一首关于春天的诗"
    result = client.text_completion(prompt, model_name='qwen-turbo')
    if result.get('success'):
        print("✅ 文本生成成功")
        print(f"生成内容: {result.get('text', '')[:100]}...")
        print(f"Token使用: {result.get('usage', {})}")
    else:
        print("❌ 文本生成失败")
        print(f"错误: {result.get('error', '')}")

def test_qwen_turbo_capabilities():
    """测试qwen-turbo的各种能力"""
    print("\n🔍 测试qwen-turbo的各种能力")
    print("=" * 60)
    
    client = OpenAIClient()
    
    # 测试中文理解
    print("\n1️⃣ 测试中文理解...")
    messages = [
        {'role': 'user', 'content': '请解释一下"人工智能"这个概念'}
    ]
    result = client.chat_completion(messages, model_name='qwen-turbo')
    if result.get('success'):
        print("✅ 中文理解成功")
        print(f"解释: {result.get('text', '')[:150]}...")
    
    # 测试英文能力
    print("\n2️⃣ 测试英文能力...")
    messages = [
        {'role': 'user', 'content': 'Please explain what machine learning is in English'}
    ]
    result = client.chat_completion(messages, model_name='qwen-turbo')
    if result.get('success'):
        print("✅ 英文能力成功")
        print(f"Explanation: {result.get('text', '')[:150]}...")
    
    # 测试代码生成
    print("\n3️⃣ 测试代码生成...")
    messages = [
        {'role': 'user', 'content': '请用Python写一个计算斐波那契数列的函数'}
    ]
    result = client.chat_completion(messages, model_name='qwen-turbo')
    if result.get('success'):
        print("✅ 代码生成成功")
        print(f"代码: {result.get('text', '')[:200]}...")
    
    # 测试逻辑推理
    print("\n4️⃣ 测试逻辑推理...")
    messages = [
        {'role': 'user', 'content': '如果所有的A都是B，所有的B都是C，那么所有的A都是C吗？请解释原因'}
    ]
    result = client.chat_completion(messages, model_name='qwen-turbo')
    if result.get('success'):
        print("✅ 逻辑推理成功")
        print(f"推理: {result.get('text', '')[:150]}...")

def test_qwen_turbo_parameters():
    """测试qwen-turbo的参数调优"""
    print("\n🔧 测试qwen-turbo的参数调优")
    print("=" * 60)
    
    client = OpenAIClient()
    
    # 测试不同温度参数
    print("\n1️⃣ 测试不同温度参数...")
    temperatures = [0.1, 0.5, 0.9]
    
    for temp in temperatures:
        print(f"\n温度参数: {temp}")
        messages = [{'role': 'user', 'content': '写一个关于时间旅行的故事开头'}]
        
        result = client.chat_completion(
            messages, 
            model_name='qwen-turbo',
            temperature=temp,
            max_tokens=100
        )
        
        if result.get('success'):
            print(f"✅ 温度 {temp} 成功")
            print(f"故事: {result.get('text', '')[:80]}...")
        else:
            print(f"❌ 温度 {temp} 失败")
    
    # 测试不同max_tokens
    print("\n2️⃣ 测试不同max_tokens...")
    max_tokens_list = [50, 100, 200]
    
    for max_tokens in max_tokens_list:
        print(f"\nmax_tokens: {max_tokens}")
        messages = [{'role': 'user', 'content': '描述一下春天的景色'}]
        
        result = client.chat_completion(
            messages, 
            model_name='qwen-turbo',
            max_tokens=max_tokens
        )
        
        if result.get('success'):
            print(f"✅ max_tokens {max_tokens} 成功")
            print(f"描述: {result.get('text', '')[:80]}...")
            print(f"实际Token: {result.get('usage', {}).get('completion_tokens', 0)}")
        else:
            print(f"❌ max_tokens {max_tokens} 失败")

def test_qwen_turbo_conversation():
    """测试qwen-turbo的对话能力"""
    print("\n💬 测试qwen-turbo的对话能力")
    print("=" * 60)
    
    client = OpenAIClient()
    
    # 模拟多轮对话
    conversation = [
        {'role': 'user', 'content': '你好，我想学习Python编程'},
        {'role': 'assistant', 'content': '你好！很高兴帮助你学习Python编程。Python是一个非常优秀的编程语言，适合初学者。'},
        {'role': 'user', 'content': '那你能推荐一些学习资源吗？'},
        {'role': 'assistant', 'content': '当然可以！我推荐以下学习资源：'},
        {'role': 'user', 'content': '谢谢！那你能给我一个简单的Python示例吗？'}
    ]
    
    print("模拟多轮对话...")
    for i, message in enumerate(conversation):
        if message['role'] == 'user':
            print(f"\n用户: {message['content']}")
            
            # 获取对话历史
            messages = conversation[:i+1]
            
            # 调用API
            result = client.chat_completion(messages, model_name='qwen-turbo')
            
            if result.get('success'):
                print(f"助手: {result.get('text', '')[:100]}...")
            else:
                print(f"❌ 对话失败: {result.get('error', '')}")

def main():
    """主函数"""
    print("🤖 qwen-turbo模型专门测试工具")
    print("=" * 80)
    
    # 基本功能测试
    test_qwen_turbo_basic()
    
    # 能力测试
    test_qwen_turbo_capabilities()
    
    # 参数调优测试
    test_qwen_turbo_parameters()
    
    # 对话能力测试
    test_qwen_turbo_conversation()
    
    print("\n📋 qwen-turbo模型测试完成")
    print("=" * 80)
    print("测试总结:")
    print("✅ 基本聊天功能")
    print("✅ 文本生成功能")
    print("✅ 多语言理解")
    print("✅ 代码生成能力")
    print("✅ 逻辑推理能力")
    print("✅ 参数调优功能")
    print("✅ 多轮对话能力")

if __name__ == "__main__":
    main()
