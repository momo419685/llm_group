#!/usr/bin/env python3
"""
Test Alpha Vantage News Tools

This script tests if the Alpha Vantage news tools are working correctly.
You need to set ALPHA_VANTAGE_API_KEY in your .env file.
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))

from tools.news_tools_alphavantage import (
    get_company_news,
    get_industry_news,
    get_macro_news
)
import json
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


def test_alpha_vantage_news():
    """Test Alpha Vantage news tools"""
    print("=" * 80)
    print("🧪 Testing Alpha Vantage News Tools")
    print("=" * 80)
    
    # Check if API key is set
    api_key = os.getenv("ALPHA_VANTAGE_API_KEY")
    if not api_key:
        print("\n❌ ALPHA_VANTAGE_API_KEY not found in .env file")
        print("\n📝 To fix this:")
        print("1. Get a free API key from: https://www.alphavantage.co/support/#api-key")
        print("2. Add it to your .env file:")
        print("   ALPHA_VANTAGE_API_KEY=your_key_here")
        print("\nSee ALPHA_VANTAGE_SETUP.md for detailed instructions.")
        return False
    
    print(f"\n✅ Alpha Vantage API Key found: {api_key[:10]}...")
    
    # Test 1: Company News
    print("\n📰 Test 1: Fetching Company News for NVDA...")
    try:
        company_news = get_company_news.invoke({"ticker": "NVDA", "limit": 5})
        company_data = json.loads(company_news)
        
        if "error" in company_data:
            print(f"❌ Error: {company_data['error']}")
            return False
        else:
            print(f"✅ Success! Found {len(company_data)} articles")
            if len(company_data) > 0:
                print(f"   First article: {company_data[0].get('title', 'N/A')}")
                print(f"   Published: {company_data[0].get('time_published', 'N/A')}")
    except Exception as e:
        print(f"❌ Exception: {str(e)}")
        return False
    
    # Test 2: Industry News
    print("\n📈 Test 2: Fetching Industry News (Technology)...")
    try:
        industry_news = get_industry_news.invoke({"limit": 5})
        industry_data = json.loads(industry_news)
        
        if "error" in industry_data:
            print(f"❌ Error: {industry_data['error']}")
            return False
        else:
            print(f"✅ Success! Found {len(industry_data)} articles")
            if len(industry_data) > 0:
                print(f"   First article: {industry_data[0].get('title', 'N/A')}")
    except Exception as e:
        print(f"❌ Exception: {str(e)}")
        return False
    
    # Test 3: Macro News
    print("\n🌍 Test 3: Fetching Macro News...")
    try:
        macro_news = get_macro_news.invoke({"limit": 5})
        macro_data = json.loads(macro_news)
        
        if "error" in macro_data:
            print(f"❌ Error: {macro_data['error']}")
            return False
        else:
            print(f"✅ Success! Found {len(macro_data)} articles")
            if len(macro_data) > 0:
                print(f"   First article: {macro_data[0].get('title', 'N/A')}")
    except Exception as e:
        print(f"❌ Exception: {str(e)}")
        return False
    
    print("\n" + "=" * 80)
    print("✨ All tests passed! Alpha Vantage News Tools are working correctly.")
    print("=" * 80)
    print("\n💡 Note: Alpha Vantage free tier allows 25 API calls per day.")
    print("   Each analysis uses 3 calls (company, industry, macro).")
    return True


if __name__ == "__main__":
    success = test_alpha_vantage_news()
    sys.exit(0 if success else 1)

