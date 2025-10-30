# 📰 NewsAPI.org 设置指南

## 🎯 为什么选择 NewsAPI？

NewsAPI.org 提供更慷慨的免费计划：

| 对比项 | Alpha Vantage | **NewsAPI.org** |
|--------|---------------|-----------------|
| 免费每日限制 | 25次 | **100次** ⭐ |
| 每次分析使用 | 3次 | 3次 |
| 可运行分析次数 | ~8次/天 | **~33次/天** ⭐ |
| 注册难度 | 简单 | 简单 |
| 新闻质量 | 好 | 很好 |
| 全球新闻源 | 有限 | 丰富 ⭐ |

## 🚀 快速设置（5分钟）

### 步骤 1：获取免费API密钥

1. **访问 NewsAPI.org**
   ```
   👉 https://newsapi.org/register
   ```

2. **注册账户**
   - 输入邮箱
   - 输入密码
   - 点击 "Submit"

3. **获取API密钥**
   - 注册成功后，页面会显示你的API密钥
   - 或访问：https://newsapi.org/account
   - 复制你的 API Key

### 步骤 2：添加到 .env 文件

打开 `.env` 文件，添加以下两行：

```bash
# News Provider - Choose which news API to use
NEWS_PROVIDER=newsapi

# NewsAPI.org API Key (FREE, 100 calls/day)
NEWSAPI_API_KEY=你的NewsAPI密钥
```

**完整的 .env 示例：**

```bash
# LLM Provider Configuration
LLM_PROVIDER=deepseek
DEEPSEEK_API_KEY=sk-b4b96b729868492c9c2d288d7fa1e486
DEEPSEEK_BASE_URL=https://api.deepseek.com/v1

# Model Configuration
LLM_MODEL=deepseek-chat
SUPERVISOR_MODEL=deepseek-coder

# Output Language
OUTPUT_LANGUAGE=english

# Financial Data APIs
FMP_API_KEY=3DOKHrGiiE8shjCmpDqQq8iD9gs31ARq

# News Provider - Choose: "newsapi" or "alphavantage"
NEWS_PROVIDER=newsapi

# NewsAPI.org (Recommended - 100 calls/day)
NEWSAPI_API_KEY=你的NewsAPI密钥

# Alpha Vantage (Backup - 25 calls/day)
ALPHA_VANTAGE_API_KEY=VP6WZ3GC83N2RCIG
```

### 步骤 3：重启服务器

```bash
# 停止当前服务器（Ctrl+C）
# 然后重启：
cd /Users/huangmochen/Downloads/llm_group-main
python web_app.py
```

## 🧪 测试 NewsAPI

运行测试脚本验证：

```bash
python test_newsapi.py
```

预期输出：
```
✅ NewsAPI API Key found
✅ Company News: 50 articles
✅ Industry News: 50 articles
✅ Macro News: 50 articles
```

## 📊 使用限制

### 免费版限制

- **每天：** 100次API调用
- **每次分析：** 3次调用（公司 + 行业 + 宏观）
- **每天可运行：** 约33次完整分析 ⭐
- **数据延迟：** 15分钟（免费版）
- **历史数据：** 1个月

### 付费版升级（可选）

如果需要更多调用：
- **Developer Plan**: $449/月，250,000次调用/月
- **更多详情：** https://newsapi.org/pricing

## 🔄 切换新闻源

系统支持两个新闻源，可以随时切换：

### 使用 NewsAPI（推荐）

在 `.env` 文件中设置：
```bash
NEWS_PROVIDER=newsapi
NEWSAPI_API_KEY=你的密钥
```

### 使用 Alpha Vantage（备用）

在 `.env` 文件中设置：
```bash
NEWS_PROVIDER=alphavantage
ALPHA_VANTAGE_API_KEY=你的密钥
```

修改后重启服务器即可生效！

## 💡 使用建议

### 优化API使用

1. **充分利用缓存**
   - 系统自动缓存历史分析
   - 重复查询不会调用API

2. **批量分析**
   - 一次性运行所有需要的分析
   - 避免重复分析同一股票

3. **监控使用量**
   - NewsAPI提供使用量监控
   - 访问：https://newsapi.org/account

### 数据质量

NewsAPI 提供的新闻源包括：
- 📰 主流媒体（Bloomberg, Reuters, CNBC）
- 🌐 科技媒体（TechCrunch, The Verge）
- 💼 商业媒体（Business Insider, Forbes）
- 🏦 金融媒体（Financial Times, WSJ）

## 🆚 API对比

### NewsAPI vs Alpha Vantage

**NewsAPI 优势：**
- ✅ 4倍的API调用限制（100 vs 25）
- ✅ 更丰富的全球新闻源
- ✅ 更好的搜索功能
- ✅ 更快的响应速度

**Alpha Vantage 优势：**
- ✅ 提供情绪分析评分
- ✅ 更专注于金融新闻

**推荐策略：**
- **主要使用：** NewsAPI（100次/天）
- **备用：** Alpha Vantage（25次/天）
- **总计：** 每天最多125次调用！

## 🛠️ 故障排除

### 问题 1：API密钥无效

**错误：** `"Invalid API key"`

**解决：**
1. 检查 `.env` 文件中的密钥是否正确
2. 访问 https://newsapi.org/account 确认密钥
3. 确保没有多余的空格

### 问题 2：达到限制

**错误：** `"You have made too many requests"`

**解决：**
1. 等待24小时（UTC午夜重置）
2. 切换到 Alpha Vantage 作为备用
3. 考虑升级到付费计划

### 问题 3：没有返回结果

**原因：**
- 搜索词太具体
- 该股票最近没有新闻

**解决：**
- 检查其他新闻源（行业、宏观）
- 系统会自动处理空结果

## 📚 相关文档

- [NewsAPI 官方文档](https://newsapi.org/docs)
- [API 端点说明](https://newsapi.org/docs/endpoints)
- [错误代码参考](https://newsapi.org/docs/errors)

## ✅ 完成检查清单

- [ ] 访问 https://newsapi.org/register 注册账户
- [ ] 复制API密钥
- [ ] 添加到 `.env` 文件：
  - [ ] `NEWS_PROVIDER=newsapi`
  - [ ] `NEWSAPI_API_KEY=你的密钥`
- [ ] 重启 Web 服务器
- [ ] 运行测试：`python test_newsapi.py`
- [ ] 在 Web 界面测试分析

## 🎉 成功设置后

你现在可以：
- ✅ 每天运行33次完整分析（比之前多4倍！）
- ✅ 访问更丰富的全球新闻源
- ✅ 获得更快的响应速度
- ✅ 随时切换回 Alpha Vantage 作为备用

享受你的升级版新闻分析系统！🚀

