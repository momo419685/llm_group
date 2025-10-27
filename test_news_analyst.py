#!/usr/bin/env python3
"""
测试news_analyst_v2.py是否能正常工作
"""

import os
import sys
from pathlib import Path

# Add current directory to Python path
sys.path.insert(0, str(Path(__file__).parent))

def test_news_analyst():
    """测试news_analyst是否能正常导入和运行"""
    print("🔧 测试news_analyst_v2.py...")
    
    try:
        # 导入news_analyst
        from agent.news_analyst_v2 import create_news_analyst
        print("✅ news_analyst_v2.py 导入成功")
        
        # 创建模拟的LLM
        class MockLLM:
            def invoke(self, prompt):
                class MockResponse:
                    def __init__(self):
                        self.content = '''{
                            "analysis_summary": "Test news analysis completed successfully.",
                            "selected_news": [
                                {
                                    "headline": "Test News Article",
                                    "source": "Test Source",
                                    "sentiment": "neutral",
                                    "impact": "medium",
                                    "summary": "This is a test news article for validation."
                                }
                            ],
                            "sentiment_breakdown": {
                                "company_sentiment": "neutral",
                                "industry_sentiment": "neutral",
                                "macro_sentiment": "neutral"
                            },
                            "key_themes": ["Test Theme"],
                            "risk_factors": ["Test Risk"],
                            "overall_sentiment": "neutral",
                            "confidence_score": 0.8
                        }'''
                return MockResponse()
        
        # 创建news_analyst
        mock_llm = MockLLM()
        news_analyst = create_news_analyst(mock_llm)
        print("✅ news_analyst 创建成功")
        
        # 测试状态
        test_state = {
            "ticker": "NVDA",
            "date": "2025-06-01",
            "messages": []
        }
        
        print("🧪 测试news_analyst执行...")
        result = news_analyst(test_state)
        
        print("✅ news_analyst 执行成功")
        print(f"📊 返回结果包含: {list(result.keys())}")
        
        if "news_analysis" in result:
            print("✅ news_analysis 字段存在")
            # 解析JSON内容
            import json
            news_data = json.loads(result["news_analysis"])
            print(f"📰 新闻分析摘要: {news_data.get('analysis_summary', 'N/A')[:100]}...")
            print(f"📊 置信度: {news_data.get('confidence_score', 0):.2%}")
        else:
            print("❌ news_analysis 字段缺失")
        
        return True
        
    except Exception as e:
        print(f"❌ news_analyst测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    print("🚀 开始测试news_analyst_v2.py...")
    
    success = test_news_analyst()
    
    if success:
        print("\n🎉 news_analyst_v2.py 测试成功！")
        print("💡 现在可以尝试运行完整的分析流程")
    else:
        print("\n⚠️  news_analyst_v2.py 测试失败，需要进一步修复")
