#!/usr/bin/env python3
"""
环境测试脚本 - 验证所有组件是否正常工作
"""

import sys
import os
from pathlib import Path

def test_imports():
    """测试所有必要的导入"""
    print("🔍 测试模块导入...")
    
    try:
        import requests
        print("✅ requests")
    except ImportError:
        print("❌ requests")
        return False
    
    try:
        import streamlit
        print("✅ streamlit")
    except ImportError:
        print("❌ streamlit")
        return False
    
    try:
        import pandas
        print("✅ pandas")
    except ImportError:
        print("❌ pandas")
        return False
    
    try:
        import plotly
        print("✅ plotly")
    except ImportError:
        print("❌ plotly")
        return False
    
    try:
        import dotenv
        print("✅ python-dotenv")
    except ImportError:
        print("❌ python-dotenv")
        return False
    
    return True

def test_config():
    """测试配置模块"""
    print("\n🔧 测试配置模块...")
    
    try:
        from config import Config
        print("✅ 配置模块导入成功")
        
        # 测试配置验证
        try:
            Config.validate()
            print("✅ 配置验证通过")
        except ValueError as e:
            print(f"⚠️  配置验证警告: {e}")
            print("   这是正常的，因为还没有配置.env文件")
        
        return True
        
    except Exception as e:
        print(f"❌ 配置模块测试失败: {e}")
        return False

def test_client():
    """测试客户端模块"""
    print("\n🔌 测试客户端模块...")
    
    try:
        from bailian_client import BailianClient
        print("✅ 客户端模块导入成功")
        
        # 注意：这里不会真正连接，只是测试模块结构
        return True
        
    except Exception as e:
        print(f"❌ 客户端模块测试失败: {e}")
        return False

def test_tester():
    """测试测试器模块"""
    print("\n🧪 测试测试器模块...")
    
    try:
        from model_tester import ModelTester
        print("✅ 测试器模块导入成功")
        return True
        
    except Exception as e:
        print(f"❌ 测试器模块测试失败: {e}")
        return False

def test_files():
    """测试必要文件"""
    print("\n📁 测试文件结构...")
    
    required_files = [
        "requirements.txt",
        "config.py", 
        "bailian_client.py",
        "model_tester.py",
        "app.py",
        "test_cli.py",
        "quick_start.py"
    ]
    
    all_exist = True
    for file in required_files:
        if Path(file).exists():
            print(f"✅ {file}")
        else:
            print(f"❌ {file}")
            all_exist = False
    
    return all_exist

def main():
    """主测试函数"""
    print("🚀 百炼平台模型测试工具 - 环境测试")
    print("=" * 50)
    
    tests = [
        ("模块导入", test_imports),
        ("配置模块", test_config),
        ("客户端模块", test_client),
        ("测试器模块", test_tester),
        ("文件结构", test_files)
    ]
    
    results = []
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"❌ {test_name}测试出错: {e}")
            results.append((test_name, False))
    
    # 显示测试结果
    print("\n" + "=" * 50)
    print("📊 测试结果汇总")
    print("=" * 50)
    
    passed = 0
    total = len(results)
    
    for test_name, result in results:
        status = "✅ 通过" if result else "❌ 失败"
        print(f"{test_name}: {status}")
        if result:
            passed += 1
    
    print(f"\n总计: {passed}/{total} 项测试通过")
    
    if passed == total:
        print("\n🎉 所有测试通过！环境配置完成")
        print("\n下一步操作:")
        print("1. 复制 env_example.txt 为 .env")
        print("2. 在 .env 文件中配置您的阿里云访问凭证")
        print("3. 运行 python quick_start.py 开始使用")
    else:
        print(f"\n⚠️  有 {total - passed} 项测试失败，请检查环境配置")
        print("\n常见解决方案:")
        print("1. 运行 pip install -r requirements.txt 安装依赖")
        print("2. 检查Python版本是否为3.8+")
        print("3. 确保所有文件都在正确位置")

if __name__ == "__main__":
    main()
