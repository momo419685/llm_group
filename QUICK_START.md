# ⚡ Quick Start Guide

## 🚀 启动 Dashboard (最简单)

```bash
cd /Users/huangmochen/Downloads/llm_group-main
./START_DASHBOARD.sh
```

然后打开浏览器访问: **http://localhost:8000**

---

## 🎯 3步使用

### 1️⃣ 输入股票信息
```
股票代码: NVDA
分析日期: 2025-06-01
```

### 2️⃣ 点击 "Start Analysis"
实时看到6个智能体的分析进度：
- 📊 Market Analyst (技术分析)
- 💰 Fundamentals Analyst (财务分析)  
- 📰 News Analyst (新闻分析)
- 🐂 Bull Debater (多头观点)
- 🐻 Bear Debater (空头观点)
- 👔 Supervisor (最终决策)

### 3️⃣ 查看结果
- 切换标签页查看各智能体详细分析
- 底部显示最终决策和置信度
- 点击"Export Report"导出完整报告

---

## 🛑 停止服务器

在运行 `web_app.py` 的终端按 `Ctrl+C`

---

## 🔧 环境配置 (首次使用)

创建 `.env` 文件：

```bash
# 使用 DeepSeek (推荐)
LLM_PROVIDER=deepseek
DEEPSEEK_API_KEY=your_key_here
DEEPSEEK_BASE_URL=https://api.deepseek.com/v1
LLM_MODEL=deepseek-chat
SUPERVISOR_MODEL=deepseek-coder

# 金融数据API
FMP_API_KEY=your_fmp_key_here

# 输出语言
OUTPUT_LANGUAGE=english
```

---

## 📞 快速排查

### 问题: 服务器启动失败
```bash
# 检查端口占用
lsof -i :8000

# 安装依赖
pip install -r requirements.txt
```

### 问题: 分析失败
```bash
# 检查配置
python test_model_config.py

# 测试命令行版本
python main.py --ticker AAPL --date 2025-03-15
```

### 问题: WebSocket 连接失败
- 刷新浏览器
- 检查服务器是否运行
- 查看浏览器控制台错误

---

## 📚 更多文档

- [WEB_UI_GUIDE.md](WEB_UI_GUIDE.md) - 详细使用指南
- [DASHBOARD_SUMMARY.md](DASHBOARD_SUMMARY.md) - 技术实现总结
- [MODEL_CONFIGURATION.md](MODEL_CONFIGURATION.md) - 模型配置说明
- [README.md](README.md) - 完整项目文档

---

## 🎨 快速预览

### 界面特点
- 🌙 深色金融科技主题
- ✨ 流畅动画效果
- 📱 手机/平板适配
- ⚡ 实时进度更新
- 🎯 清晰的决策展示

### 支持的股票
所有美股代码，例如：
- NVDA (英伟达)
- AAPL (苹果)
- TSLA (特斯拉)
- MSFT (微软)
- GOOGL (谷歌)
- META (Meta)
- AMZN (亚马逊)

### 分析内容
每次分析包含：
- 技术指标和趋势
- 财务健康状况
- 新闻情绪分析
- 多空双方论证
- 风险分级建议
- 具体操作策略

---

**准备好了吗？运行 `./START_DASHBOARD.sh` 开始吧！** 🚀


