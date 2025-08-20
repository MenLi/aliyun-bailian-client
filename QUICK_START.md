# 🚀 快速启动指南

## 立即开始

### 1. 安装依赖
```bash
pip install -r requirements.txt
```

### 2. 配置环境变量
```bash
# 复制环境变量模板
cp env_example.txt .env

# 编辑.env文件，填入您的阿里云访问凭证
# ALIYUN_ACCESS_KEY_ID=your_access_key_id_here
# ALIYUN_ACCESS_KEY_SECRET=your_access_key_secret_here
```

### 3. 选择启动方式

#### 方式1: 快速启动 (推荐)
```bash
python quick_start.py
```

#### 方式2: Web界面
```bash
streamlit run app.py
```

#### 方式3: 命令行测试
```bash
# 单次测试
python test_cli.py --prompt "你好，请介绍一下自己"

# 批量测试
python test_cli.py --batch --input-file sample_prompts.txt

# 参数对比测试
python test_cli.py --compare --prompt "写一首诗"
```

#### 方式4: Shell脚本启动
```bash
./start.sh
```

## 🔧 环境要求

- Python 3.8+
- 阿里云账号和访问凭证
- 百炼平台访问权限

## 📋 功能特性

- ✅ 多种测试模式
- ✅ 参数调优支持
- ✅ 性能监控
- ✅ 结果导出
- ✅ Web界面
- ✅ 命令行工具

## 🚨 注意事项

1. 确保网络能访问阿里云服务
2. 注意API调用频率限制
3. 监控API调用成本

## 📞 遇到问题？

运行环境测试脚本：
```bash
python test_env.py
```

查看详细文档：`README.md`

