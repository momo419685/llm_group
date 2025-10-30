# Trading Agents Dashboard

Multi-agent stock analysis system with beautiful web interface and LangSmith evaluation support.

## 🚀 Quick Start - Web Dashboard

### Start the Dashboard
```bash
./START_DASHBOARD.sh
```

Or manually:
```bash
python web_app.py
```

Then open: **http://localhost:8000**

### Features
- 🎨 Modern dark theme with animations
- 📊 Real-time progress updates via WebSocket
- 🤖 6 specialized agents (Market, Fundamentals, News, Bull, Bear, Supervisor)
- 📈 Interactive tabs for each agent's analysis
- 🎯 Final decision with confidence visualization
- 📥 Export reports as JSON
- 📱 Responsive design for mobile

See [WEB_UI_GUIDE.md](WEB_UI_GUIDE.md) for detailed documentation.

---

## 📋 Command Line Usage

### Basic Analysis
```bash
python main.py --ticker NVDA --date 2025-06-01
```

### With Debug Output
```bash
python main.py --ticker AAPL --date 2025-03-15 --debug
```

---

## 🔧 Configuration

### Environment Variables (.env)
```bash
# LLM Provider
LLM_PROVIDER=deepseek  # Options: google, openai, anthropic, deepseek

# DeepSeek (Recommended)
DEEPSEEK_API_KEY=your_key_here
DEEPSEEK_BASE_URL=https://api.deepseek.com/v1
LLM_MODEL=deepseek-chat
SUPERVISOR_MODEL=deepseek-coder

# Google Gemini
GOOGLE_GENAI_API_KEY=your_key_here
LLM_MODEL=gemini-1.5-flash
SUPERVISOR_MODEL=gemini-1.5-pro

# Financial Data APIs
FMP_API_KEY=your_fmp_key_here                    # For price & fundamentals
ALPHA_VANTAGE_API_KEY=your_alpha_vantage_key    # For news (FREE, 25 calls/day)

# Output Language
OUTPUT_LANGUAGE=english  # or chinese
```

**Note:** News analysis requires a FREE Alpha Vantage API key. Get one here: https://www.alphavantage.co/support/#api-key

See [ALPHA_VANTAGE_SETUP.md](ALPHA_VANTAGE_SETUP.md) for detailed setup instructions.

See [MODEL_CONFIGURATION.md](MODEL_CONFIGURATION.md) for multi-model setup.

---

## LangSmith Evaluation (Tracing)

Use LangSmith to trace and evaluate the multi-agent pipeline runs.

### 1) Install dependencies
```bash
pip install -r requirements.txt
```

### 2) Set environment variables
You can use either LS_* or LangChain defaults. Minimal setup:
```bash
export LS_API_KEY="<your_langsmith_api_key>"
export LS_TRACING=true
export LS_PROJECT="llm_group-eval"
```

Alternatively:
```bash
export LANGCHAIN_TRACING_V2=true
export LANGCHAIN_API_KEY="<your_langsmith_api_key>"
export LANGCHAIN_PROJECT="llm_group-eval"
```

### 3) Run traced evaluations
```bash
python eval_langsmith.py --ticker NVDA --date 2025-06-01 --runs 2 --debug
```

Outputs are saved to `eval_outputs/`. View traces at `https://smith.langchain.com` under the chosen project.

### Notes
- Tracing overlays onto your existing run; no code changes are required beyond environment variables.
- Use `--runs N` to measure variability and stability across multiple model calls.



