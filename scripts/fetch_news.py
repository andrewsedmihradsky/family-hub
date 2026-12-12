"""Fetch CBC News top stories and save the newest five to news.json for the family hub."""
import json, urllib.request, xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime

FEED = "https://www.cbc.ca/webfeed/rss/rss-topstories"
req = urllib.request.Request(FEED, headers={"User-Agent": "family-hub/1.0 (+https://github.com)"})
with urllib.request.urlopen(req, timeout=30) as r:
    root = ET.fromstring(r.read())

items = []
for it in root.iter("item"):
    title = (it.findtext("title") or "").strip()
    link = (it.findtext("link") or "").strip()
    pub = (it.findtext("pubDate") or "").strip()
    if not title or not link.startswith("http"):
        continue
    try:
        when = parsedate_to_datetime(pub).isoformat()
    except Exception:
        when = ""
    items.append({"title": title, "link": link, "date": when})

items.sort(key=lambda x: x["date"], reverse=True)
if items:
    with open("news.json", "w", encoding="utf-8") as f:
        json.dump({"source": "CBC News", "items": items[:5]}, f, ensure_ascii=False, indent=1)
    print(f"Saved {len(items[:5])} stories")
else:
    raise SystemExit("No stories found; keeping the previous news.json")
