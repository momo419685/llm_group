#!/usr/bin/env python3
"""
直接测试DeepSeek模型调用
"""

import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

def test_deepseek_direct():
    """直接测试DeepSeek模型"""
    
    print("=== 直接测试DeepSeek模型 ===\n")
    
    try:
        from langchain_openai import ChatOpenAI
        
        # 创建DeepSeek客户端
        llm = ChatOpenAI(
            model="deepseek-chat",
            openai_api_key=os.getenv("DEEPSEEK_API_KEY"),
            openai_api_base=os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com/v1"),
            temperature=0
        )
        
        print("✅ DeepSeek客户端创建成功")
        
        # 简单测试
        response = llm.invoke("请用中文回答：你是谁？")
        print(f"✅ DeepSeek响应: {response.content}")
        
        # 测试JSON输出
        json_prompt = """请以JSON格式回答以下问题：
{
  "model_name": "你使用的模型名称",
  "response_language": "回答语言",
  "test_result": "测试结果"
}"""
        
        json_response = llm.invoke(json_prompt)
        print(f"✅ JSON测试: {json_response.content[:200]}...")
        
        return True
        
    except Exception as e:
        print(f"❌ DeepSeek测试失败: {e}")
        return False

def test_trading_graph_llm():
    """测试TradingGraph中的LLM"""
    
    print("\n=== 测试TradingGraph中的LLM ===\n")
    
    try:
        from trading_graph import create_llm
        from config import LLM_PROVIDER, LLM_MODEL, DEEPSEEK_API_KEY, DEEPSEEK_BASE_URL
        
        print(f"Provider: {LLM_PROVIDER}")
        print(f"Model: {LLM_MODEL}")
        print(f"API Key: {DEEPSEEK_API_KEY[:10]}...")
        print(f"Base URL: {DEEPSEEK_BASE_URL}")
        
        # 创建LLM
        llm = create_llm(
            provider=LLM_PROVIDER,
            model=LLM_MODEL,
            temperature=0,
            api_key=DEEPSEEK_API_KEY,
            base_url=DEEPSEEK_BASE_URL
        )
        
        print("✅ TradingGraph LLM创建成功")
        
        # 测试
        response = llm.invoke("你是谁？请用中文回答。")
        print(f"✅ TradingGraph LLM响应: {response.content}")
        
        return True
        
    except Exception as e:
        print(f"❌ TradingGraph LLM测试失败: {e}")
        return False

def main():
    """主函数"""
    
    print("DeepSeek直接测试")
    print("=" * 50)
    
    # 测试直接调用
    if test_deepseek_direct():
        print("\n✅ 直接DeepSeek调用成功")
    else:
        print("\n❌ 直接DeepSeek调用失败")
        return
    
    # 测试TradingGraph中的LLM
    if test_trading_graph_llm():
        print("\n✅ TradingGraph LLM调用成功")
    else:
        print("\n❌ TradingGraph LLM调用失败")
        return
    
    print("\n🎉 所有测试通过！DeepSeek模型正常工作！")

if __name__ == "__main__":
    main()

