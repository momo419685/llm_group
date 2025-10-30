"""
News Analysis Tools using Financial Modeling Prep (FMP) API

This module provides tools for fetching news data using FMP instead of Alpha Vantage.
FMP offers 250 API calls/day on free tier and provides comprehensive financial news.
"""

from langchain_core.tools import tool
import requests
import pandas as pd
from datetime import datetime, timedelta
import json
from config import FMP_API_KEY, FMP_TIMEOUT


@tool
def get_company_news(ticker: str, limit: int = 50) -> str:
    """
    Get company-specific news from Financial Modeling Prep.
    
    Args:
        ticker: Stock symbol (e.g., "AAPL")
        limit: Number of news articles to retrieve (default 50, max 1000)
    
    Returns:
        JSON string containing news articles with title, text, url, published date, and sentiment
    """
    try:
        # FMP v3 Stock News endpoint
        url = f"https://financialmodelingprep.com/api/v3/stock_news"
        params = {
            "tickers": ticker,
            "limit": min(limit, 1000),  # FMP max is 1000
            "apikey": FMP_API_KEY
        }
        
        response = requests.get(url, params=params, timeout=FMP_TIMEOUT)
        response.raise_for_status()
        data = response.json()
        
        # Check for errors
        if isinstance(data, dict) and "Error Message" in data:
            return json.dumps({"error": f"Error fetching news for {ticker}: {data['Error Message']}"})
        
        if not data or not isinstance(data, list):
            return json.dumps({"error": f"No news found for {ticker}"})
        
        # Convert to DataFrame for processing
        df = pd.DataFrame(data)
        
        # Select and rename relevant columns
        if 'publishedDate' in df.columns:
            df['publishedDate'] = pd.to_datetime(df['publishedDate'])
            df = df.sort_values('publishedDate', ascending=False)
        
        # Select key columns
        relevant_columns = ['title', 'text', 'site', 'publishedDate', 'url']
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
    Get general stock market news from Financial Modeling Prep.
    This provides industry-wide context.
    
    Args:
        limit: Number of news articles to retrieve (default 50, max 1000)
    
    Returns:
        JSON string containing general market news articles
    """
    try:
        # FMP v4 General News endpoint (no ticker filter = industry/market news)
        url = f"https://financialmodelingprep.com/api/v4/general_news"
        params = {
            "limit": min(limit, 1000),
            "apikey": FMP_API_KEY
        }
        
        response = requests.get(url, params=params, timeout=FMP_TIMEOUT)
        response.raise_for_status()
        data = response.json()
        
        if isinstance(data, dict) and "Error Message" in data:
            return json.dumps({"error": f"Error fetching industry news: {data['Error Message']}"})
        
        if not data or not isinstance(data, list):
            return json.dumps({"error": "No industry news found"})
        
        df = pd.DataFrame(data)
        
        if 'publishedDate' in df.columns:
            df['publishedDate'] = pd.to_datetime(df['publishedDate'])
            df = df.sort_values('publishedDate', ascending=False)
        
        relevant_columns = ['title', 'text', 'site', 'publishedDate', 'url']
        df_relevant = df[[col for col in relevant_columns if col in df.columns]]
        df_relevant = df_relevant.head(limit)
        
        return df_relevant.to_json(orient='records')
        
    except requests.exceptions.Timeout:
        return json.dumps({"error": "Request timeout for industry news"})
    except Exception as e:
        return json.dumps({"error": f"Error fetching industry news: {str(e)}"})


@tool
def get_macro_news(topic: str = "ECONOMY_MACRO", limit: int = 50) -> str:
    """
    Get macroeconomic and market news from Financial Modeling Prep.
    
    Args:
        topic: Topic filter (not directly supported by FMP, so we use general news)
        limit: Number of news articles to retrieve (default 50)
    
    Returns:
        JSON string containing macro/market news articles
    """
    try:
        # FMP v4 Forex News endpoint for macro economic news
        url = f"https://financialmodelingprep.com/api/v4/forex_news"
        params = {
            "limit": min(limit, 1000),
            "apikey": FMP_API_KEY
        }
        
        response = requests.get(url, params=params, timeout=FMP_TIMEOUT)
        response.raise_for_status()
        data = response.json()
        
        if isinstance(data, dict) and "Error Message" in data:
            # Fallback to general news if forex news fails
            url_fallback = f"https://financialmodelingprep.com/api/v4/general_news"
            response_fallback = requests.get(url_fallback, params=params, timeout=FMP_TIMEOUT)
            data = response_fallback.json()
        
        if not data or not isinstance(data, list):
            return json.dumps({"error": "No macro news found"})
        
        df = pd.DataFrame(data)
        
        if 'publishedDate' in df.columns:
            df['publishedDate'] = pd.to_datetime(df['publishedDate'])
            df = df.sort_values('publishedDate', ascending=False)
        
        relevant_columns = ['title', 'text', 'site', 'publishedDate', 'url']
        df_relevant = df[[col for col in relevant_columns if col in df.columns]]
        df_relevant = df_relevant.head(limit)
        
        return df_relevant.to_json(orient='records')
        
    except requests.exceptions.Timeout:
        return json.dumps({"error": "Request timeout for macro news"})
    except Exception as e:
        return json.dumps({"error": f"Error fetching macro news: {str(e)}"})


