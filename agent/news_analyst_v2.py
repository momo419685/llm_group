# News Analyst V2
#
# Changes from Original:
# 1. Imitates the 4-step structure of market_analyst.py:
#    (Take data, Analyse, Enforce output, Update memory).
# 2. Fetches news data directly (get_company_news, get_industry_news, get_macro_news).
# 3. Enforces a strict Pydantic output schema (NewsAnalysisOutput) for structured JSON.
# 4. Condenses message history to a single clean request/response pair.
# 5. The analysis prompt emphasizes the requested news importance: Company > Industry > Macro.
# 6. Renamed data_collected to news_collected for clarity.

from langchain_core.messages import HumanMessage, AIMessage
from pydantic import BaseModel, Field
from typing import List, Literal, Optional
import json

# Structured output schemas
# Modeled after the structure in market_analyst.py

class SingleNewsAnalysis(BaseModel):
    """Analysis of a single impactful news article"""
    headline: str = Field(description="The news article's headline")
    source: str = Field(description="The source of the news (e.g., Bloomberg, Reuters)")
    sentiment: Literal["bullish", "bearish", "neutral"] = Field(description="Sentiment of this specific article")
    impact: Literal["high", "medium", "low"] = Field(description="Estimated impact of this news on the stock")
    summary: str = Field(description="1-2 sentence summary of the article and its implication")

class SentimentBreakdown(BaseModel):
    """Sentiment analysis broken down by news category"""
    company_sentiment: Literal["bullish", "bearish", "neutral"] = Field(description="Overall sentiment from company-specific news")
    industry_sentiment: Literal["bullish", "bearish", "neutral"] = Field(description="Overall sentiment from industry-wide news")
    macro_sentiment: Literal["bullish", "bearish", "neutral"] = Field(description="Overall sentiment from macro news")

class NewsAnalysisOutput(BaseModel):
    """Complete structured news analysis output"""
    analysis_summary: str = Field(description="3-4 sentence executive summary of the overall news landscape and its impact.")
    selected_news: List[SingleNewsAnalysis] = Field(description="List of the top 5-8 most relevant and impactful news articles.")
    sentiment_breakdown: SentimentBreakdown = Field(description="Overall sentiment assessment for each news category.")
    key_themes: List[str] = Field(description="3-5 dominant themes or narratives emerging from the news (e.g., 'Regulatory Scrutiny', 'Strong Earnings Momentum').")
    risk_factors: List[str] = Field(description="2-4 key risks or negative narratives identified in the news.")
    overall_sentiment: Literal["bullish", "bearish", "neutral"] = Field(description="The blended overall market sentiment based on all news sources.")
    confidence_score: float = Field(ge=0.0, le=1.0, description="Confidence in analysis (0-1 scale) based on news quality and consistency.")


