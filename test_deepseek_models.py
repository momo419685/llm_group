#!/usr/bin/env python3
"""
测试DeepSeek可用模型
"""

import os
import sys
from pathlib import Path

# Add current directory to Python path
sys.path.insert(0, str(Path(__file__).parent))

def test_deepseek_models():
    """测试DeepSeek可用模型"""
    print("🔧 测试DeepSeek可用模型...")
    
    # 设置环境变量
    os.environ["LLM_PROVIDER"] = "deepseek"
    os.environ["DEEPSEEK_API_KEY"] = "sk-b4b96b729868492c9c2d288d7fa1e486"
    os.environ["DEEPSEEK_BASE_URL"] = "https://api.deepseek.com/v1"
    
    try:
        from langchain_openai import ChatOpenAI
        
        # 测试不同的模型名称
        models_to_test = [
            "deepseek-chat",
            "deepseek-v3",
            "deepseek-v3-thinking", 
            "deepseek-v3-nonthinking",
            "deepseek-coder",
            "deepseek-v2",
            "deepseek-v1"
        ]
        
        print("\n📋 测试模型列表:")
        for model in models_to_test:
            print(f"  - {model}")
        
        print("\n🧪 开始测试模型...")
        
        working_models = []
        failed_models = []
        
        for model in models_to_test:
            try:
                print(f"\n测试模型: {model}")
                
                # 创建LLM实例
                llm = ChatOpenAI(
                    model=model,
                    temperature=0,
                    openai_api_key=os.environ["DEEPSEEK_API_KEY"],
                    openai_api_base=os.environ["DEEPSEEK_BASE_URL"]
                )
                
                # 测试简单调用
                response = llm.invoke("Hello, what model are you?")
                print(f"✅ {model} - 工作正常")
                print(f"   响应: {response.content[:100]}...")
                working_models.append(model)
                
            except Exception as e:
                print(f"❌ {model} - 失败: {e}")
                failed_models.append(model)
        
        print("\n" + "="*50)
        print("📊 测试结果总结:")
        print(f"✅ 可用模型 ({len(working_models)}):")
        for model in working_models:
            print(f"  - {model}")
        
        print(f"\n❌ 不可用模型 ({len(failed_models)}):")
        for model in failed_models:
            print(f"  - {model}")
        
        return working_models, failed_models
        
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        return [], []

if __name__ == "__main__":
    print("🚀 开始测试DeepSeek可用模型...")
    
    working_models, failed_models = test_deepseek_models()
    
    if working_models:
        print(f"\n🎉 找到 {len(working_models)} 个可用模型！")
        print("💡 建议使用这些模型进行多模型配置")
    else:
        print("\n⚠️  没有找到可用的模型，请检查API配置")
