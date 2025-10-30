# 🔄 快速切换到 NewsAPI.org

## 🎯 为什么切换？

**NewsAPI.org 提供4倍的API调用限制！**

| 对比 | Alpha Vantage | NewsAPI.org |
|------|---------------|-------------|
| 每日限制 | 25次 | **100次** ⭐ |
| 可运行分析 | ~8次/天 | **~33次/天** ⭐ |

## ⚡ 快速设置（3步骤）

### 1️⃣ 获取免费API密钥

访问：**https://newsapi.org/register**
- 输入邮箱和密码
- 注册成功后获取API Key

### 2️⃣ 更新 .env 文件

在 `.env` 文件末尾添加：

```bash
# News Provider Configuration
NEWS_PROVIDER=newsapi
NEWSAPI_API_KEY=你的NewsAPI密钥
```

### 3️⃣ 重启服务器

```bash
# 停止当前服务器（Ctrl+C）
cd /Users/huangmochen/Downloads/llm_group-main
python web_app.py
```

## 🧪 测试

```bash
python test_newsapi.py
```

应该看到：
```
✅ Company News: 5 articles
✅ Industry News: 5 articles
✅ Macro News: 5 articles
```

## ✅ 完成！

现在你可以每天运行33次分析（之前只有8次）！

详细设置请参考：[NEWSAPI_SETUP.md](NEWSAPI_SETUP.md)
