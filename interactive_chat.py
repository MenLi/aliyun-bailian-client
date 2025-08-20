#!/usr/bin/env python3
"""
交互式对话测试工具 - 使用DashScope SDK测试qwen-turbo的对话能力
"""

from dashscope_client import DashScopeClient

class InteractiveChat:
    """交互式对话测试工具"""
    
    def __init__(self, model_name='qwen-turbo'):
        self.client = DashScopeClient()
        self.model_name = model_name
        self.conversation_history = []
        
        print(f"🤖 交互式对话测试工具")
        print(f"模型: {model_name}")
        print(f"输入 'quit' 或 'exit' 退出对话")
        print(f"输入 'clear' 清空对话历史")
        print(f"输入 'history' 查看对话历史")
        print(f"输入 'help' 查看帮助信息")
        print("=" * 60)
    
    def add_message(self, role, content):
        """添加消息到对话历史"""
        self.conversation_history.append({
            'role': role,
            'content': content
        })
    
    def get_response(self, user_input):
        """获取AI响应"""
        # 添加用户输入到历史
        self.add_message('user', user_input)
        
        try:
            # 调用DashScope API
            result = self.client.chat_completion(
                self.conversation_history,
                model_name=self.model_name
            )
            
            if result.get('success'):
                ai_response = result.get('text', '')
                # 添加AI响应到历史
                self.add_message('assistant', ai_response)
                return ai_response
            else:
                error_msg = f"❌ 对话失败: {result.get('error', '未知错误')}"
                return error_msg
                
        except Exception as e:
            error_msg = f"❌ 异常: {str(e)}"
            return error_msg
    
    def show_history(self):
        """显示对话历史"""
        if not self.conversation_history:
            print("📝 对话历史为空")
            return
        
        print("\n📝 对话历史:")
        print("-" * 40)
        for i, message in enumerate(self.conversation_history):
            role_icon = "👤" if message['role'] == 'user' else "🤖"
            role_name = "用户" if message['role'] == 'user' else "助手"
            print(f"{i+1}. {role_icon} {role_name}: {message['content'][:100]}...")
        print("-" * 40)
    
    def clear_history(self):
        """清空对话历史"""
        self.conversation_history = []
        print("🧹 对话历史已清空")
    
    def show_help(self):
        """显示帮助信息"""
        help_text = """
📖 帮助信息:
- 直接输入文字开始对话
- 'quit' 或 'exit': 退出程序
- 'clear': 清空对话历史
- 'history': 查看对话历史
- 'help': 显示此帮助信息
- 'stats': 显示对话统计信息
        """
        print(help_text)
    
    def show_stats(self):
        """显示对话统计信息"""
        user_messages = [msg for msg in self.conversation_history if msg['role'] == 'user']
        ai_messages = [msg for msg in self.conversation_history if msg['role'] == 'assistant']
        
        print(f"\n📊 对话统计:")
        print(f"用户消息: {len(user_messages)} 条")
        print(f"AI响应: {len(ai_messages)} 条")
        print(f"总消息: {len(self.conversation_history)} 条")
        
        if self.conversation_history:
            # 计算平均长度
            avg_user_length = sum(len(msg['content']) for msg in user_messages) / len(user_messages) if user_messages else 0
            avg_ai_length = sum(len(msg['content']) for msg in ai_messages) / len(ai_messages) if ai_messages else 0
            
            print(f"用户消息平均长度: {avg_user_length:.1f} 字符")
            print(f"AI响应平均长度: {avg_ai_length:.1f} 字符")
    
    def start_chat(self):
        """开始交互式对话"""
        print(f"\n💬 开始与 {self.model_name} 对话...")
        
        while True:
            try:
                # 获取用户输入
                user_input = input("\n👤 你: ").strip()
                
                # 处理特殊命令
                if user_input.lower() in ['quit', 'exit', 'q']:
                    print("👋 再见！")
                    break
                elif user_input.lower() == 'clear':
                    self.clear_history()
                    continue
                elif user_input.lower() == 'history':
                    self.show_history()
                    continue
                elif user_input.lower() == 'help':
                    self.show_help()
                    continue
                elif user_input.lower() == 'stats':
                    self.show_stats()
                    continue
                elif not user_input:
                    print("⚠️ 请输入内容")
                    continue
                
                # 获取AI响应
                print("🤖 AI: ", end="", flush=True)
                response = self.get_response(user_input)
                print(response)
                
            except KeyboardInterrupt:
                print("\n\n👋 程序被中断，再见！")
                break
            except Exception as e:
                print(f"\n❌ 发生错误: {e}")

def test_specific_scenarios():
    """测试特定对话场景"""
    print("🧪 测试特定对话场景")
    print("=" * 50)
    
    client = DashScopeClient()
    
    # 场景1: 知识问答
    print("\n1️⃣ 知识问答场景:")
    messages = [
        {'role': 'user', 'content': '什么是机器学习？'},
        {'role': 'assistant', 'content': '机器学习是人工智能的一个分支，让计算机从数据中学习。'},
        {'role': 'user', 'content': '那深度学习和机器学习有什么关系？'}
    ]
    
    result = client.chat_completion(messages, model_name='qwen-turbo')
    if result.get('success'):
        print("✅ 知识问答成功")
        print(f"回答: {result.get('text', '')[:100]}...")
    
    # 场景2: 创意写作
    print("\n2️⃣ 创意写作场景:")
    messages = [
        {'role': 'user', 'content': '我想写一个科幻小说'},
        {'role': 'assistant', 'content': '好的！科幻小说很有趣，你想写什么类型的？'},
        {'role': 'user', 'content': '关于时间旅行的，主角是一个科学家'}
    ]
    
    result = client.chat_completion(messages, model_name='qwen-turbo')
    if result.get('success'):
        print("✅ 创意写作成功")
        print(f"建议: {result.get('text', '')[:100]}...")
    
    # 场景3: 编程指导
    print("\n3️⃣ 编程指导场景:")
    messages = [
        {'role': 'user', 'content': '我想学习Python'},
        {'role': 'assistant', 'content': 'Python是很好的入门语言！'},
        {'role': 'user', 'content': '能给我一个简单的项目练手吗？'}
    ]
    
    result = client.chat_completion(messages, model_name='qwen-turbo')
    if result.get('success'):
        print("✅ 编程指导成功")
        print(f"建议: {result.get('text', '')[:100]}...")

def main():
    """主函数"""
    print("🤖 qwen-turbo对话能力测试工具 (DashScope版本)")
    print("=" * 60)
    
    while True:
        print("\n选择测试模式:")
        print("1. 交互式对话测试")
        print("2. 特定场景测试")
        print("3. 退出")
        
        choice = input("\n请选择 (1-3): ").strip()
        
        if choice == '1':
            # 交互式对话
            chat = InteractiveChat('qwen-turbo')
            chat.start_chat()
        elif choice == '2':
            # 特定场景测试
            test_specific_scenarios()
        elif choice == '3':
            print("👋 再见！")
            break
        else:
            print("❌ 无效选择，请重新输入")

if __name__ == "__main__":
    main()
