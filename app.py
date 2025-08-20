import streamlit as st
import pandas as pd
import time
from bailian_client import BailianClient
from model_tester import ModelTester

# 页面配置
st.set_page_config(page_title="百炼平台模型测试", layout="wide")

# 标题
st.title("🤖 百炼平台小参数大模型推理测试工具")

# 侧边栏
with st.sidebar:
    st.header("⚙️ 配置")
    model_name = st.selectbox("模型", ["qwen-turbo", "qwen-plus"])
    temperature = st.slider("Temperature", 0.0, 2.0, 0.7)
    max_tokens = st.slider("Max Tokens", 128, 4096, 2048)
    
    test_mode = st.selectbox("测试模式", ["单次测试", "批量测试"])

# 主界面
if test_mode == "单次测试":
    st.header("📝 单次推理测试")
    
    prompt = st.text_area("输入提示词", height=150)
    
    if st.button("🚀 开始推理", type="primary"):
        if prompt.strip():
            with st.spinner("推理中..."):
                try:
                    client = BailianClient()
                    messages = [{'role': 'user', 'content': prompt}]
                    
                    start_time = time.time()
                    response = client.chat_completion(
                        messages, 
                        model_name=model_name,
                        temperature=temperature,
                        max_tokens=max_tokens
                    )
                    end_time = time.time()
                    
                    st.success("推理完成！")
                    
                    col1, col2 = st.columns([3, 1])
                    with col1:
                        st.subheader("🤖 模型回复")
                        st.write(response)
                    
                    with col2:
                        st.subheader("📊 性能")
                        st.metric("响应时间", f"{end_time - start_time:.2f}s")
                        st.metric("模型", model_name)
                        
                except Exception as e:
                    st.error(f"推理失败: {str(e)}")
        else:
            st.warning("请输入提示词")

elif test_mode == "批量测试":
    st.header("📋 批量测试")
    
    prompts_input = st.text_area("输入多个提示词（每行一个）", height=150)
    
    if st.button("🚀 开始批量测试", type="primary"):
        if prompts_input.strip():
            prompts = [p.strip() for p in prompts_input.split('\n') if p.strip()]
            
            tester = ModelTester()
            progress_bar = st.progress(0)
            
            results = []
            for i, prompt in enumerate(prompts):
                result = tester.test_single_prompt(
                    prompt,
                    model_name=model_name,
                    temperature=temperature,
                    max_tokens=max_tokens
                )
                results.append(result)
                progress_bar.progress((i + 1) / len(prompts))
                time.sleep(0.5)
            
            st.success(f"批量测试完成！共测试 {len(results)} 个提示词")
            
            df = pd.DataFrame(results)
            st.dataframe(df[['prompt', 'response', 'response_time', 'status']])

# 底部
st.markdown("---")
st.markdown("🤖 百炼平台模型测试工具 | 基于阿里云百炼平台API")
