import json
import time
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime
from bailian_client import BailianClient
from config import Config

class ModelTester:
    """模型测试器"""
    
    def __init__(self):
        self.client = BailianClient()
        self.config = Config()
        self.test_results = []
        
    def test_single_prompt(self, prompt, model_name=None, **kwargs):
        """测试单个prompt"""
        try:
            start_time = time.time()
            
            # 构建消息
            messages = [{'role': 'user', 'content': prompt}]
            
            # 调用模型
            response = self.client.chat_completion(messages, model_name, **kwargs)
            
            end_time = time.time()
            response_time = end_time - start_time
            
            # 记录结果
            result = {
                'timestamp': datetime.now().isoformat(),
                'prompt': prompt,
                'response': response,
                'response_time': response_time,
                'model_name': model_name or self.config.MODEL_NAME,
                'max_tokens': kwargs.get('max_tokens', self.config.MAX_TOKENS),
                'temperature': kwargs.get('temperature', self.config.TEMPERATURE),
                'top_p': kwargs.get('top_p', self.config.TOP_P),
                'status': 'success'
            }
            
            self.test_results.append(result)
            return result
            
        except Exception as e:
            error_result = {
                'timestamp': datetime.now().isoformat(),
                'prompt': prompt,
                'response': str(e),
                'response_time': 0,
                'model_name': model_name or self.config.MODEL_NAME,
                'max_tokens': kwargs.get('max_tokens', self.config.MAX_TOKENS),
                'temperature': kwargs.get('temperature', self.config.TEMPERATURE),
                'top_p': kwargs.get('top_p', self.config.TOP_P),
                'status': 'error'
            }
            
            self.test_results.append(error_result)
            return error_result
    
    def test_parameter_combinations(self, prompts, parameter_sets):
        """测试不同参数组合"""
        all_results = []
        
        for params in parameter_sets:
            for prompt in prompts:
                result = self.test_single_prompt(prompt, **params)
                all_results.append(result)
                print(f"测试完成: {params} - {prompt[:50]}...")
                
                # 避免请求过于频繁
                time.sleep(1)
        
        return all_results
    
    def test_temperature_impact(self, prompt, temperatures=None):
        """测试温度参数对输出的影响"""
        if temperatures is None:
            temperatures = [0.1, 0.3, 0.5, 0.7, 0.9, 1.0]
            
        results = []
        for temp in temperatures:
            result = self.test_single_prompt(prompt, temperature=temp)
            results.append(result)
            time.sleep(1)
            
        return results
    
    def test_max_tokens_impact(self, prompt, max_tokens_list=None):
        """测试最大token数对输出的影响"""
        if max_tokens_list is None:
            max_tokens_list = [512, 1024, 2048, 4096]
            
        results = []
        for max_tokens in max_tokens_list:
            result = self.test_single_prompt(prompt, max_tokens=max_tokens)
            results.append(result)
            time.sleep(1)
            
        return results
    
    def generate_performance_report(self):
        """生成性能报告"""
        if not self.test_results:
            return "暂无测试结果"
            
        df = pd.DataFrame(self.test_results)
        
        # 成功和失败的统计
        success_count = len(df[df['status'] == 'success'])
        error_count = len(df[df['status'] == 'error'])
        
        # 响应时间统计
        successful_results = df[df['status'] == 'success']
        if not successful_results.empty:
            avg_response_time = successful_results['response_time'].mean()
            min_response_time = successful_results['response_time'].min()
            max_response_time = successful_results['response_time'].max()
        else:
            avg_response_time = min_response_time = max_response_time = 0
        
        report = {
            'total_tests': len(self.test_results),
            'success_count': success_count,
            'error_count': error_count,
            'success_rate': success_count / len(self.test_results) * 100,
            'avg_response_time': avg_response_time,
            'min_response_time': min_response_time,
            'max_response_time': max_response_time,
            'test_results': self.test_results
        }
        
        return report
    
    def export_results(self, filename=None):
        """导出测试结果"""
        if filename is None:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f"model_test_results_{timestamp}.json"
            
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(self.test_results, f, ensure_ascii=False, indent=2)
            
        print(f"测试结果已导出到: {filename}")
        return filename
    
    def create_performance_charts(self):
        """创建性能图表"""
        if not self.test_results:
            return None
            
        df = pd.DataFrame(self.test_results)
        successful_results = df[df['status'] == 'success']
        
        if successful_results.empty:
            return None
            
        charts = {}
        
        # 响应时间分布图
        fig_response_time = px.histogram(
            successful_results, 
            x='response_time', 
            title='响应时间分布',
            labels={'response_time': '响应时间(秒)', 'count': '频次'}
        )
        charts['response_time_distribution'] = fig_response_time
        
        # 参数影响图
        if len(successful_results) > 1:
            # 温度vs响应时间
            if 'temperature' in successful_results.columns:
                fig_temp_vs_time = px.scatter(
                    successful_results,
                    x='temperature',
                    y='response_time',
                    title='温度参数 vs 响应时间',
                    labels={'temperature': '温度', 'response_time': '响应时间(秒)'}
                )
                charts['temperature_vs_response_time'] = fig_temp_vs_time
            
            # 最大token数vs响应时间
            if 'max_tokens' in successful_results.columns:
                fig_tokens_vs_time = px.scatter(
                    successful_results,
                    x='max_tokens',
                    y='response_time',
                    title='最大Token数 vs 响应时间',
                    labels={'max_tokens': '最大Token数', 'response_time': '响应时间(秒)'}
                )
                charts['tokens_vs_response_time'] = fig_tokens_vs_time
        
        return charts
