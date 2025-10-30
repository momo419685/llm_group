# Alpha Vantage Setup Guide

## Why Alpha Vantage?

Alpha Vantage provides **FREE** news sentiment data with the following features:
- 25 API calls per day (free tier)
- News sentiment analysis
- Company-specific news
- Industry and macro news
- Real-time data

FMP (Financial Modeling Prep) requires a paid subscription for news data, so we use Alpha Vantage for news analysis.

## Get Your Free API Key

1. **Visit Alpha Vantage Website**
   - Go to: https://www.alphavantage.co/support/#api-key
   
2. **Get Your Free API Key**
   - Enter your email
   - Click "GET FREE API KEY"
   - You'll receive your API key immediately
   
3. **Add to Your .env File**
   ```bash
   ALPHA_VANTAGE_API_KEY=your_alpha_vantage_key_here
   ```

## Example .env Configuration

```bash
# LLM Provider Configuration
LLM_PROVIDER=deepseek
DEEPSEEK_API_KEY=sk-xxxxxxxxxxxxx
DEEPSEEK_BASE_URL=https://api.deepseek.com/v1

# Model Configuration
LLM_MODEL=deepseek-chat
SUPERVISOR_MODEL=deepseek-coder

# Output Language
OUTPUT_LANGUAGE=english

# Financial Data API Keys
FMP_API_KEY=3DOKHrGiiE8shjCmpDqQq8iD9gs31ARq
ALPHA_VANTAGE_API_KEY=your_alpha_vantage_key_here  # Add this line!
```

## Verify Setup

Run the test script to verify your Alpha Vantage API key is working:

```bash
python test_alpha_vantage_news.py
```

## API Rate Limits

- **Free Tier**: 25 API calls per day
- **Standard Tier**: 5 API calls per minute
- The News Analyst uses 3 API calls per analysis (company, industry, macro)

## Alternative: Disable News Agent

If you don't want to use Alpha Vantage, you can disable the News Agent by commenting it out in `trading_graph.py`. The system will still work with Market and Fundamentals analysis only.

## Need Help?

- Alpha Vantage Documentation: https://www.alphavantage.co/documentation/
- Free API Key: https://www.alphavantage.co/support/#api-key


