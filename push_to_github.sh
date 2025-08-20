#!/bin/bash

# GitHub推送脚本
# 使用方法: ./push_to_github.sh YOUR_USERNAME YOUR_REPO_NAME

if [ $# -ne 2 ]; then
    echo "使用方法: $0 <GitHub用户名> <仓库名>"
    echo "示例: $0 manen aliyun-bailian-client"
    exit 1
fi

USERNAME=$1
REPO_NAME=$2
REPO_URL="https://github.com/$USERNAME/$REPO_NAME.git"

echo "🚀 准备推送到GitHub..."
echo "用户名: $USERNAME"
echo "仓库名: $REPO_NAME"
echo "仓库URL: $REPO_URL"
echo ""

# 检查是否已经有远程仓库
if git remote get-url origin >/dev/null 2>&1; then
    echo "⚠️  检测到已存在的远程仓库，正在移除..."
    git remote remove origin
fi

# 添加远程仓库
echo "📡 添加远程仓库..."
git remote add origin $REPO_URL

# 检查远程仓库是否添加成功
if ! git remote get-url origin >/dev/null 2>&1; then
    echo "❌ 添加远程仓库失败"
    exit 1
fi

echo "✅ 远程仓库添加成功"

# 重命名分支为main（GitHub标准）
echo "🔄 重命名分支为main..."
git branch -M main

# 推送到GitHub
echo "📤 推送到GitHub..."
git push -u origin main

if [ $? -eq 0 ]; then
    echo ""
    echo "🎉 推送成功！"
    echo "🌐 你的代码现在可以在以下地址查看："
    echo "   $REPO_URL"
    echo ""
    echo "📋 下一步操作："
    echo "   1. 访问 $REPO_URL"
    echo "   2. 检查代码是否正确上传"
    echo "   3. 在新电脑上克隆仓库："
    echo "      git clone $REPO_URL"
    echo "   4. 安装依赖："
    echo "      pip install dashscope python-dotenv"
else
    echo "❌ 推送失败，请检查："
    echo "   1. GitHub仓库是否已创建"
    echo "   2. 网络连接是否正常"
    echo "   3. 是否有推送权限"
    exit 1
fi
