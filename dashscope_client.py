#!/usr/bin/env python3
"""
使用DashScope SDK的百炼服务客户端
"""

import dashscope
from dashscope import Generation
from config import Config

class DashScopeClient:
    """使用DashScope SDK的百炼服务客户端"""
    
    def __init__(self):
        self.config = Config()
        self.config.validate()
        
        # 设置API Key
        dashscope.api_key = self.config.BAILIAN_API_KEY
        
        print(f"🔧 DashScope客户端初始化完成")
        print(f"API Key: {self.config.BAILIAN_API_KEY[:10]}...")
        print(f"默认模型: {self.config.MODEL_NAME}")
    
    def test_connection(self):
        """测试连接"""
        print("🔍 测试DashScope连接...")
        
        try:
            # 尝试一个简单的生成请求
            response = Generation.call(
                model=self.config.MODEL_NAME,
                prompt="你好",
                max_tokens=10
            )
            
            if response.status_code == 200:
                print("✅ DashScope连接成功！")
                print(f"响应: {response.output.text}")
                return True
            else:
                print(f"❌ 连接失败: {response.status_code}")
                print(f"错误信息: {response.message}")
                return False
                
        except Exception as e:
            print(f"❌ 连接异常: {e}")
            return False
    
    def chat_completion(self, messages, model_name=None, **kwargs):
        """聊天完成接口"""
        if model_name is None:
            model_name = self.config.MODEL_NAME
            
        print(f"🚀 开始聊天推理...")
        print(f"模型: {model_name}")
        print(f"消息: {messages}")
        
        try:
            # 将消息转换为prompt
            prompt = self._messages_to_prompt(messages)
            
            # 调用DashScope API
            response = Generation.call(
                model=model_name,
                prompt=prompt,
                max_tokens=kwargs.get('max_tokens', self.config.MAX_TOKENS),
                temperature=kwargs.get('temperature', self.config.TEMPERATURE),
                top_p=kwargs.get('top_p', self.config.TOP_P)
            )
            
            if response.status_code == 200:
                print("✅ 推理成功！")
                print(f"响应: {response.output.text}")
                return {
                    'success': True,
                    'text': response.output.text,
                    'usage': response.usage
                }
            else:
                print(f"❌ 推理失败: {response.status_code}")
                print(f"错误信息: {response.message}")
                return {
                    'success': False,
                    'error': response.message
                }
                
        except Exception as e:
            print(f"❌ 推理异常: {e}")
            return {
                'success': False,
                'error': str(e)
            }
    
    def text_completion(self, prompt, model_name=None, **kwargs):
        """文本完成接口"""
        if model_name is None:
            model_name = self.config.MODEL_NAME
            
        print(f"🚀 开始文本推理...")
        print(f"模型: {model_name}")
        print(f"提示词: {prompt}")
        
        try:
            # 调用DashScope API
            response = Generation.call(
                model=model_name,
                prompt=prompt,
                max_tokens=kwargs.get('max_tokens', self.config.MAX_TOKENS),
                temperature=kwargs.get('temperature', self.config.TEMPERATURE),
                top_p=kwargs.get('top_p', self.config.TOP_P)
            )
            
            if response.status_code == 200:
                print("✅ 推理成功！")
                print(f"响应: {response.output.text}")
                return {
                    'success': True,
                    'text': response.output.text,
                    'usage': response.usage
                }
            else:
                print(f"❌ 推理失败: {response.status_code}")
                print(f"错误信息: {response.message}")
                return {
                    'success': False,
                    'error': response.message
                }
                
        except Exception as e:
            print(f"❌ 推理异常: {e}")
            return {
                'success': False,
                'error': str(e)
            }
    
    def list_models(self):
        """获取可用模型列表"""
        print("🔍 获取可用模型列表...")
        
        # DashScope支持的模型列表
        models = [
            'qwen-turbo',
            'qwen-plus', 
            'qwen-max',
            'qwen-max-longcontext',
            'qwen-vl-plus',
            'qwen-vl-max'
        ]
        
        print("✅ 可用模型:")
        for model in models:
            print(f"  - {model}")
        
        return models
    
    def _messages_to_prompt(self, messages):
        """将消息列表转换为prompt字符串"""
        prompt = ""
        for message in messages:
            role = message.get('role', 'user')
            content = message.get('content', '')
            
            if role == 'system':
                prompt += f"系统: {content}\n\n"
            elif role == 'user':
                prompt += f"用户: {content}\n\n"
            elif role == 'assistant':
                prompt += f"助手: {content}\n\n"
                
        return prompt.strip()
