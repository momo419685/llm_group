import os
from pathlib import Path
from dotenv import load_dotenv

# Load .env from the same directory as this config file
env_path = Path(__file__).parent / '.env'
load_dotenv(dotenv_path=env_path)

# API Keys
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
ALPHA_VANTAGE_API_KEY = os.getenv("ALPHA_VANTAGE_API_KEY")  # For news data (FREE, 25 calls/day)
NEWSAPI_API_KEY = os.getenv("NEWSAPI_API_KEY")  # For news data (FREE, 100 calls/day)
FMP_API_KEY = os.getenv("FMP_API_KEY")  # Financial Modeling Prep (for price & fundamentals)
GOOGLE_GENAI_API_KEY = os.getenv("GOOGLE_GENAI_API_KEY")

# LLM Settings
LLM_PROVIDER = os.getenv("LLM_PROVIDER", "google")  # Options: "google", "openai", "anthropic", "deepseek"
LLM_MODEL = os.getenv("LLM_MODEL", "gemini-1.5-flash")  # Fast model for analysts and debaters
SUPERVISOR_MODEL = os.getenv("SUPERVISOR_MODEL", "gemini-1.5-pro")  # Deep thinking model for supervisor
LLM_TEMPERATURE = float(os.getenv("LLM_TEMPERATURE", "0"))  # Deterministic outputs for analysts
SUPERVISOR_TEMPERATURE = float(os.getenv("SUPERVISOR_TEMPERATURE", "0.7"))  # More creative for supervisor synthesis

# DeepSeek API Settings
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")
DEEPSEEK_BASE_URL = os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com/v1")

# Financial Modeling Prep (FMP) Settings
FMP_BASE_URL = "https://financialmodelingprep.com/api/v3"
FMP_TIMEOUT = 30  # seconds

# Legacy Alpha Vantage Settings (deprecated)
AV_BASE_URL = "https://www.alphavantage.co/query"
AV_TIMEOUT = 30  # seconds

# Output Settings
VERBOSE = True
OUTPUT_LANGUAGE = os.getenv("OUTPUT_LANGUAGE", "english")  # Options: "english", "chinese"

# News Provider Settings
NEWS_PROVIDER = os.getenv("NEWS_PROVIDER", "newsapi")  # Options: "newsapi", "alphavantage"

# Agent-specific model configuration
# Each agent can use different models for optimization
MARKET_ANALYST_MODEL = os.getenv("MARKET_ANALYST_MODEL", LLM_MODEL)
FUNDAMENTALS_ANALYST_MODEL = os.getenv("FUNDAMENTALS_ANALYST_MODEL", LLM_MODEL)
BULL_DEBATER_MODEL = os.getenv("BULL_DEBATER_MODEL", LLM_MODEL)
BEAR_DEBATER_MODEL = os.getenv("BEAR_DEBATER_MODEL", LLM_MODEL)
SUPERVISOR_MODEL = os.getenv("SUPERVISOR_MODEL", SUPERVISOR_MODEL)

# Agent-specific temperature configuration
MARKET_ANALYST_TEMPERATURE = float(os.getenv("MARKET_ANALYST_TEMPERATURE", LLM_TEMPERATURE))
FUNDAMENTALS_ANALYST_TEMPERATURE = float(os.getenv("FUNDAMENTALS_ANALYST_TEMPERATURE", LLM_TEMPERATURE))
BULL_DEBATER_TEMPERATURE = float(os.getenv("BULL_DEBATER_TEMPERATURE", LLM_TEMPERATURE))
BEAR_DEBATER_TEMPERATURE = float(os.getenv("BEAR_DEBATER_TEMPERATURE", LLM_TEMPERATURE))
SUPERVISOR_TEMPERATURE = float(os.getenv("SUPERVISOR_TEMPERATURE", SUPERVISOR_TEMPERATURE))