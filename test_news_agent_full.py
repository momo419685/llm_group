#!/usr/bin/env python3
"""
Full News Agent Test

This script tests the complete News Agent workflow with a real analysis.
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))

from agent.news_analyst_v2 import create_news_analyst
from langchain_openai import ChatOpenAI
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


def test_news_agent_full():
    """Test the full News Agent workflow"""
    print("=" * 80)
    print("🧪 Testing Full News Agent Workflow")
    print("=" * 80)
    
    # Check configuration
    deepseek_key = os.getenv("DEEPSEEK_API_KEY")
    av_key = os.getenv("ALPHA_VANTAGE_API_KEY")
    
    print(f"\n✅ DeepSeek API Key: {deepseek_key[:10]}..." if deepseek_key else "\n❌ DeepSeek API Key not found")
    print(f"✅ Alpha Vantage API Key: {av_key[:10]}..." if av_key else "❌ Alpha Vantage API Key not found")
    
    if not deepseek_key or not av_key:
        print("\n❌ Missing API keys. Please check your .env file.")
        return False
    
    # Create LLM instance
    print("\n🤖 Creating DeepSeek LLM instance...")
    llm = ChatOpenAI(
        model="deepseek-chat",
        openai_api_key=deepseek_key,
        openai_api_base="https://api.deepseek.com/v1",
        temperature=0
    )
    print("✅ LLM instance created")
    
    # Create News Agent
    print("\n📰 Creating News Agent...")
    news_agent = create_news_analyst(llm)
    print("✅ News Agent created")
    
    # Create test state
    test_state = {
        "ticker": "NVDA",
        "date": "2025-10-29",
        "messages": []
    }
    
    print(f"\n🔍 Running News Analysis for {test_state['ticker']} on {test_state['date']}...")
    print("⏳ This may take 30-60 seconds (fetching news from 3 sources + LLM analysis)...")
    
    try:
        result = news_agent(test_state)
        
        if "news_analysis" in result:
            import json
            analysis = json.loads(result["news_analysis"])
            
            print("\n" + "=" * 80)
            print("✅ NEWS ANALYSIS COMPLETE!")
            print("=" * 80)
            
            print(f"\n📊 Analysis Summary:")
            print(f"   {analysis.get('analysis_summary', 'N/A')}")
            
            print(f"\n📰 Selected News Articles: {len(analysis.get('selected_news', []))}")
            if analysis.get('selected_news'):
                print(f"   Top article: {analysis['selected_news'][0].get('headline', 'N/A')}")
            
            print(f"\n💭 Overall Sentiment: {analysis.get('overall_sentiment', 'N/A').upper()}")
            print(f"📈 Confidence Score: {analysis.get('confidence_score', 0):.2f}")
            
            print(f"\n🎯 Key Themes:")
            for theme in analysis.get('key_themes', [])[:3]:
                print(f"   • {theme}")
            
            print(f"\n⚠️  Risk Factors:")
            for risk in analysis.get('risk_factors', [])[:3]:
                print(f"   • {risk}")
            
            print("\n" + "=" * 80)
            print("🎉 Full News Agent test PASSED!")
            print("=" * 80)
            return True
        else:
            print("\n❌ No news_analysis in result")
            print(f"Result keys: {result.keys()}")
            return False
            
    except Exception as e:
        print(f"\n❌ Error during analysis: {str(e)}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == "__main__":
    success = test_news_agent_full()
    sys.exit(0 if success else 1)