def create_news_analyst(llm):
    """
    Creates a news analyst node that:
    1. Fetches all 3 types of news data sources directly (macro, industry, company).
    2. Analyzes news with the specified importance: Company > Industry > Macro.
    3. Generates structured JSON analysis.
    4. Condenses message history to single clean summary.

    Args:
        llm: Language model instance

    Returns:
        A function that takes state and returns updated state
    """

    def news_analyst_node(state):
        ticker = state.get("ticker", "")
        date = state.get("date", "") # Used for context, though news is typically "latest"

        # Import config to check which news provider to use
        import sys
        from pathlib import Path
        sys.path.insert(0, str(Path(__file__).parent.parent))
        from config import NEWS_PROVIDER
        
        # Select news tools based on provider
        if NEWS_PROVIDER == "newsapi":
            # NewsAPI.org (FREE, 100 calls/day)
            from tools.news_tools_newsapi import (
                get_company_news,
                get_industry_news,
                get_macro_news
            )
        else:
            # Alpha Vantage (FREE, 25 calls/day) - default fallback
            from tools.news_tools_alphavantage import (
                get_company_news,
                get_industry_news,
                get_macro_news
            )

        # Step 1: Fetch all news data directly (no LLM tool calling)
        news_collected = {} # <-- Renamed from data_collected
        errors = []

        try:
            # Company news (most important)
            news_collected['company_news'] = get_company_news.invoke({"ticker": ticker})
        except Exception as e:
            errors.append(f"Company news error: {str(e)}")
            news_collected['company_news'] = "Error fetching company news."

        try:
            # Industry news (important)
            news_collected['industry_news'] = get_industry_news.invoke({"limit": 50})
        except Exception as e:
            errors.append(f"Industry news error: {str(e)}")
            news_collected['industry_news'] = "Error fetching industry news."

        try:
            # Macro news (least important)
            news_collected['macro_news'] = get_macro_news.invoke({"limit": 50})
        except Exception as e:
            errors.append(f"Macro news error: {str(e)}")
            news_collected['macro_news'] = "Error fetching macro news."


        # If all data sources fail, return fallback
        if len(errors) == 3:
            error_output = NewsAnalysisOutput(
                analysis_summary=f"Unable to perform news analysis for {ticker} due to data fetching errors.",
                selected_news=[],
                sentiment_breakdown=SentimentBreakdown(
                    company_sentiment="neutral",
                    industry_sentiment="neutral",
                    macro_sentiment="neutral"
                ),
                key_themes=["Data unavailable"],
                risk_factors=errors,
                overall_sentiment="neutral",
                confidence_score=0.0
            )

            summary_message = AIMessage(
                content=f"News Analysis for {ticker}:\n{json.dumps(error_output.model_dump(), indent=2)}"
            )

            return {
                "messages": [summary_message],
                "news_analysis": json.dumps(error_output.model_dump(), indent=2)
            }

        # Step 2: Create comprehensive analysis prompt with structured output requirement
        analysis_prompt = f"""You are an expert financial news analyst. Analyze the following news data for {ticker} as of {date}.

**Analysis Priority:**
1.  **Company News (Highest Importance):** Focus heavily on this.
2.  **Industry News (Medium Importance):** Use for sector context.
3.  **Macro News (Lowest Importance):** Use for macro context.

---
**COMPANY NEWS (Most Important):**
{news_collected.get('company_news', 'N/A')}
---
**INDUSTRY NEWS (Important):**
{news_collected.get('industry_news', 'N/A')}
---
**Macro NEWS (Least Important):**
{news_collected.get('macro_news', 'N/A')}
---

Provide a comprehensive news analysis with the following requirements:

1.  **Analysis Summary**: 3-4 sentence executive summary of the overall news landscape and its impact.
2.  **Selected News**: Pick the top 5-8 most relevant articles from all sources. For each, provide the headline, source, sentiment (bullish/bearish/neutral), impact (high/medium/low), and a 1-2 sentence summary.
3.  **Sentiment Breakdown**: Assess the overall sentiment for each *category* (Company, Industry, Macro).
4.  **Key Themes**: Identify 3-5 dominant themes or narratives emerging from the news.
5.  **Risk Factors**: List 2-4 key risks or negative narratives identified.
6.  **Overall Sentiment**: Determine the blended overall sentiment (bullish/bearish/neutral).
7.  **Confidence Score**: Rate your confidence in this analysis (0.0 to 1.0) based on news quality and consistency.

Be specific, data-driven, and prioritize company-specific news over general noise.

Respond ONLY with valid JSON matching this exact structure (no markdown, no extra text):
{{
  "analysis_summary": "string",
  "selected_news": [
    {{
      "headline": "string",
      "source": "string",
      "sentiment": "bullish|bearish|neutral",
      "impact": "high|medium|low",
      "summary": "string"
    }}
  ],
  "sentiment_breakdown": {{
    "company_sentiment": "bullish|bearish|neutral",
    "industry_sentiment": "bullish|bearish|neutral",
    "macro_sentiment": "bullish|bearish|neutral"
  }},
  "key_themes": ["string"],
  "risk_factors": ["string"],
  "overall_sentiment": "bullish|bearish|neutral",
  "confidence_score": number
}}"""

        # Step 3: Get structured response from LLM
        try:
            # Always use JSON parsing approach for better compatibility
            response = llm.invoke(analysis_prompt)
            response_text = response.content if hasattr(response, 'content') else str(response)

            # Clean potential markdown formatting
            response_text = response_text.strip()
            if response_text.startswith("```json"):
                response_text = response_text[7:]
            if response_text.startswith("```"):
                response_text = response_text[3:]
            if response_text.endswith("```"):
                response_text = response_text[:-3]
            response_text = response_text.strip()

            # Parse and validate
            analysis_dict = json.loads(response_text)
            analysis_result = NewsAnalysisOutput(**analysis_dict)
            analysis_json = analysis_result.model_dump()

        except Exception as e:
            # Parsing fallback
            analysis_json = {
                "analysis_summary": f"News analysis for {ticker} completed, but output formatting failed. Raw data was collected.",
                "selected_news": [],
                "sentiment_breakdown": {
                    "company_sentiment": "neutral",
                    "industry_sentiment": "neutral",
                    "macro_sentiment": "neutral"
                },
                "key_themes": ["Analysis parsing error"],
                "risk_factors": [f"Error: {str(e)}"],
                "overall_sentiment": "neutral",
                "confidence_score": 0.3
            }

        # Step 4: Create clean, condensed message history
        # User message: original request context
        user_summary = HumanMessage(
            content=f"Analyze news sentiment for {ticker} as of {date}"
        )

        # Assistant message: structured JSON result
        formatted_analysis = json.dumps(analysis_json, indent=2)
        assistant_summary = AIMessage(
            content=f"News Analysis for {ticker}:\n\n{formatted_analysis}"
        )

        # Step 5: Return with clean state
        return {
            "messages": [user_summary, assistant_summary],  # Overwrites old messages
            "news_analysis": formatted_analysis  # Use the correct state key
        }

    return news_analyst_node