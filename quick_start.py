#!/usr/bin/env python3
"""
百炼平台模型测试工具 - 快速启动脚本
"""

import os
import sys
from pathlib import Path

def check_environment():
    """检查环境配置"""
    print("🔍 检查环境配置...")
    
    # 检查Python版本
    if sys.version_info < (3, 8):
        print("❌ Python版本过低，需要Python 3.8+")
        return False
    
    print("✅ Python版本检查通过")
    
    # 检查依赖包
    try:
        import requests
        import streamlit
        import pandas
        import plotly
        print("✅ 依赖包检查通过")
    except ImportError as e:
        print(f"❌ 缺少依赖包: {e}")
        print("请运行: pip install -r requirements.txt")
        return False
    
    # 检查环境变量文件
    env_file = Path(".env")
    if not env_file.exists():
        print("⚠️  未找到.env文件")
        print("请复制env_example.txt为.env并配置您的阿里云访问凭证")
        return False
    
    # 检查环境变量
    from dotenv import load_dotenv
    load_dotenv()
    
    access_key = os.getenv('ALIYUN_ACCESS_KEY_ID')
    secret_key = os.getenv('ALIYUN_ACCESS_KEY_SECRET')
    
    if not access_key or not secret_key:
        print("❌ 请在.env文件中配置ALIYUN_ACCESS_KEY_ID和ALIYUN_ACCESS_KEY_SECRET")
        return False
    
    print("✅ 环境变量配置检查通过")
    return True

def test_connection():
    """测试百炼平台连接"""
    print("\n🔗 测试百炼平台连接...")
    
    try:
        from bailian_client import BailianClient
        client = BailianClient()
        
        # 尝试获取模型列表
        models = client.list_models()
        print("✅ 百炼平台连接成功")
        print(f"📋 可用模型数量: {len(models) if isinstance(models, list) else '未知'}")
        return True
        
    except Exception as e:
        print(f"❌ 百炼平台连接失败: {e}")
        return False

def run_demo():
    """运行演示测试"""
    print("\n🚀 运行演示测试...")
    
    try:
        from bailian_client import BailianClient
        
        client = BailianClient()
        
        # 简单测试
        test_prompt = "你好，请简单介绍一下自己"
        print(f"📝 测试提示词: {test_prompt}")
        
        messages = [{'role': 'user', 'content': test_prompt}]
        response = client.chat_completion(messages, max_tokens=100)
        
        print("✅ 演示测试成功！")
        print(f"🤖 模型回复: {response}")
        return True
        
    except Exception as e:
        print(f"❌ 演示测试失败: {e}")
        return False

def show_menu():
    """显示主菜单"""
    print("\n" + "="*50)
    print("🤖 百炼平台模型测试工具")
    print("="*50)
    print("1. 启动Web界面")
    print("2. 运行命令行测试")
    print("3. 运行批量测试")
    print("4. 退出")
    print("="*50)

def main():
    """主函数"""
    print("🚀 百炼平台模型测试工具 - 快速启动")
    print("正在初始化...")
    
    # 环境检查
    if not check_environment():
        print("\n❌ 环境检查失败，请根据上述提示进行配置")
        return
    
    # 连接测试
    if not test_connection():
        print("\n❌ 连接测试失败，请检查网络和配置")
        return
    
    # 演示测试
    if not run_demo():
        print("\n❌ 演示测试失败，请检查模型配置")
        return
    
    print("\n🎉 所有检查通过！工具已准备就绪")
    
    # 主菜单循环
    while True:
        show_menu()
        choice = input("请选择操作 (1-4): ").strip()
        
        if choice == '1':
            print("\n🌐 启动Web界面...")
            print("正在启动Streamlit应用...")
            os.system("streamlit run app.py")
            break
            
        elif choice == '2':
            print("\n💻 运行命令行测试...")
            test_prompt = input("请输入测试提示词: ").strip()
            if test_prompt:
                os.system(f'python test_cli.py --prompt "{test_prompt}"')
            else:
                print("❌ 提示词不能为空")
            break
            
        elif choice == '3':
            print("\n📋 运行批量测试...")
            if Path("sample_prompts.txt").exists():
                os.system('python test_cli.py --batch --input-file sample_prompts.txt')
            else:
                print("❌ 未找到sample_prompts.txt文件")
            break
            
        elif choice == '4':
            print("\n👋 感谢使用！")
            break
            
        else:
            print("❌ 无效选择，请重新输入")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 程序被用户中断")
    except Exception as e:
        print(f"\n❌ 程序运行出错: {e}")
        print("请检查配置或联系技术支持")
