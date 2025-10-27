#!/usr/bin/env python3
"""
测试模型配置的脚本
"""

import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

def test_model_config():
    """测试模型配置是否正确"""
    
    print("=== 模型配置测试 ===\n")
    
    # 检查环境变量
    llm_provider = os.getenv("LLM_PROVIDER", "google")
    llm_model = os.getenv("LLM_MODEL", "gemini-1.5-flash")
    supervisor_model = os.getenv("SUPERVISOR_MODEL", "gemini-1.5-pro")
    
    print(f"LLM Provider: {llm_provider}")
    print(f"LLM Model: {llm_model}")
    print(f"Supervisor Model: {supervisor_model}")
    
    # 检查API密钥
    if llm_provider.lower() == "google":
        api_key = os.getenv("GOOGLE_GENAI_API_KEY")
        if api_key:
            print(f"✅ Google API Key: {api_key[:10]}...")
        else:
            print("❌ Google API Key not found")
    elif llm_provider.lower() == "openai":
        api_key = os.getenv("OPENAI_API_KEY")
        if api_key:
            print(f"✅ OpenAI API Key: {api_key[:10]}...")
        else:
            print("❌ OpenAI API Key not found")
    elif llm_provider.lower() == "anthropic":
        api_key = os.getenv("ANTHROPIC_API_KEY")
        if api_key:
            print(f"✅ Anthropic API Key: {api_key[:10]}...")
        else:
            print("❌ Anthropic API Key not found")
    elif llm_provider.lower() == "deepseek":
        api_key = os.getenv("DEEPSEEK_API_KEY")
        base_url = os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com/v1")
        if api_key:
            print(f"✅ DeepSeek API Key: {api_key[:10]}...")
            print(f"✅ DeepSeek Base URL: {base_url}")
        else:
            print("❌ DeepSeek API Key not found")
    
    print("\n=== 配置完成 ===")
    print("要更换模型，请修改 .env 文件中的以下变量：")
    print("- LLM_PROVIDER: google, openai, anthropic, deepseek")
    print("- LLM_MODEL: 你选择的模型名称")
    print("- SUPERVISOR_MODEL: 监督者模型名称")
    print("- 相应的API密钥")
    print("\nDeepSeek配置示例：")
    print("LLM_PROVIDER=deepseek")
    print("LLM_MODEL=deepseek-chat")
    print("SUPERVISOR_MODEL=deepseek-chat")
    print("DEEPSEEK_API_KEY=your_api_key_here")

if __name__ == "__main__":
    test_model_config()
