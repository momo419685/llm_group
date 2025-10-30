# News Agent Setup - Quick Summary

## 问题说明 (Problem)

News Agent 需要新闻数据来分析市场情绪。我们发现 FMP (Financial Modeling Prep) 的新闻API需要付费订阅。

## 解决方案 (Solution)

使用 **Alpha Vantage** - 完全免费！

### ✅ Alpha Vantage 优势：
- 🆓 完全免费
- 📰 每天25次API调用
- 🎯 新闻情绪分析
- 📊 公司、行业、宏观新闻

### ❌ FMP 新闻的限制：
- 💰 需要付费订阅
- 🚫 免费版不包含新闻API

## 快速设置步骤

### 1️⃣ 获取免费API密钥

访问: https://www.alphavantage.co/support/#api-key

输入邮箱，立即获得免费API密钥！

### 2️⃣ 添加到 .env 文件

打开你的 `.env` 文件，添加这一行：

```bash
ALPHA_VANTAGE_API_KEY=你的密钥
```

完整的 `.env` 示例：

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

# Financial Data API Keys
FMP_API_KEY=3DOKHrGiiE8shjCmpDqQq8iD9gs31ARq
ALPHA_VANTAGE_API_KEY=你的Alpha_Vantage密钥  # <-- 添加这一行！
```

### 3️⃣ 测试是否工作

```bash
python test_alpha_vantage_news.py
```

如果看到 ✅ 说明配置成功！

### 4️⃣ 重启Web应用

```bash
# 停止当前服务器 (Ctrl+C)
# 然后重新启动：
python web_app.py
```

现在访问 http://localhost:8000，News Agent 就能正常工作了！

## API使用限制

- 免费版：每天 25 次调用
- 每次分析使用 3 次调用（公司新闻 + 行业新闻 + 宏观新闻）
- 所以每天可以运行约 **8次完整分析**

## 详细文档

更多信息请参考：
- [ALPHA_VANTAGE_SETUP.md](ALPHA_VANTAGE_SETUP.md) - 详细设置指南
- [WEB_UI_GUIDE.md](WEB_UI_GUIDE.md) - Web界面使用指南

## 需要帮助？

如果遇到问题：
1. 确认 `.env` 文件在项目根目录
2. 运行测试脚本查看错误信息
3. 检查API密钥是否正确复制（没有多余空格）

---

**提示：** 如果你不想使用新闻分析，也可以在 `trading_graph.py` 中禁用 News Agent。系统仍然可以正常工作，只使用市场和基本面分析。


