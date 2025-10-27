#!/usr/bin/env python3
"""
DeepSeek模型测试脚本
"""

import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

def test_deepseek_connection():
    """测试DeepSeek连接"""
    
    print("=== DeepSeek连接测试 ===\n")
    
    # 检查配置
    provider = os.getenv("LLM_PROVIDER", "google")
    model = os.getenv("LLM_MODEL", "gemini-1.5-flash")
    api_key = os.getenv("DEEPSEEK_API_KEY")
    base_url = os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com/v1")
    
    print(f"Provider: {provider}")
    print(f"Model: {model}")
    print(f"Base URL: {base_url}")
    
    if not api_key:
        print("❌ DEEPSEEK_API_KEY not found in environment variables")
        print("请设置 DEEPSEEK_API_KEY 环境变量")
        return False
    
    print(f"✅ API Key: {api_key[:10]}...")
    
    # 测试连接
    try:
        from langchain_openai import ChatOpenAI
        
        # 创建DeepSeek客户端
        llm = ChatOpenAI(
            model="deepseek-chat",
            openai_api_key=api_key,
            openai_api_base=base_url,
            temperature=0
        )
        
        # 简单测试
        response = llm.invoke("你好，请简单介绍一下你自己。")
        print(f"✅ 连接成功！")
        print(f"响应: {response.content[:100]}...")
        
        return True
        
    except Exception as e:
        print(f"❌ 连接失败: {e}")
        return False

def test_trading_analysis():
    """测试交易分析功能"""
    
    print("\n=== 交易分析测试 ===\n")
    
    try:
        from simplified_tradingagents.trading_graph import create_trading_graph
        
        # 创建图
        graph = create_trading_graph(debug=True)
        
        print("✅ 图创建成功")
        print("开始分析测试...")
        
        # 分析测试（使用较小的数据集）
        result = graph.analyze("AAPL", "2024-01-15")
        
        print("✅ 分析完成")
        print(f"决策: {result.get('decision', 'N/A')}")
        print(f"置信度: {result.get('confidence', 0.0):.2f}")
        
        return True
        
    except Exception as e:
        print(f"❌ 分析失败: {e}")
        return False

def main():
    """主函数"""
    
    print("DeepSeek模型测试")
    print("=" * 50)
    
    # 测试连接
    if not test_deepseek_connection():
        print("\n❌ DeepSeek连接测试失败")
        print("请检查：")
        print("1. DEEPSEEK_API_KEY 是否正确设置")
        print("2. 网络连接是否正常")
        print("3. API密钥是否有效")
        return
    
    # 测试交易分析
    if not test_trading_analysis():
        print("\n❌ 交易分析测试失败")
        print("请检查：")
        print("1. 所有依赖是否正确安装")
        print("2. 配置文件是否正确")
        return
    
    print("\n🎉 所有测试通过！DeepSeek模型配置成功！")

if __name__ == "__main__":
    main()
