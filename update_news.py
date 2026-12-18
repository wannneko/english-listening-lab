#!/usr/bin/env python3
"""Fetch short BBC World RSS metadata; do not copy full articles."""
import json, re, urllib.request, xml.etree.ElementTree as ET
from datetime import datetime, timezone
from html import unescape
from pathlib import Path

URL = "https://feeds.bbci.co.uk/news/world/rss.xml"
OUT = Path("news.json")
req = urllib.request.Request(URL, headers={"User-Agent": "EnglishListeningLab/5.0 (RSS reader)"})
with urllib.request.urlopen(req, timeout=25) as response:
    payload = response.read(2_000_000)
root = ET.fromstring(payload)
items = []
for node in root.findall(".//item")[:20]:
    def get(tag):
        el = node.find(tag)
        return unescape(re.sub(r"<[^>]+>", " ", el.text or "")).strip() if el is not None else ""
    title, desc, link = get("title"), get("description"), get("link")
    if not title or not link:
        continue
    items.append({"title": title[:300], "description": desc[:1200], "link": link,
                  "published": get("pubDate")[:100], "guid": get("guid")[:500],
                  "source": "BBC World News"})
if not items:
    raise SystemExit("RSS returned no usable items; keeping the previous news.json")
OUT.write_text(json.dumps({"source": "BBC World News RSS", "updatedAt": datetime.now(timezone.utc).isoformat(timespec="seconds"), "items": items}, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"Saved {len(items)} BBC RSS items to {OUT}")
