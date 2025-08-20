# 百炼服务API Key调用框架

这是一个基于百炼服务专用API Key的调用框架，用于调用阿里云百炼服务的小参数大模型。

## 🚀 特性

- **专用API Key认证**: 使用百炼服务专用的API Key，不是标准AccessKey
- **简洁的API**: 提供聊天推理和文本推理接口
- **参数调优**: 支持Temperature、Max Tokens、Top P等参数调整
- **多模型支持**: 支持qwen-turbo、qwen-plus、qwen-max等模型

## 📋 系统要求

- Python 3.8+
- 百炼服务账号和API Key
- 网络连接

## 🛠️ 安装步骤

1. **克隆项目**
```bash
git clone <repository-url>
cd aliyun-bailian-tester
```

2. **安装依赖**
```bash
pip install -r requirements.txt
```

3. **配置环境变量**
```bash
# 在.env文件中设置你的百炼服务API Key
BAILIAN_API_KEY=你的百炼服务API_Key
BAILIAN_API_SECRET=你的百炼服务API_Secret
BAILIAN_ENDPOINT=https://bailian.aliyuncs.com
```

## ⚙️ 配置说明

在`.env`文件中配置以下参数：

```bash
# 百炼服务专用API Key
BAILIAN_API_KEY=llm-9fqbdxx4kk69bwfy
BAILIAN_API_SECRET=sk-e0fcffcc5ee74fa58c4a28616817ee57

# 百炼服务端点
BAILIAN_ENDPOINT=https://bailian.aliyuncs.com

# 模型配置
MODEL_NAME=qwen-turbo

# 推理参数
MAX_TOKENS=2048
TEMPERATURE=0.7
TOP_P=0.9
```

## 🎯 使用方法

### 1. 基本使用

```python
from bailian_client import BailianClient

# 创建客户端
client = BailianClient()

# 测试连接
if client.test_connection():
    print("连接成功！")
    
    # 聊天推理
    messages = [{'role': 'user', 'content': '你好，请介绍一下你自己'}]
    result = client.chat_completion(messages)
    
    # 文本推理
    result = client.text_completion('写一首关于春天的诗')
```

### 2. 参数调优

```python
# 调整推理参数
result = client.chat_completion(
    messages,
    temperature=0.5,    # 控制创造性
    max_tokens=1000,    # 最大输出长度
    top_p=0.8          # 控制多样性
)
```

### 3. 不同模型

```python
# 使用不同的模型
result = client.chat_completion(
    messages,
    model_name='qwen-plus'  # 或 'qwen-max'
)
```

## 🧪 测试

运行测试脚本：

```bash
python test_bailian.py
```

测试包括：
- 连接测试
- 模型列表获取
- 聊天推理
- 文本推理
- 参数调优
- 多模型测试

## 📁 项目结构

```
aliyun-bailian-tester/
├── config.py              # 配置文件
├── bailian_client.py      # 百炼服务客户端
├── test_bailian.py        # 测试脚本
├── requirements.txt       # 项目依赖
├── .env                  # 环境变量配置
└── README_NEW.md         # 项目说明
```

## 🔑 重要说明

### API Key vs AccessKey

- **❌ 不支持**: 标准阿里云AccessKey
- **✅ 支持**: 百炼服务专用API Key

### 认证方式

```python
headers = {
    'Authorization': f'Bearer {BAILIAN_API_KEY}',
    'Content-Type': 'application/json'
}
```

## 🚨 注意事项

1. **API Key安全**: 不要在代码中硬编码API Key
2. **服务开通**: 确保已在百炼服务控制台开通服务
3. **网络环境**: 确保网络环境能够访问百炼服务
4. **调用限制**: 注意百炼服务的API调用频率限制

## 🔍 故障排除

### 常见问题

1. **认证失败**
   - 检查API Key是否正确
   - 确认百炼服务是否已开通

2. **连接失败**
   - 检查网络连接
   - 确认端点URL是否正确

3. **模型不可用**
   - 使用`list_models()`查看可用模型
   - 检查模型名称是否正确

## 📈 性能优化建议

1. **参数调优**: 根据任务调整Temperature和Top P
2. **Token控制**: 合理设置max_tokens避免过长输出
3. **批量处理**: 对于多个请求，考虑批量处理

## 📞 技术支持

如果遇到问题：
1. 检查百炼服务控制台
2. 查看API文档
3. 联系百炼服务技术支持

