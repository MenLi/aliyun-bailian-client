#!/usr/bin/env python3
"""
百炼服务客户端 - 基于API Key认证
"""

import requests
import json
import time
from config import Config

class BailianClient:
    """百炼服务客户端"""
    
    def __init__(self):
        self.config = Config()
        self.config.validate()
        self.endpoint = self.config.BAILIAN_ENDPOINT
        self.auth_headers = self.config.get_auth_headers()
    
    def _make_request(self, method, path, data=None):
        """发送HTTP请求"""
        url = f"{self.endpoint}{path}"
        headers = self.auth_headers.copy()
        
        try:
            if method == 'GET':
                response = requests.get(url, headers=headers, timeout=30)
            else:
                response = requests.post(url, headers=headers, json=data, timeout=30)
            
            return response
        except Exception as e:
            print(f"请求异常: {e}")
            return None
    
    def test_connection(self):
        """测试连接"""
        print("🔍 测试百炼服务连接...")
        print(f"端点: {self.endpoint}")
        print(f"认证头: {self.auth_headers}")
        
        try:
            response = requests.get(self.endpoint, headers=self.auth_headers, timeout=15)
            print(f"连接状态码: {response.status_code}")
            
            if response.status_code == 200:
                try:
                    result = response.json()
                    print(f"响应: {json.dumps(result, indent=2, ensure_ascii=False)}")
                    
                    if result.get('Code') != '100016' and result.get('errorCode') != '100016':
                        print("✅ 连接成功！")
                        return True
                    else:
                        print("❌ 认证失败")
                        print(f"错误代码: {result.get('Code', result.get('errorCode'))}")
                        print(f"错误消息: {result.get('Message', result.get('errorMsg'))}")
                        return False
                        
                except json.JSONDecodeError:
                    print(f"响应内容: {response.text[:200]}...")
                    return True
            else:
                print(f"HTTP错误: {response.status_code}")
                return False
                
        except Exception as e:
            print(f"连接异常: {e}")
            return False
    
    def chat_completion(self, messages, model_name=None, **kwargs):
        """聊天完成接口"""
        if model_name is None:
            model_name = self.config.MODEL_NAME
            
        print(f"🚀 开始聊天推理...")
        print(f"模型: {model_name}")
        print(f"消息: {messages}")
        
        # 构建请求数据
        data = {
            'model': model_name,
            'messages': messages,
            'max_tokens': kwargs.get('max_tokens', self.config.MAX_TOKENS),
            'temperature': kwargs.get('temperature', self.config.TEMPERATURE),
            'top_p': kwargs.get('top_p', self.config.TOP_P)
        }
        
        # 发送请求
        response = self._make_request('POST', '/v1/chat/completions', data)
        
        if response and response.status_code == 200:
            try:
                result = response.json()
                print(f"✅ 推理成功！")
                print(f"响应: {json.dumps(result, indent=2, ensure_ascii=False)}")
                return result
            except json.JSONDecodeError:
                print(f"响应内容: {response.text}")
                return response.text
        else:
            print(f"❌ 推理失败: {response.status_code if response else '连接失败'}")
            if response:
                print(f"响应内容: {response.text}")
            return None
    
    def text_completion(self, prompt, model_name=None, **kwargs):
        """文本完成接口"""
        if model_name is None:
            model_name = self.config.MODEL_NAME
            
        print(f"🚀 开始文本推理...")
        print(f"模型: {model_name}")
        print(f"提示词: {prompt}")
        
        # 构建请求数据
        data = {
            'model': model_name,
            'prompt': prompt,
            'max_tokens': kwargs.get('max_tokens', self.config.MAX_TOKENS),
            'temperature': kwargs.get('temperature', self.config.TEMPERATURE),
            'top_p': kwargs.get('top_p', self.config.TOP_P)
        }
        
        # 发送请求
        response = self._make_request('POST', '/v1/completions', data)
        
        if response and response.status_code == 200:
            try:
                result = response.json()
                print(f"✅ 推理成功！")
                print(f"响应: {json.dumps(result, indent=2, ensure_ascii=False)}")
                return result
            except json.JSONDecodeError:
                print(f"响应内容: {response.text}")
                return response.text
        else:
            print(f"❌ 推理失败: {response.status_code if response else '连接失败'}")
            if response:
                print(f"响应内容: {response.text}")
            return None
    
    def list_models(self):
        """获取可用模型列表"""
        print("🔍 获取可用模型列表...")
        
        response = self._make_request('GET', '/v1/models')
        
        if response and response.status_code == 200:
            try:
                result = response.json()
                print(f"✅ 获取模型列表成功！")
                print(f"响应: {json.dumps(result, indent=2, ensure_ascii=False)}")
                return result
            except json.JSONDecodeError:
                print(f"响应内容: {response.text}")
                return response.text
        else:
            print(f"❌ 获取模型列表失败: {response.status_code if response else '连接失败'}")
            if response:
                print(f"响应内容: {response.text}")
            return None
