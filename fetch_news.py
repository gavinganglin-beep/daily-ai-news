"""
每日AI新闻抓取脚本
使用 agent-reach 工具搜索和抓取最新 AI 新闻
"""
import os
import json
from datetime import datetime
from agent_reach.channels.exa import ExaChannel

def fetch_ai_news():
    """抓取最新 AI Agent 新闻"""
    
    search_queries = [
        "AI Agent latest news 2025",
        "OpenAI Claude AI updates",
        "OpenClaw AI assistant",
        "Agent AI framework"
    ]
    
    all_news = []
    
    for query in search_queries:
        try:
            # 使用 Exa 搜索
            results = ExaChannel().search(query, num_results=5)
            for item in results:
                all_news.append({
                    "title": item.get("title", ""),
                    "url": item.get("url", ""),
                    "source": item.get("source", ""),
                    "date": item.get("date", ""),
                    "query": query
                })
        except Exception as e:
            print(f"搜索 '{query}' 出错: {e}")
    
    # 去重
    seen = set()
    unique_news = []
    for item in all_news:
        if item["url"] not in seen:
            seen.add(item["url"])
            unique_news.append(item)
    
    return unique_news

def format_news_md(news_list):
    """格式化为 Markdown"""
    md = f"# 📰 每日AI新闻 ({datetime.now().strftime('%Y-%m-%d')})\n\n"
    
    for i, item in enumerate(news_list, 1):
        md += f"### {i}. {item['title']}\n"
        md += f"- 来源: {item['source']}\n"
        md += f"- 链接: {item['url']}\n"
        md += f"- 标签: {item['query']}\n\n"
    
    return md

def main():
    print("🔍 正在抓取 AI 新闻...")
    news = fetch_ai_news()
    
    if news:
        print(f"✅ 获取到 {len(news)} 条新闻")
        
        # 保存为 Markdown
        md = format_news_md(news)
        filename = f"news/{datetime.now().strftime('%Y-%m-%d')}.md"
        os.makedirs("news", exist_ok=True)
        
        with open(filename, "w", encoding="utf-8") as f:
            f.write(md)
        
        print(f"📝 已保存到 {filename}")
        
        # 输出到标准输出
        print(md)
    else:
        print("❌ 未获取到新闻")

if __name__ == "__main__":
    main()
