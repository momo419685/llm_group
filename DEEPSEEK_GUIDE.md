# DeepSeek模型使用指南

## 简介

DeepSeek是一个高性能的大语言模型，具有以下特点：
- **成本低**: 比OpenAI GPT-4便宜很多
- **性能强**: 在多个基准测试中表现优秀
- **中文支持**: 对中文理解和使用能力很强
- **兼容性好**: 完全兼容OpenAI API接口

## 快速开始

### 1. 获取API密钥

1. 访问 [DeepSeek Platform](https://platform.deepseek.com/)
2. 注册账号并登录
3. 在API Keys页面创建新的API密钥
4. 复制API密钥备用

### 2. 配置环境变量

创建 `.env` 文件：

```bash
# DeepSeek配置
LLM_PROVIDER=deepseek
LLM_MODEL=deepseek-chat
SUPERVISOR_MODEL=deepseek-chat
DEEPSEEK_API_KEY=sk-b4b96b729868492c9c2d288d7fa1e486
DEEPSEEK_BASE_URL=https://api.deepseek.com/v1

# 温度设置
LLM_TEMPERATURE=0
SUPERVISOR_TEMPERATURE=0.7
```

### 3. 运行测试

```bash
python test_model_config.py
```

## 模型选择

### DeepSeek Chat
- **模型名**: `deepseek-chat`
- **特点**: 通用对话模型，适合大多数任务
- **推荐用途**: 分析师、辩论者、监督者

### DeepSeek Coder
- **模型名**: `deepseek-coder`
- **特点**: 专门针对代码和数学计算优化
- **推荐用途**: 需要复杂计算的分析任务

## 配置示例

### 基础配置（推荐）
```bash
LLM_PROVIDER=deepseek
LLM_MODEL=deepseek-chat
SUPERVISOR_MODEL=deepseek-chat
DEEPSEEK_API_KEY=your_api_key_here
```

### 高性能配置
```bash
LLM_PROVIDER=deepseek
LLM_MODEL=deepseek-coder  # 分析师使用代码模型
SUPERVISOR_MODEL=deepseek-chat  # 监督者使用对话模型
DEEPSEEK_API_KEY=your_api_key_here
```

### 成本优化配置
```bash
LLM_PROVIDER=deepseek
LLM_MODEL=deepseek-chat
SUPERVISOR_MODEL=deepseek-chat
DEEPSEEK_API_KEY=your_api_key_here
LLM_TEMPERATURE=0  # 降低随机性，提高一致性
SUPERVISOR_TEMPERATURE=0.3  # 适度创造性
```

## 成本对比

| 模型 | 输入成本 | 输出成本 | 相对成本 |
|------|----------|----------|----------|
| DeepSeek Chat | $0.14/1M tokens | $0.28/1M tokens | 1x |
| GPT-4o | $2.50/1M tokens | $10.00/1M tokens | 18x |
| GPT-4o-mini | $0.15/1M tokens | $0.60/1M tokens | 2x |

## 使用技巧

### 1. 中文优化
DeepSeek对中文支持很好，可以在prompt中使用中文：

```python
# 在agent文件中，可以使用中文prompt
analysis_prompt = f"""你是一个专业的市场分析师。请分析以下股票数据：{data}"""
```

### 2. 温度设置
- **分析师/辩论者**: `temperature=0` (确定性输出)
- **监督者**: `temperature=0.7` (适度创造性)

### 3. 模型切换
可以轻松在不同模型间切换：

```python
# 使用DeepSeek
graph = TradingAgentsGraph(debug=True)
result = graph.analyze("AAPL", "2024-01-15")

# 运行时指定模型
graph = TradingAgentsGraph(
    llm_model="deepseek-coder",
    llm_temperature=0.1,
    debug=True
)
```

## 故障排除

### 常见问题

1. **API密钥错误**
   ```
   Error: Invalid API key
   ```
   **解决**: 检查 `.env` 文件中的 `DEEPSEEK_API_KEY` 是否正确

2. **网络连接问题**
   ```
   Error: Connection timeout
   ```
   **解决**: 检查网络连接，或尝试使用代理

3. **模型不存在**
   ```
   Error: Model not found
   ```
   **解决**: 确认模型名称正确，支持 `deepseek-chat` 和 `deepseek-coder`

### 调试模式

启用调试模式查看详细信息：

```python
graph = create_trading_graph(debug=True)
result = graph.analyze("AAPL", "2024-01-15")
```

## 性能优化

### 1. 批量处理
对于多个股票分析，可以批量处理：

```python
tickers = ["AAPL", "MSFT", "GOOGL"]
results = []

for ticker in tickers:
    result = graph.analyze(ticker, "2024-01-15")
    results.append(result)
```

### 2. 缓存结果
避免重复分析相同股票：

```python
import json
from pathlib import Path

def analyze_with_cache(ticker, date):
    cache_file = f"analysis_{ticker}_{date}.json"
    
    if Path(cache_file).exists():
        with open(cache_file, 'r') as f:
            return json.load(f)
    
    result = graph.analyze(ticker, date)
    
    with open(cache_file, 'w') as f:
        json.dump(result, f, indent=2)
    
    return result
```

## 最佳实践

1. **使用环境变量**: 不要在代码中硬编码API密钥
2. **错误处理**: 添加适当的错误处理和重试机制
3. **日志记录**: 记录重要的分析结果和错误
4. **成本监控**: 定期检查API使用量和成本

## 技术支持

- **官方文档**: [DeepSeek Platform](https://platform.deepseek.com/)
- **API文档**: [DeepSeek API](https://platform.deepseek.com/api-docs/)
- **社区支持**: [DeepSeek Community](https://github.com/deepseek-ai)

## 更新日志

- **v1.0**: 初始DeepSeek支持
- **v1.1**: 添加DeepSeek Coder支持
- **v1.2**: 优化中文支持

