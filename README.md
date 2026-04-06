# 📰 每日AI新闻

每天自动收集和发布 AI Agent 领域的最新新闻。

## 功能

- 🤖 自动抓取 AI/Agent 最新资讯
- 📅 每日定时更新
- 📱 多平台发布（小红书、Twitter 等）

## 快速开始

```bash
# 安装依赖
pip install -r requirements.txt

# 运行新闻抓取
python fetch_news.py

# 配置定时任务 (GitHub Actions)
# 详见 .github/workflows/daily-news.yml
```

## 配置

1. 复制 `.env.example` 为 `.env`
2. 配置需要的 API Keys
3. 运行 `python fetch_news.py`

## 发布平台

- [ ] 小红书
- [ ] Twitter/X
- [ ] 微信公众号
- [ ] Discord

## License

MIT
