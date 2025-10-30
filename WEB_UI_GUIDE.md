# Trading Agents Web Dashboard Guide

## 🎉 Quick Start

### 1. Start the Server
```bash
cd /Users/huangmochen/Downloads/llm_group-main
python web_app.py
```

You should see:
```
================================================================================
🚀 Trading Agents Dashboard Starting...
================================================================================

📊 Dashboard URL: http://localhost:8000
🔌 WebSocket URL: ws://localhost:8000/ws
❤️  Health Check: http://localhost:8000/health

⏹️  Press Ctrl+C to stop the server

================================================================================
```

### 2. Access the Dashboard
Open your browser and visit: **http://localhost:8000**

### 3. Run Analysis
1. Enter a stock ticker (e.g., `NVDA`, `AAPL`, `MSFT`)
2. Select an analysis date
3. Click "Start Analysis"
4. Watch real-time progress updates
5. Explore results across different agent tabs

## 🎨 Features

### Visual Design
- **Modern Dark Theme**: Financial tech aesthetic with animated gradients
- **Real-time Progress**: Live updates as each agent completes analysis
- **Interactive Tabs**: Switch between different agent analyses
- **Animated Effects**: 
  - Progress bars with flowing shine effect
  - Confidence ring animation
  - Fireworks on completion
  - Mouse light follower
  - Button ripple effects

### Agent Views
- **📊 Market Analyst**: Technical analysis and market sentiment
- **💰 Fundamentals Analyst**: Financial health and valuation
- **📰 News Analyst**: News sentiment and impact
- **🐂 Bull Debater**: Bullish case and strengths
- **🐻 Bear Debater**: Bearish case and risks
- **👔 Supervisor**: Final decision with risk-tiered recommendations

### Final Decision Display
- Decision badge (BUY/SELL/HOLD) with color coding
- Animated confidence ring (0-100%)
- Detailed rationale
- Export report functionality

## 🛠️ Technical Details

### Architecture
- **Backend**: FastAPI with WebSocket support
- **Frontend**: Vanilla JavaScript (no frameworks)
- **Real-time**: WebSocket for progress updates
- **Responsive**: Works on desktop and mobile

### API Endpoints
- `GET /` - Main dashboard
- `GET /health` - Health check
- `WebSocket /ws` - Real-time analysis updates

### WebSocket Message Format

**Client → Server:**
```json
{
  "ticker": "NVDA",
  "date": "2025-06-01"
}
```

**Server → Client (Progress):**
```json
{
  "type": "progress",
  "agent": "market_analyst",
  "progress": 15,
  "message": "Running Market Analyst..."
}
```

**Server → Client (Complete):**
```json
{
  "type": "complete",
  "result": {
    "ticker": "NVDA",
    "date": "2025-06-01",
    "decision": "buy",
    "confidence": 0.85,
    "rationale": "...",
    "agents": { ... }
  }
}
```

## 🎯 Usage Examples

### Example 1: Analyze NVIDIA
```
Ticker: NVDA
Date: 2025-06-01
```

### Example 2: Analyze Apple
```
Ticker: AAPL
Date: 2025-03-15
```

### Example 3: Historical Analysis
```
Ticker: TSLA
Date: 2024-12-01
```

## 🔧 Customization

### Change Theme
Click the moon/sun icon (🌙/☀️) in the header to toggle between dark and light themes.

### Export Results
After analysis completes, click "📥 Export Report" to download the full JSON report.

### New Analysis
Click "🔄 New Analysis" to reset and start a fresh analysis.

## 🐛 Troubleshooting

### Server won't start
```bash
# Check if port 8000 is already in use
lsof -i :8000

# Kill existing process
kill -9 <PID>

# Try again
python web_app.py
```

### WebSocket connection fails
- Ensure the server is running
- Check browser console for errors
- Try refreshing the page

### Analysis fails
- Verify API keys are set in `.env` file
- Check that `LLM_PROVIDER` is configured correctly
- Ensure `trading_graph.py` is working via CLI first

### No data displayed
- Check WebSocket messages in browser DevTools (Network tab)
- Verify the analysis completed successfully
- Check server logs for errors

## 📱 Mobile Support

The dashboard is responsive and works on mobile devices:
- Tabs collapse to icons only
- Touch-friendly button sizes
- Swipe gestures supported
- Optimized layouts for smaller screens

## 🎨 Color Scheme

### Dark Theme (Default)
- Background: Deep blue-black (#0a0e1a)
- Cards: Dark slate (#1a1f2e)
- Accents: 
  - Green (bullish): #00d4aa
  - Red (bearish): #ff4757
  - Blue (info): #3742fa

### Light Theme (Optional)
- Background: Light gray (#f5f6fa)
- Cards: White (#ffffff)
- Text: Dark slate (#2c3e50)

## 🚀 Performance

- **Real-time Updates**: WebSocket ensures instant progress updates
- **Smooth Animations**: CSS transitions and keyframes for fluid experience
- **Efficient Rendering**: Only active tab content is rendered
- **Background Processing**: Analysis runs async, UI stays responsive

## 📊 Results Export

Exported JSON includes:
- Complete analysis from all agents
- Final decision and confidence
- Risk-tiered recommendations
- Raw data for further processing

## 🔮 Future Enhancements

Potential improvements:
- Historical analysis comparison
- Real-time stock price charts
- Portfolio tracking
- Multi-ticker batch analysis
- Email/SMS alerts on completion
- Custom agent configuration

## 📝 Notes

- Server must be running for the dashboard to work
- Ensure `.env` file is configured with API keys
- Analysis duration depends on data availability and API response times
- WebSocket connection is established per analysis session

## ❤️ Support

For issues or questions:
1. Check server logs
2. Verify `.env` configuration
3. Test CLI version (`python main.py`) first
4. Check browser console for frontend errors

---

**Happy Trading! 📈**


