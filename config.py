import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

class Config:
    """百炼服务配置类 - 使用DashScope SDK"""
    
    # 百炼服务专用API Key
    BAILIAN_API_KEY = os.getenv('BAILIAN_API_KEY', 'sk-e0fcffcc5ee74fa58c4a28616817ee57')
    
    # DashScope端点
    BAILIAN_ENDPOINT = os.getenv('BAILIAN_ENDPOINT', 'https://dashscope.aliyuncs.com')
    
    # 模型配置
    MODEL_NAME = os.getenv('MODEL_NAME', 'qwen-turbo')
    
    # 推理参数
    MAX_TOKENS = int(os.getenv('MAX_TOKENS', '2048'))
    TEMPERATURE = float(os.getenv('TEMPERATURE', '0.7'))
    TOP_P = float(os.getenv('TOP_P', '0.9'))
    
    @classmethod
    def validate(cls):
        """验证配置是否完整"""
        if not cls.BAILIAN_API_KEY:
            raise ValueError("请在.env文件中设置BAILIAN_API_KEY")
        return True
    
    @classmethod
    def get_auth_headers(cls):
        """获取认证头"""
        return {
            'Authorization': f'Bearer {cls.BAILIAN_API_KEY}',
            'Content-Type': 'application/json'
        }
