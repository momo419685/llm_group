# Gemini模型配置指南

## 🔑 获取Google API Key

### 1. 访问Google AI Studio
- 打开 [Google AI Studio](https://makersuite.google.com/app/apikey)
- 使用Google账号登录

### 2. 创建API Key
- 点击 "Create API Key"
- 选择项目或创建新项目
- 复制生成的API Key

### 3. 配置环境变量

#### 方法1: 修改.env文件
```bash
# 编辑.env文件
LLM_PROVIDER=google
LLM_MODEL=gemini-1.5-flash
SUPERVISOR_MODEL=gemini-1.5-pro
GOOGLE_GENAI_API_KEY=yAIzaSyBWiiRZXUV2Tkpg0uG8GZNDoJfcA0gNyjQ
LLM_TEMPERATURE=0
SUPERVISOR_TEMPERATURE=0.7
```

#### 方法2: 设置环境变量
```bash
export LLM_PROVIDER=google
export LLM_MODEL=gemini-1.5-flash
export SUPERVISOR_MODEL=gemini-1.5-pro
export GOOGLE_GENAI_API_KEY=AIzaSyBWiiRZXUV2Tkpg0uG8GZNDoJfcA0gNyjQ
export LLM_TEMPERATURE=0
export SUPERVISOR_TEMPERATURE=0.7
```

## 🚀 测试Gemini配置

### 1. 测试连接
```bash
python test_model_config.py
```

### 2. 运行分析
```bash
python main.py --ticker AAPL --date 2024-06-15
```

### 3. 回测分析
```bash
python backtest.py --ticker AAPL --start-date 2024-01-01 --end-date 2024-06-30 --interval 30
```

## 📊 Gemini模型选择

### 快速模型（分析师/辩论者）
- `gemini-1.5-flash` - 推荐，速度快，成本低
- `gemini-2.0-flash-exp` - 实验性，性能更好

### 深度模型（监督者）
- `gemini-1.5-pro` - 推荐，推理能力强
- `gemini-2.0-pro-exp` - 实验性，最新技术

## 💰 成本对比

| 模型 | 输入成本 | 输出成本 | 特点 |
|------|----------|----------|------|
| Gemini 1.5 Flash | $0.075/1M tokens | $0.30/1M tokens | 快速，成本低 |
| Gemini 1.5 Pro | $1.25/1M tokens | $5.00/1M tokens | 深度，质量高 |
| Gemini 2.0 Flash | $0.075/1M tokens | $0.30/1M tokens | 最新，性能好 |
| Gemini 2.0 Pro | $1.25/1M tokens | $5.00/1M tokens | 最新，最强 |

## 🔧 故障排除

### 常见问题

1. **API Key无效**
   ```
   Error: API key not valid
   ```
   **解决**: 检查API Key是否正确，确保有足够的配额

2. **配额不足**
   ```
   Error: Quota exceeded
   ```
   **解决**: 等待配额重置或升级到付费计划

3. **模型不存在**
   ```
   Error: Model not found
   ```
   **解决**: 检查模型名称拼写，确保模型可用

### 调试模式
```bash
python main.py --ticker AAPL --date 2024-06-15 --debug
```

## 📈 性能优化

### 1. 模型选择策略
- **分析师/辩论者**: 使用 `gemini-1.5-flash` (快速，成本低)
- **监督者**: 使用 `gemini-1.5-pro` (深度，质量高)

### 2. 温度设置
- **分析师**: `temperature=0` (确定性输出)
- **监督者**: `temperature=0.7` (适度创造性)

### 3. 批量处理
```bash
# 批量分析多个股票
python backtest.py --tickers AAPL MSFT GOOGL --start-date 2024-01-01 --end-date 2024-06-30
```

## 🎯 最佳实践

1. **首次使用**: 先用免费配额测试
2. **生产环境**: 考虑升级到付费计划
3. **成本控制**: 合理选择模型组合
4. **错误处理**: 添加重试机制和错误处理

## 📞 技术支持

- **官方文档**: [Google AI Studio](https://makersuite.google.com/)
- **API文档**: [Gemini API](https://ai.google.dev/docs)
- **社区支持**: [Google AI Community](https://discuss.ai.google.dev/)
