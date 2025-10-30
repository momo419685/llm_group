#!/usr/bin/env python3
"""
Test FMP News Tools

This script tests if the FMP news tools are working correctly.
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))

from tools.news_tools_fmp import (
    get_company_news,
    get_industry_news,
    get_macro_news
)
import json


def test_fmp_news():
    """Test FMP news tools"""
    print("=" * 80)
    print("🧪 Testing FMP News Tools")
    print("=" * 80)
    
    # Test 1: Company News
    print("\n📰 Test 1: Fetching Company News for NVDA...")
    try:
        company_news = get_company_news.invoke({"ticker": "NVDA", "limit": 5})
        company_data = json.loads(company_news)
        
        if "error" in company_data:
            print(f"❌ Error: {company_data['error']}")
        else:
            print(f"✅ Success! Found {len(company_data)} articles")
            if len(company_data) > 0:
                print(f"   First article: {company_data[0].get('title', 'N/A')}")
    except Exception as e:
        print(f"❌ Exception: {str(e)}")
    
    # Test 2: Industry News
    print("\n📈 Test 2: Fetching Industry News...")
    try:
        industry_news = get_industry_news.invoke({"limit": 5})
        industry_data = json.loads(industry_news)
        
        if "error" in industry_data:
            print(f"❌ Error: {industry_data['error']}")
        else:
            print(f"✅ Success! Found {len(industry_data)} articles")
            if len(industry_data) > 0:
                print(f"   First article: {industry_data[0].get('title', 'N/A')}")
    except Exception as e:
        print(f"❌ Exception: {str(e)}")
    
    # Test 3: Macro News
    print("\n🌍 Test 3: Fetching Macro News...")
    try:
        macro_news = get_macro_news.invoke({"limit": 5})
        macro_data = json.loads(macro_news)
        
        if "error" in macro_data:
            print(f"❌ Error: {macro_data['error']}")
        else:
            print(f"✅ Success! Found {len(macro_data)} articles")
            if len(macro_data) > 0:
                print(f"   First article: {macro_data[0].get('title', 'N/A')}")
    except Exception as e:
        print(f"❌ Exception: {str(e)}")
    
    print("\n" + "=" * 80)
    print("✨ FMP News Tools Test Complete!")
    print("=" * 80)


if __name__ == "__main__":
    test_fmp_news()


