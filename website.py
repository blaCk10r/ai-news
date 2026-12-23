import json
from html import escape

with open("summaries.json", encoding="utf-8") as f:
    news = json.load(f)

page = """<!DOCTYPE html>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>My AI News</title>
<style>body{font-family:sans-serif;max-width:700px;margin:auto;padding:16px}</style>
<h1>My AI News</h1>
<p>Summaries are written by AI. Read the source for full details.</p>
"""

for category in ["AI", "Tech", "New Launches"]:
    page += f"<h2>{category}</h2>"
    for n in news:
        if n.get("category") == category:
            page += f"""<h3>{escape(n['title'])}</h3>
<p>{escape(n.get('summary', ''))}</p>
<a href="{escape(n['link'])}">Read at {escape(n['source'])}</a>"""

with open("index.html", "w", encoding="utf-8") as f:
    f.write(page)

print("Website ready: index.html")
