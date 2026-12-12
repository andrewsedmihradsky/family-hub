"""Fetch Environment Canada weather alerts for Hamilton, Ontario and save them to alerts.json for the family hub.
An empty list means no alerts are in effect, and the hub then shows nothing."""
import json, urllib.request, xml.etree.ElementTree as ET

FEED = "https://weather.gc.ca/rss/alerts/43.255_-79.871_e.xml"  # Hamilton, by coordinates
NS = {"a": "http://www.w3.org/2005/Atom"}
req = urllib.request.Request(FEED, headers={"User-Agent": "family-hub/1.0"})
with urllib.request.urlopen(req, timeout=30) as r:
    root = ET.fromstring(r.read())

alerts = []
for e in root.findall("a:entry", NS):
    title = (e.findtext("a:title", default="", namespaces=NS) or "").strip()
    link_el = e.find("a:link", NS)
    link = link_el.get("href", "") if link_el is not None else ""
    t = title.lower()
    if not title or "no alerts" in t or "no watches or warnings" in t or "ended" in t:
        continue
    alerts.append({"title": title, "link": link})

with open("alerts.json", "w", encoding="utf-8") as f:
    json.dump({"source": "Environment Canada", "alerts": alerts}, f, ensure_ascii=False, indent=1)
print(f"{len(alerts)} alert(s)")
