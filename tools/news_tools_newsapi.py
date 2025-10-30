"""
News Analysis Tools using NewsAPI.org

NewsAPI provides 100 API calls/day on free tier - 4x more than Alpha Vantage!
Register for free at: https://newsapi.org/register
"""

from langchain_core.tools import tool
import requests
import pandas as pd
from datetime import datetime, timedelta
import json
import os


def get_newsapi_key():
    """Get NewsAPI key from environment variables"""
    api_key = os.getenv("NEWSAPI_API_KEY")
    if not api_key:
        raise ValueError("NEWSAPI_API_KEY environment variable not set. Get your free key at https://newsapi.org/register")
    return api_key


@tool
def get_company_news(ticker: str, limit: int = 50) -> str:
    """
    Get company-specific news from NewsAPI.org.
    
    Args:
        ticker: Stock symbol (e.g., "AAPL")
        limit: Number of news articles to retrieve (default 50, max 100)
    
    Returns:
        JSON string containing news articles with title, description, url, published date, and source
    """
    try:
        api_key = get_newsapi_key()
        
        # NewsAPI Everything endpoint - search for company name and ticker
        url = "https://newsapi.org/v2/everything"
        
        # Calculate date range (last 30 days)
        to_date = datetime.now()
        from_date = to_date - timedelta(days=30)
        
        params = {
            "q": ticker,  # Search query (ticker symbol)
            "apiKey": api_key,
            "language": "en",
            "sortBy": "publishedAt",
            "pageSize": min(limit, 100),  # Max 100 per request
            "from": from_date.strftime("%Y-%m-%d"),
            "to": to_date.strftime("%Y-%m-%d")
        }
        
        response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()
        data = response.json()
        
        # Check for errors
        if data.get("status") != "ok":
            error_msg = data.get("message", "Unknown error")
            return json.dumps({"error": f"NewsAPI error: {error_msg}"})
        
        articles = data.get("articles", [])
        
        if not articles:
            return json.dumps({"error": f"No news found for {ticker}"})
        
        # Convert to DataFrame for processing
        df = pd.DataFrame(articles)
        
        # Select and rename relevant columns
        if 'publishedAt' in df.columns:
            df['publishedAt'] = pd.to_datetime(df['publishedAt'])
            df = df.sort_values('publishedAt', ascending=False)
        
        # Extract source name if it's a dict
        if 'source' in df.columns:
            df['source_name'] = df['source'].apply(lambda x: x.get('name', 'Unknown') if isinstance(x, dict) else str(x))
        
        # Select key columns
        relevant_columns = ['title', 'description', 'source_name', 'publishedAt', 'url', 'author']
        df_relevant = df[[col for col in relevant_columns if col in df.columns]]
        
        # Limit to requested number
        df_relevant = df_relevant.head(limit)
        
        return df_relevant.to_json(orient='records')
        
    except requests.exceptions.Timeout:
        return json.dumps({"error": f"Request timeout for {ticker} news"})
    except Exception as e:
        return json.dumps({"error": f"Error fetching company news for {ticker}: {str(e)}"})


@tool
def get_industry_news(limit: int = 50) -> str:
    """
    Get technology/stock market industry news from NewsAPI.org.
    
    Args:
        limit: Number of news articles to retrieve (default 50, max 100)
    
    Returns:
        JSON string containing general market/tech news articles
    """
    try:
        api_key = get_newsapi_key()
        
        # NewsAPI Top Headlines endpoint for business/technology
        url = "https://newsapi.org/v2/top-headlines"
        
        params = {
            "category": "business",
            "apiKey": api_key,
            "language": "en",
            "pageSize": min(limit, 100)
        }
        
        response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()
        data = response.json()
        
        if data.get("status") != "ok":
            error_msg = data.get("message", "Unknown error")
            return json.dumps({"error": f"NewsAPI error: {error_msg}"})
        
        articles = data.get("articles", [])
        
        if not articles:
            return json.dumps({"error": "No industry news found"})
        
        df = pd.DataFrame(articles)
        
        if 'publishedAt' in df.columns:
            df['publishedAt'] = pd.to_datetime(df['publishedAt'])
            df = df.sort_values('publishedAt', ascending=False)
        
        if 'source' in df.columns:
            df['source_name'] = df['source'].apply(lambda x: x.get('name', 'Unknown') if isinstance(x, dict) else str(x))
        
        relevant_columns = ['title', 'description', 'source_name', 'publishedAt', 'url', 'author']
        df_relevant = df[[col for col in relevant_columns if col in df.columns]]
        df_relevant = df_relevant.head(limit)
        
        return df_relevant.to_json(orient='records')
        
    except requests.exceptions.Timeout:
        return json.dumps({"error": "Request timeout for industry news"})
    except Exception as e:
        return json.dumps({"error": f"Error fetching industry news: {str(e)}"})


@tool
def get_macro_news(topic: str = "economy", limit: int = 50) -> str:
    """
    Get macroeconomic news from NewsAPI.org.
    
    Args:
        topic: Topic filter (default "economy")
        limit: Number of news articles to retrieve (default 50)
    
    Returns:
        JSON string containing macro/economic news articles
    """
    try:
        api_key = get_newsapi_key()
        
        # NewsAPI Everything endpoint for economic news
        url = "https://newsapi.org/v2/everything"
        
        # Calculate date range (last 7 days for macro news)
        to_date = datetime.now()
        from_date = to_date - timedelta(days=7)
        
        # Search terms for macro/economic news
        search_terms = "economy OR inflation OR interest rates OR fed OR federal reserve OR GDP"
        
        params = {
            "q": search_terms,
            "apiKey": api_key,
            "language": "en",
            "sortBy": "publishedAt",
            "pageSize": min(limit, 100),
            "from": from_date.strftime("%Y-%m-%d"),
            "to": to_date.strftime("%Y-%m-%d")
        }
        
        response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()
        data = response.json()
        
        if data.get("status") != "ok":
            error_msg = data.get("message", "Unknown error")
            return json.dumps({"error": f"NewsAPI error: {error_msg}"})
        
        articles = data.get("articles", [])
        
        if not articles:
            return json.dumps({"error": "No macro news found"})
        
        df = pd.DataFrame(articles)
        
        if 'publishedAt' in df.columns:
            df['publishedAt'] = pd.to_datetime(df['publishedAt'])
            df = df.sort_values('publishedAt', ascending=False)
        
        if 'source' in df.columns:
            df['source_name'] = df['source'].apply(lambda x: x.get('name', 'Unknown') if isinstance(x, dict) else str(x))
        
        relevant_columns = ['title', 'description', 'source_name', 'publishedAt', 'url', 'author']
        df_relevant = df[[col for col in relevant_columns if col in df.columns]]
        df_relevant = df_relevant.head(limit)
        
        return df_relevant.to_json(orient='records')
        
    except requests.exceptions.Timeout:
        return json.dumps({"error": "Request timeout for macro news"})
    except Exception as e:
        return json.dumps({"error": f"Error fetching macro news: {str(e)}"})

