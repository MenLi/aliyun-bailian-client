#!/usr/bin/env python3
"""
使用API Key的百炼服务客户端
"""

import requests
import json
import time
from config_bailian import BailianConfig

class BailianAPIClient:
    """使用API Key的百炼服务客户端"""
    
    def __init__(self):
        self.config = BailianConfig()
        self.config.validate()
        self.endpoint = self.config.BAILIAN_ENDPOINT
        self.api_version = self.config.BAILIAN_API_VERSION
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
            
            return response.json()
        except Exception as e:
            return {'error': str(e)}
    
    def list_models(self):
        """获取可用模型列表"""
        path = '/v1/models'
        return self._make_request('GET', path)
    
    def chat_completion(self, messages, model_name=None, **kwargs):
        """聊天完成接口"""
        if model_name is None:
            model_name = self.config.MODEL_NAME
            
        path = '/v1/chat/completions'
        
        data = {
            'model': model_name,
            'messages': messages,
            'max_tokens': kwargs.get('max_tokens', self.config.MAX_TOKENS),
            'temperature': kwargs.get('temperature', self.config.TEMPERATURE),
            'top_p': kwargs.get('top_p', self.config.TOP_P)
        }
        
        return self._make_request('POST', path, data)
    
    def text_completion(self, prompt, model_name=None, **kwargs):
        """文本完成接口"""
        if model_name is None:
            model_name = self.config.MODEL_NAME
            
        path = '/v1/completions'
        
        data = {
            'model': model_name,
            'prompt': prompt,
            'max_tokens': kwargs.get('max_tokens', self.config.MAX_TOKENS),
            'temperature': kwargs.get('temperature', self.config.TEMPERATURE),
            'top_p': kwargs.get('top_p', self.config.TOP_P)
        }
        
        return self._make_request('POST', path, data)
    
    def get_model_info(self, model_name):
        """获取模型信息"""
        path = f'/v1/models/{model_name}'
        return self._make_request('GET', path)
    
    def test_connection(self):
        """测试连接"""
        print("🔍 测试百炼服务连接...")
        print(f"端点: {self.endpoint}")
        print(f"API版本: {self.api_version}")
        print(f"认证头: {self.auth_headers}")
        
        # 测试基本连接
        try:
            response = requests.get(self.endpoint, headers=self.auth_headers, timeout=10)
            print(f"连接状态码: {response.status_code}")
            print(f"响应: {response.text[:200]}...")
            
            if response.status_code == 200:
                try:
                    result = response.json()
                    if 'error' not in result:
                        print("✅ 连接成功！")
                        return True
                    else:
                        print(f"❌ 连接失败: {result}")
                        return False
                except:
                    print("✅ 连接成功（非JSON响应）")
                    return True
            else:
                print(f"❌ HTTP错误: {response.status_code}")
                return False
                
        except Exception as e:
            print(f"❌ 连接异常: {e}")
            return False
