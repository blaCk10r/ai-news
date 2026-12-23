import json, os
from google import genai
from google.genai import types

with open("news.json", encoding="utf-8") as f:
    news = json.load(f)

stories = [{"id": i, "title": n["title"], "text": n["text"][:800]}
           for i, n in enumerate(news)]

prompt = """For each story, write a 2 line summary in simple English, using only the given title and text.
Choose a category: AI, Tech or New Launches.Keep words like "may" and "could". Do not add claims that are not in the text.
Return a JSON list with id, summary and category.
""" + json.dumps(stories)

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

import time
from google.genai import errors

response = None
for model in ["gemini-3.8-flash", "gemini-3.5-flash-lite"]:
    for attempt in range(3):
        try:
            print("Trying", model, "- attempt", attempt + 1)
            response = client.models.generate_content(
                model=model,
                contents=prompt,
                config=types.GenerateContentConfig(response_mime_type="application/json"),
            )
            break
        except errors.ServerError:
            time.sleep(30)
    if response:
        break

if response is None:
    raise SystemExit("Gemini is busy. Try again later.")

for result in json.loads(response.text):
    news[result["id"]].update(summary=result["summary"], category=result["category"])

with open("summaries.json", "w", encoding="utf-8") as f:
    json.dump(news, f, indent=2, ensure_ascii=False)

print("Done. Open summaries.json")
