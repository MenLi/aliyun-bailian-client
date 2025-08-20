#!/bin/bash

echo "🚀 百炼平台模型测试工具启动脚本"
echo "=================================="

# 检查Python是否安装
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3未安装，请先安装Python 3.8+"
    exit 1
fi

# 检查pip是否安装
if ! command -v pip3 &> /dev/null; then
    echo "❌ pip3未安装，请先安装pip"
    exit 1
fi

# 检查虚拟环境
if [ ! -d "venv" ]; then
    echo "📦 创建虚拟环境..."
    python3 -m venv venv
fi

# 激活虚拟环境
echo "🔧 激活虚拟环境..."
source venv/bin/activate

# 安装依赖
echo "📥 安装依赖包..."
pip install -r requirements.txt

# 检查环境配置
if [ ! -f ".env" ]; then
    echo "⚠️  未找到.env文件，正在创建..."
    cp env_example.txt .env
    echo "📝 请编辑.env文件，配置您的阿里云访问凭证"
    echo "   然后重新运行此脚本"
    exit 1
fi

echo "✅ 环境配置完成！"
echo ""
echo "选择启动方式："
echo "1. 快速启动 (推荐)"
echo "2. Web界面"
echo "3. 命令行测试"
echo "4. 退出"

read -p "请选择 (1-4): " choice

case $choice in
    1)
        echo "🚀 启动快速启动脚本..."
        python quick_start.py
        ;;
    2)
        echo "🌐 启动Web界面..."
        streamlit run app.py
        ;;
    3)
        echo "💻 启动命令行测试..."
        python test_cli.py --help
        ;;
    4)
        echo "👋 再见！"
        exit 0
        ;;
    *)
        echo "❌ 无效选择"
        exit 1
        ;;
esac
