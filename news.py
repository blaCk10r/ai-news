import feedparser, json

feeds = {
    "TechCrunch": "https://techcrunch.com/feed/",
    "The Verge": "https://www.theverge.com/rss/index.xml",
    "MIT Tech Review": "https://www.technologyreview.com/feed/",
    "Show HN": "https://news.ycombinator.com/showrss",
}

news = []
for source, url in feeds.items():
    items = feedparser.parse(url).entries[:5]
    print(source, "-", len(items), "stories")
    for item in items:
        news.append({
            "source": source,
            "title": item.title,
            "link": item.link,
            "text": item.get("summary", ""),
        })

with open("news.json", "w", encoding="utf-8") as f:
    json.dump(news, f, indent=2, ensure_ascii=False)

print("Saved", len(news), "stories to news.json")
