import os
import requests
import pandas as pd
import json
from datetime import datetime
from io import StringIO
from langchain_core.tools import tool

# Load environment variables from config
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from config import ALPHA_VANTAGE_API_KEY

# Alpha Vantage API configuration
ALPHA_VANTAGE_BASE_URL = "https://www.alphavantage.co/query"

# Custom exception for rate limiting
class AlphaVantageRateLimitError(Exception):
    """Raised when Alpha Vantage API rate limit is exceeded"""
    pass

def get_api_key():
    """Get Alpha Vantage API key from environment variables"""
    api_key = ALPHA_VANTAGE_API_KEY
    if not api_key:
        raise ValueError("ALPHA_VANTAGE_API_KEY environment variable not set. Please add it to your .env file.")
    return api_key

def format_datetime_for_api(dt):
    """Format datetime for Alpha Vantage API"""
    return dt.strftime("%Y%m%dT%H%M%S")

def _make_api_request(function, params):
    """Make API request to Alpha Vantage with error handling"""
    api_key = get_api_key()
    params["apikey"] = api_key
    
    try:
        response = requests.get(ALPHA_VANTAGE_BASE_URL, params=params, timeout=30)
        response.raise_for_status()
        
        # Check for rate limiting
        if "Thank you for using Alpha Vantage! Our standard API call frequency is 25 requests per day" in response.text:
            raise AlphaVantageRateLimitError("Alpha Vantage API rate limit exceeded. Please try again later.")
        
        return response.text
        
    except requests.exceptions.RequestException as e:
        raise Exception(f"API request failed: {str(e)}")
    except AlphaVantageRateLimitError:
        raise
    except Exception as e:
        raise Exception(f"Unexpected error: {str(e)}")


@tool  # <-- FIX 1: Add the decorator
def get_company_news(ticker: str, limit: int = 50) -> str:
    """
    Get company-specific news from Alpha Vantage using its ticker symbol.
    This tool provides news articles directly related to the company.

    Args:
        ticker: The stock symbol (e.g., "IBM")
        limit: The number of news articles to retrieve (default 50)

    Returns:
        A JSON string list of news articles.
    """
    
    params = {
        "function": "NEWS_SENTIMENT",
        "symbol": ticker,
        "limit": limit  # <-- FIX 3: Use the 'limit' parameter
    }

    try:
        response_text = _make_api_request("NEWS_SENTIMENT", params)
        
        # This part of your logic is a bit complex. Alpha Vantage
        # returns JSON for NEWS_SENTIMENT, not CSV.
        # Let's simplify the parsing.
        
        response_json = json.loads(response_text)
        
        if "feed" not in response_json:
            return json.dumps({"error": "No news feed found in API response.", "response": response_json})

        feed_data = response_json.get("feed", [])
        
        # Convert to DataFrame for easy processing
        df = pd.DataFrame(feed_data)
        
        # Ensure 'time_published' exists before sorting
        if 'time_published' in df.columns:
            df['time_published'] = pd.to_datetime(df['time_published'], format="%Y%m%dT%H%M%S")
            df = df.sort_values('time_published', ascending=False)
        
        # Select key columns for the LLM to reduce noise
        relevant_columns = ['title', 'summary', 'source', 'time_published', 'overall_sentiment_score', 'overall_sentiment_label']
        df_relevant = df[[col for col in relevant_columns if col in df.columns]]

        return df_relevant.to_json(orient='records')  # <-- FIX 2: Return JSON
        
    except AlphaVantageRateLimitError as e:
        return json.dumps({"error": str(e)})
    except Exception as e:
        return json.dumps({"error": f"Error fetching company news for {ticker}: {str(e)}"})
@tool  # 1. ADD THE DECORATOR
def get_industry_news(limit: int = 50) -> str:
    """
    Get industry-specific news from Alpha Vantage for the TECHNOLOGY sector.
    This tool is hard-coded to only fetch news for the "technology" topic.

    Args:
        limit: The number of news articles to retrieve (default 50).

    Returns:
        A JSON string list of news articles.
    """
    
    # This is the main change: 'topics' is now hard-coded.
    params = {
        "function": "NEWS_SENTIMENT",
        "topics": "technology",  # <-- CRITICAL FIX: Hard-coded to your focus
        "limit": limit
    }

    try:
        response_text = _make_api_request("NEWS_SENTIMENT", params)
        
        # 3. FIX: Parse JSON, not CSV
        response_json = json.loads(response_text) 

        if "feed" not in response_json:
            return json.dumps({"error": "No news feed found in API response.", "response": response_json})

        feed_data = response_json.get("feed", [])
        df = pd.DataFrame(feed_data)
        
        # Clean up the data for the LLM
        if 'time_published' in df.columns:
            df['time_published'] = pd.to_datetime(df['time_published'], format="%Y%m%dT%H%M%S")
            df = df.sort_values('time_published', ascending=False)
        
        relevant_columns = ['title', 'summary', 'source', 'time_published', 'overall_sentiment_score', 'overall_sentiment_label']
        df_relevant = df[[col for col in relevant_columns if col in df.columns]]

        # 2. FIX: Return JSON
        return df_relevant.to_json(orient='records') 

    except AlphaVantageRateLimitError as e:
        return json.dumps({"error": str(e)})
    except Exception as e:
        return json.dumps({"error": f"Error fetching technology news: {str(e)}"})

@tool  # <-- FIX 1: Add the decorator
def get_macro_news(topic: str = "ECONOMY_MACRO", limit: int = 50) -> str:
    """
    Get macroeconomic news from Alpha Vantage based on a topic.
    This tool provides broad economic news.

    Args:
        topic: The topic to fetch (default "ECONOMY_MACRO"). 
               Other options include "FINANCIAL_MARKETS", "REAL_ESTATE", etc.
        limit: The number of news articles to retrieve (default 50)

    Returns:
        A JSON string list of news articles.
    """
    
    params = {
        "function": "NEWS_SENTIMENT",
        "topics": topic,  # <-- CRITICAL FIX: Use 'topics', not 'symbol'
        "limit": limit
    }

    try:
        response_text = _make_api_request("NEWS_SENTIMENT", params)
        response_json = json.loads(response_text)

        if "feed" not in response_json:
            return json.dumps({"error": "No news feed found in API response.", "response": response_json})

        feed_data = response_json.get("feed", [])
        df = pd.DataFrame(feed_data)
        
        if 'time_published' in df.columns:
            df['time_published'] = pd.to_datetime(df['time_published'], format="%Y%m%dT%H%M%S")
            df = df.sort_values('time_published', ascending=False)
        
        relevant_columns = ['title', 'summary', 'source', 'time_published', 'overall_sentiment_score', 'overall_sentiment_label']
        df_relevant = df[[col for col in relevant_columns if col in df.columns]]

        return df_relevant.to_json(orient='records') # <-- FIX 2: Return JSON

    except AlphaVantageRateLimitError as e:
        return json.dumps({"error": str(e)})
    except Exception as e:
        return json.dumps({"error": f"Error fetching macro news for topic {topic}: {str(e)}"})