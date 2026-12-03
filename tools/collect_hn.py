"""Hacker News: the most-discussed stories of the last N days on engineering leadership and AI in software delivery.
Uses the public Algolia HN Search API (no key). Usage: python3 tools/collect_hn.py [days=7] [min_comments=40]"""
import sys
import time
import urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import get, save

# query -> theme label used in the digest
QUERIES = {
    "engineering manager": "leadership", "engineering leadership": "leadership", "CTO": "leadership",
    "VP engineering": "leadership", "tech lead": "leadership", "layoffs": "market", "hiring engineers": "market",
    "junior developers": "careers", "code review": "ai-delivery", "coding agents": "ai-delivery",
    "AI coding": "ai-delivery", "Claude Code": "ai-delivery", "Codex": "ai-delivery", "Cursor": "ai-delivery",
    "spec-driven": "ai-delivery", "vibe coding": "ai-delivery", "developer productivity": "ai-delivery",
    "legacy code": "ai-delivery", "technical debt": "delivery", "scrum": "delivery", "incident": "delivery",
    "SOC 2": "regulated", "AI Act": "regulated", "compliance": "regulated",
}
API = "https://hn.algolia.com/api/v1/search?"


def collect(days=7, min_comments=40):
    since = int(time.time()) - days * 86400
    seen = {}
    for q, theme in QUERIES.items():
        params = urllib.parse.urlencode({
            "query": q, "tags": "story", "hitsPerPage": 20,
            "numericFilters": f"created_at_i>{since},num_comments>={min_comments}"})
        try:
            hits = get(API + params).get("hits", [])
        except OSError as e:
            print(f"hn: '{q}' failed: {e}", file=sys.stderr)
            continue
        for h in hits:
            item = seen.setdefault(h["objectID"], {
                "title": h.get("title"), "url": h.get("url") or f"https://news.ycombinator.com/item?id={h['objectID']}",
                "discussion": f"https://news.ycombinator.com/item?id={h['objectID']}",
                "points": h.get("points") or 0, "comments": h.get("num_comments") or 0,
                "date": (h.get("created_at") or "")[:10], "themes": [], "matched": []})
            if theme not in item["themes"]:
                item["themes"].append(theme)
            item["matched"].append(q)
        time.sleep(0.3)
    return sorted(seen.values(), key=lambda x: -x["comments"])


if __name__ == "__main__":
    days = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    minc = int(sys.argv[2]) if len(sys.argv) > 2 else 40
    items = collect(days, minc)
    p = save("hn.json", items)
    print(f"hn: {len(items)} stories -> {p}")
    for it in items[:15]:
        print(f"  {it['comments']:>5} comments | {','.join(it['themes'])} | {it['title']}")
