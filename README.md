# 阿里云百炼服务客户端

基于DashScope SDK的阿里云百炼服务Python客户端，支持调用qwen-turbo等大语言模型。

## 🚀 功能特性

- ✅ 基于官方DashScope SDK，稳定可靠
- ✅ 支持聊天对话和文本生成
- ✅ 支持多种模型（qwen-turbo, qwen-plus等）
- ✅ 参数可调（temperature, max_tokens, top_p等）
- ✅ 交互式对话测试工具
- ✅ 完整的测试套件

## 📋 环境要求

- Python 3.7+
- 阿里云百炼服务API Key

## 🛠️ 安装依赖

```bash
# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
source venv/bin/activate  # macOS/Linux
# 或
venv\Scripts\activate     # Windows

# 安装依赖
pip install dashscope python-dotenv
```

## ⚙️ 配置

1. 复制环境变量模板：
```bash
cp env_example.txt .env
```

2. 编辑`.env`文件，设置你的API Key：
```bash
BAILIAN_API_KEY=your_api_key_here
```

## 🎯 使用方法

### 基础使用

```python
from dashscope_client import DashScopeClient

# 初始化客户端
client = DashScopeClient()

# 聊天对话
messages = [
    {'role': 'user', 'content': '你好，请介绍一下自己'}
]
result = client.chat_completion(messages)
print(result['text'])

# 文本生成
result = client.text_completion('写一首关于春天的诗')
print(result['text'])
```

### 交互式对话

```bash
python interactive_chat.py
```

### 运行测试

```bash
# 基础功能测试
python test_dashscope.py

# qwen-turbo专门测试
python test_qwen_turbo.py
```

## 📁 项目结构

```
aliyun/
├── dashscope_client.py      # DashScope客户端主类
├── config.py                # 配置文件
├── interactive_chat.py      # 交互式对话工具
├── test_dashscope.py        # DashScope功能测试
├── test_qwen_turbo.py       # qwen-turbo模型测试
├── env_example.txt          # 环境变量模板
├── .gitignore               # Git忽略文件
└── README.md                # 项目说明
```

## 🔧 主要类和方法

### DashScopeClient

- `chat_completion(messages, model_name, **kwargs)` - 聊天对话
- `text_completion(prompt, model_name, **kwargs)` - 文本生成
- `test_connection()` - 测试连接
- `list_models()` - 获取可用模型列表

### InteractiveChat

- `start_chat()` - 开始交互式对话
- `add_message(role, content)` - 添加消息
- `get_response(user_input)` - 获取AI响应
- `show_history()` - 显示对话历史
- `clear_history()` - 清空对话历史

## 🎨 支持的模型

- `qwen-turbo` - 快速响应，适合日常对话
- `qwen-plus` - 平衡性能和效果
- `qwen-max` - 最高性能，适合复杂任务

## 📝 环境变量

| 变量名 | 说明 | 默认值 |
|--------|------|--------|
| `BAILIAN_API_KEY` | 百炼服务API Key | 必填 |
| `MODEL_NAME` | 默认模型名称 | `qwen-turbo` |
| `MAX_TOKENS` | 最大生成token数 | `2048` |
| `TEMPERATURE` | 生成随机性 | `0.7` |
| `TOP_P` | 核采样参数 | `0.9` |

## 🚨 注意事项

1. **API Key安全**: 不要将API Key提交到公开仓库
2. **使用限制**: 注意API调用频率和额度限制
3. **模型选择**: 根据任务需求选择合适的模型
4. **错误处理**: 建议在生产环境中添加完善的错误处理

## 🤝 贡献

欢迎提交Issue和Pull Request！

## 📄 许可证

MIT License

## 🔗 相关链接

- [阿里云百炼服务](https://bailian.console.aliyun.com/)
- [DashScope官方文档](https://help.aliyun.com/zh/dashscope/)
- [通义千问模型](https://qianwen.aliyun.com/)
