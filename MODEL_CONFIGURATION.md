# 模型配置指南

## Base Model接入位置

### 1. 核心接入点
- **主要文件**: `trading_graph.py` 中的 `TradingAgentsGraph` 类
- **配置文件**: `config.py` 中的LLM设置
- **初始化位置**: `TradingAgentsGraph.__init__()` 方法（第104-132行）

### 2. 模型使用位置
- **分析师节点**: `agent/market_analyst_v2.py`, `agent/fundamentals_analyst_v2.py`
- **辩论者节点**: `agent/bull_debater_v2.py`, `agent/bear_debater_v2.py`
- **监督者节点**: `agent/supervisor_v2.py`

## 如何更换模型

### 方法1: 环境变量配置（推荐）

创建 `.env` 文件并设置以下变量：

```bash
# Google Gemini (默认)
LLM_PROVIDER=google
LLM_MODEL=gemini-1.5-flash
SUPERVISOR_MODEL=gemini-1.5-pro
GOOGLE_GENAI_API_KEY=your_google_api_key_here

# OpenAI GPT
LLM_PROVIDER=openai
LLM_MODEL=gpt-4o-mini
SUPERVISOR_MODEL=gpt-4o
OPENAI_API_KEY=your_openai_api_key_here

# Anthropic Claude
LLM_PROVIDER=anthropic
LLM_MODEL=claude-3-haiku-20240307
SUPERVISOR_MODEL=claude-3-sonnet-20240229
ANTHROPIC_API_KEY=your_anthropic_api_key_here

# DeepSeek
LLM_PROVIDER=deepseek
LLM_MODEL=deepseek-chat
SUPERVISOR_MODEL=deepseek-chat
DEEPSEEK_API_KEY=your_deepseek_api_key_here
DEEPSEEK_BASE_URL=https://api.deepseek.com/v1

# 温度设置
LLM_TEMPERATURE=0
SUPERVISOR_TEMPERATURE=0.7
```

### 方法2: 直接修改配置文件

编辑 `config.py` 文件：

```python
# LLM Settings
LLM_PROVIDER = "google"  # 或 "openai", "anthropic"
LLM_MODEL = "gemini-1.5-flash"
SUPERVISOR_MODEL = "gemini-1.5-pro"
LLM_TEMPERATURE = 0
SUPERVISOR_TEMPERATURE = 0.7
```

### 方法3: 运行时指定

在创建图实例时指定模型：

```python
from simplified_tradingagents.trading_graph import TradingAgentsGraph

# 使用不同的模型
graph = TradingAgentsGraph(
    llm_model="gpt-4o-mini",
    llm_temperature=0.1,
    debug=True
)
```

## 支持的模型提供商

### Google Gemini
- **快速模型**: `gemini-1.5-flash`, `gemini-2.0-flash-exp`
- **深度模型**: `gemini-1.5-pro`, `gemini-2.0-pro-exp`
- **API Key**: 从 [Google AI Studio](https://makersuite.google.com/app/apikey) 获取

### OpenAI GPT
- **快速模型**: `gpt-4o-mini`, `gpt-3.5-turbo`
- **深度模型**: `gpt-4o`, `gpt-4-turbo`
- **API Key**: 从 [OpenAI Platform](https://platform.openai.com/api-keys) 获取

### Anthropic Claude
- **快速模型**: `claude-3-haiku-20240307`
- **深度模型**: `claude-3-sonnet-20240229`, `claude-3-opus-20240229`
- **API Key**: 从 [Anthropic Console](https://console.anthropic.com/) 获取

### DeepSeek
- **快速模型**: `deepseek-chat`, `deepseek-coder`
- **深度模型**: `deepseek-chat`, `deepseek-coder`
- **API Key**: 从 [DeepSeek Platform](https://platform.deepseek.com/) 获取
- **特点**: 成本低，性能强，支持中文，兼容OpenAI API

## 模型选择建议

### 成本优化
- **分析师/辩论者**: 使用快速模型（如 `gemini-1.5-flash`, `gpt-4o-mini`）
- **监督者**: 使用深度模型（如 `gemini-1.5-pro`, `gpt-4o`）

### 性能优化
- **Google Gemini**: 免费额度大，响应快
- **OpenAI GPT**: 质量高，但成本较高
- **Anthropic Claude**: 推理能力强，适合复杂分析
- **DeepSeek**: 成本低，性能强，支持中文，兼容OpenAI API

## 安装依赖

```bash
pip install -r requirements.txt
```

新增的依赖包括：
- `langchain-openai>=0.1.0`
- `langchain-anthropic>=0.1.0`

## 故障排除

### 常见问题
1. **API Key错误**: 检查环境变量是否正确设置
2. **模型不存在**: 确认模型名称拼写正确
3. **依赖缺失**: 运行 `pip install -r requirements.txt`

### 调试模式
```python
graph = create_trading_graph(debug=True)
result = graph.analyze("AAPL", "2024-01-15")
```

这将显示详细的执行步骤和模型调用信息。
