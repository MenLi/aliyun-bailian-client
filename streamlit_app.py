import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import json
import time

from bailian_client import BailianClient
from model_tester import ModelTester
from config import Config

# 页面配置
st.set_page_config(
    page_title="百炼平台模型测试工具",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 标题
st.title("🤖 百炼平台小参数大模型推理测试工具")
st.markdown("---")

# 侧边栏配置
with st.sidebar:
    st.header("⚙️ 配置设置")
    
    # 模型选择
    model_name = st.selectbox(
        "选择模型",
        ["qwen-turbo", "qwen-plus", "qwen-max", "qwen-max-longcontext"],
        index=0
    )
    
    # 参数设置
    st.subheader("模型参数")
    temperature = st.slider("Temperature", 0.0, 2.0, 0.7, 0.1)
    max_tokens = st.slider("Max Tokens", 128, 8192, 2048, 128)
    top_p = st.slider("Top P", 0.0, 1.0, 0.9, 0.1)
    
    # 测试设置
    st.subheader("测试设置")
    test_mode = st.selectbox(
        "测试模式",
        ["单次测试", "批量测试", "参数对比测试"]
    )
    
    if test_mode == "批量测试":
        batch_size = st.number_input("批量大小", 1, 20, 5)
    
    if test_mode == "参数对比测试":
        compare_param = st.selectbox("对比参数", ["Temperature", "Max Tokens", "Top P"])
        if compare_param == "Temperature":
            param_values = st.multiselect(
                "选择温度值",
                [0.1, 0.3, 0.5, 0.7, 0.9, 1.0, 1.2, 1.5, 2.0],
                default=[0.1, 0.5, 0.9, 1.5]
            )
        elif compare_param == "Max Tokens":
            param_values = st.multiselect(
                "选择Token数",
                [512, 1024, 2048, 4096, 8192],
                default=[1024, 2048, 4096]
            )
        else:  # Top P
            param_values = st.multiselect(
                "选择Top P值",
                [0.1, 0.3, 0.5, 0.7, 0.9, 1.0],
                default=[0.3, 0.7, 0.9]
            )

# 主界面
if test_mode == "单次测试":
    st.header("📝 单次推理测试")
    
    # 输入区域
    col1, col2 = st.columns([2, 1])
    
    with col1:
        prompt = st.text_area(
            "输入提示词",
            height=200,
            placeholder="请输入您想要测试的提示词..."
        )
        
        if st.button("🚀 开始推理", type="primary", use_container_width=True):
            if prompt.strip():
                with st.spinner("正在推理中..."):
                    try:
                        client = BailianClient()
                        messages = [{'role': 'user', 'content': prompt}]
                        
                        start_time = time.time()
                        response = client.chat_completion(
                            messages, 
                            model_name=model_name,
                            temperature=temperature,
                            max_tokens=max_tokens,
                            top_p=top_p
                        )
                        end_time = time.time()
                        
                        # 显示结果
                        st.success("推理完成！")
                        
                        col_result1, col_result2 = st.columns([3, 1])
                        with col_result1:
                            st.subheader("🤖 模型回复")
                            st.write(response)
                        
                        with col_result2:
                            st.subheader("📊 性能指标")
                            st.metric("响应时间", f"{end_time - start_time:.2f}s")
                            st.metric("模型", model_name)
                            st.metric("温度", temperature)
                            st.metric("最大Token", max_tokens)
                            
                    except Exception as e:
                        st.error(f"推理失败: {str(e)}")
            else:
                st.warning("请输入提示词")
    
    with col2:
        st.subheader("💡 示例提示词")
        examples = [
            "请介绍一下人工智能的发展历程",
            "写一首关于春天的诗",
            "解释什么是机器学习",
            "如何提高工作效率？"
        ]
        
        for i, example in enumerate(examples):
            if st.button(f"示例 {i+1}", key=f"example_{i}"):
                st.session_state.prompt = example
                st.rerun()

elif test_mode == "批量测试":
    st.header("📋 批量推理测试")
    
    # 批量输入
    prompts_input = st.text_area(
        "输入多个提示词（每行一个）",
        height=150,
        placeholder="提示词1\n提示词2\n提示词3\n..."
    )
    
    if st.button("🚀 开始批量测试", type="primary", use_container_width=True):
        if prompts_input.strip():
            prompts = [p.strip() for p in prompts_input.split('\n') if p.strip()]
            
            if len(prompts) > batch_size:
                st.warning(f"提示词数量({len(prompts)})超过批量大小({batch_size})，将分批处理")
                prompts = prompts[:batch_size]
            
            # 创建测试器
            tester = ModelTester()
            
            # 进度条
            progress_bar = st.progress(0)
            status_text = st.empty()
            
            results = []
            for i, prompt in enumerate(prompts):
                status_text.text(f"正在测试: {prompt[:50]}...")
                
                result = tester.test_single_prompt(
                    prompt,
                    model_name=model_name,
                    temperature=temperature,
                    max_tokens=max_tokens,
                    top_p=top_p
                )
                results.append(result)
                
                progress_bar.progress((i + 1) / len(prompts))
                time.sleep(0.5)  # 避免请求过快
            
            # 显示结果
            st.success(f"批量测试完成！共测试 {len(results)} 个提示词")
            
            # 结果表格
            df = pd.DataFrame(results)
            st.subheader("📊 测试结果")
            st.dataframe(df[['prompt', 'response', 'response_time', 'status']], use_container_width=True)
            
            # 性能统计
            if not df.empty:
                successful = df[df['status'] == 'success']
                if not successful.empty:
                    col1, col2, col3, col4 = st.columns(4)
                    with col1:
                        st.metric("总测试数", len(df))
                    with col2:
                        st.metric("成功数", len(successful))
                    with col3:
                        st.metric("成功率", f"{len(successful)/len(df)*100:.1f}%")
                    with col4:
                        st.metric("平均响应时间", f"{successful['response_time'].mean():.2f}s")
            
            # 导出结果
            if st.button("💾 导出结果"):
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
                filename = f"batch_test_results_{timestamp}.json"
                
                with open(filename, 'w', encoding='utf-8') as f:
                    json.dump(results, f, ensure_ascii=False, indent=2)
                
                st.success(f"结果已导出到: {filename}")

elif test_mode == "参数对比测试":
    st.header("🔬 参数对比测试")
    
    # 对比提示词
    compare_prompt = st.text_area(
        "输入对比测试的提示词",
        height=100,
        placeholder="请输入一个提示词来测试不同参数的效果..."
    )
    
    if st.button("🚀 开始参数对比测试", type="primary", use_container_width=True):
        if compare_prompt.strip() and param_values:
            # 创建测试器
            tester = ModelTester()
            
            # 进度条
            progress_bar = st.progress(0)
            status_text = st.empty()
            
            results = []
            for i, param_value in enumerate(param_values):
                status_text.text(f"正在测试 {compare_param}: {param_value}")
                
                # 构建参数
                test_params = {
                    'temperature': temperature,
                    'max_tokens': max_tokens,
                    'top_p': top_p
                }
                
                # 更新对比参数
                if compare_param == "Temperature":
                    test_params['temperature'] = param_value
                elif compare_param == "Max Tokens":
                    test_params['max_tokens'] = param_value
                else:  # Top P
                    test_params['top_p'] = param_value
                
                result = tester.test_single_prompt(
                    compare_prompt,
                    model_name=model_name,
                    **test_params
                )
                results.append(result)
                
                progress_bar.progress((i + 1) / len(param_values))
                time.sleep(1)  # 避免请求过快
            
            # 显示结果
            st.success(f"参数对比测试完成！")
            
            # 结果对比
            col1, col2 = st.columns([1, 1])
            
            with col1:
                st.subheader("📊 参数对比结果")
                for i, result in enumerate(results):
                    with st.expander(f"{compare_param}: {param_values[i]}"):
                        st.write(f"**响应:** {result['response']}")
                        st.write(f"**响应时间:** {result['response_time']:.2f}s")
                        st.write(f"**状态:** {result['status']}")
            
            with col2:
                st.subheader("📈 性能对比")
                if results:
                    df = pd.DataFrame(results)
                    successful = df[df['status'] == 'success']
                    
                    if not successful.empty:
                        # 创建对比图表
                        if compare_param == "Temperature":
                            x_col = 'temperature'
                        elif compare_param == "Max Tokens":
                            x_col = 'max_tokens'
                        else:
                            x_col = 'top_p'
                        
                        fig = px.line(
                            successful,
                            x=x_col,
                            y='response_time',
                            title=f'{compare_param} vs 响应时间',
                            markers=True
                        )
                        st.plotly_chart(fig, use_container_width=True)
            
            # 导出结果
            if st.button("💾 导出对比结果"):
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
                filename = f"parameter_comparison_{timestamp}.json"
                
                with open(filename, 'w', encoding='utf-8') as f:
                    json.dump(results, f, ensure_ascii=False, indent=2)
                
                st.success(f"结果已导出到: {filename}")

# 底部信息
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666;'>
    <p>🤖 百炼平台模型测试工具 | 基于阿里云百炼平台API</p>
    <p>支持多种测试模式，帮助您深入了解模型性能和参数影响</p>
</div>
""", unsafe_allow_html=True)
