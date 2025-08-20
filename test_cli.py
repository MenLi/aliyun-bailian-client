#!/usr/bin/env python3
"""
百炼平台模型命令行测试工具
"""

import argparse
import json
import sys
from bailian_client import BailianClient
from model_tester import ModelTester

def main():
    parser = argparse.ArgumentParser(description='百炼平台模型测试工具')
    parser.add_argument('--prompt', '-p', type=str, help='测试提示词')
    parser.add_argument('--model', '-m', type=str, default='qwen-turbo', help='模型名称')
    parser.add_argument('--temperature', '-t', type=float, default=0.7, help='温度参数')
    parser.add_argument('--max-tokens', type=int, default=2048, help='最大token数')
    parser.add_argument('--top-p', type=float, default=0.9, help='Top P参数')
    parser.add_argument('--batch', '-b', action='store_true', help='批量测试模式')
    parser.add_argument('--input-file', '-i', type=str, help='批量测试输入文件')
    parser.add_argument('--output-file', '-o', type=str, help='输出结果文件')
    parser.add_argument('--compare', '-c', action='store_true', help='参数对比测试')
    parser.add_argument('--list-models', action='store_true', help='列出可用模型')
    
    args = parser.parse_args()
    
    try:
        client = BailianClient()
        
        # 列出可用模型
        if args.list_models:
            print("🔍 获取可用模型列表...")
            models = client.list_models()
            print(json.dumps(models, indent=2, ensure_ascii=False))
            return
        
        # 单次测试
        if args.prompt and not args.batch and not args.compare:
            print(f"🚀 开始单次推理测试...")
            print(f"模型: {args.model}")
            print(f"提示词: {args.prompt}")
            print(f"参数: temperature={args.temperature}, max_tokens={args.max_tokens}, top_p={args.top_p}")
            print("-" * 50)
            
            messages = [{'role': 'user', 'content': args.prompt}]
            response = client.chat_completion(
                messages,
                model_name=args.model,
                temperature=args.temperature,
                max_tokens=args.max_tokens,
                top_p=args.top_p
            )
            
            print("🤖 模型回复:")
            print(response)
            print("-" * 50)
            
            # 保存结果
            if args.output_file:
                result = {
                    'prompt': args.prompt,
                    'response': response,
                    'model': args.model,
                    'parameters': {
                        'temperature': args.temperature,
                        'max_tokens': args.max_tokens,
                        'top_p': args.top_p
                    }
                }
                with open(args.output_file, 'w', encoding='utf-8') as f:
                    json.dump(result, f, ensure_ascii=False, indent=2)
                print(f"💾 结果已保存到: {args.output_file}")
        
        # 批量测试
        elif args.batch:
            if not args.input_file:
                print("❌ 批量测试需要指定输入文件 (--input-file)")
                return
                
            print(f"📋 开始批量测试...")
            print(f"模型: {args.model}")
            print(f"输入文件: {args.input_file}")
            print("-" * 50)
            
            # 读取提示词
            try:
                with open(args.input_file, 'r', encoding='utf-8') as f:
                    prompts = [line.strip() for line in f if line.strip()]
            except FileNotFoundError:
                print(f"❌ 输入文件不存在: {args.input_file}")
                return
            
            # 创建测试器
            tester = ModelTester()
            results = []
            
            for i, prompt in enumerate(prompts, 1):
                print(f"测试进度: {i}/{len(prompts)} - {prompt[:50]}...")
                
                result = tester.test_single_prompt(
                    prompt,
                    model_name=args.model,
                    temperature=args.temperature,
                    max_tokens=args.max_tokens,
                    top_p=args.top_p
                )
                results.append(result)
            
            print(f"✅ 批量测试完成！共测试 {len(prompts)} 个提示词")
            
            # 显示统计信息
            successful = [r for r in results if r['status'] == 'success']
            print(f"成功: {len(successful)}")
            print(f"失败: {len(results) - len(successful)}")
            if successful:
                avg_time = sum(r['response_time'] for r in successful) / len(successful)
                print(f"平均响应时间: {avg_time:.2f}s")
            
            # 保存结果
            output_file = args.output_file or f"batch_test_results_{len(prompts)}_prompts.json"
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(results, f, ensure_ascii=False, indent=2)
            print(f"💾 结果已保存到: {output_file}")
        
        # 参数对比测试
        elif args.compare:
            if not args.prompt:
                print("❌ 参数对比测试需要指定提示词 (--prompt)")
                return
                
            print(f"🔬 开始参数对比测试...")
            print(f"模型: {args.model}")
            print(f"提示词: {args.prompt}")
            print("-" * 50)
            
            tester = ModelTester()
            
            # 测试不同温度值
            temperatures = [0.1, 0.5, 0.9, 1.5]
            print("测试不同温度值...")
            
            temp_results = []
            for temp in temperatures:
                print(f"  温度 {temp}: 测试中...")
                result = tester.test_single_prompt(
                    args.prompt,
                    model_name=args.model,
                    temperature=temp,
                    max_tokens=args.max_tokens,
                    top_p=args.top_p
                )
                temp_results.append(result)
            
            # 显示对比结果
            print("\n📊 温度参数对比结果:")
            for i, (temp, result) in enumerate(zip(temperatures, temp_results)):
                print(f"  温度 {temp}:")
                print(f"    状态: {result['status']}")
                if result['status'] == 'success':
                    print(f"    响应时间: {result['response_time']:.2f}s")
                    print(f"    回复: {result['response'][:100]}...")
                else:
                    print(f"    错误: {result['response']}")
                print()
            
            # 保存结果
            if args.output_file:
                comparison_result = {
                    'prompt': args.prompt,
                    'model': args.model,
                    'temperature_comparison': temp_results,
                    'parameters': {
                        'max_tokens': args.max_tokens,
                        'top_p': args.top_p
                    }
                }
                with open(args.output_file, 'w', encoding='utf-8') as f:
                    json.dump(comparison_result, f, ensure_ascii=False, indent=2)
                print(f"💾 对比结果已保存到: {args.output_file}")
        
        else:
            print("❌ 请指定测试模式或使用 --help 查看帮助")
            return
            
    except Exception as e:
        print(f"❌ 测试失败: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
