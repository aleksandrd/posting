"""AI dev tools radar: GitHub repositories in AI-coding / agent topics, ranked by stars gained since the last snapshot.
Uses the public GitHub Search API (works without a token at 10 searches/minute; set GITHUB_TOKEN for more).
A snapshot of star counts is kept in tools/data/github_snapshot.json, so 'stars gained' needs two runs at least a few days apart.
Usage: python3 tools/collect_github.py"""
import json
import os
import sys
import time
import urllib.parse
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import DATA, get, save, today

TOPICS = ["ai-agents", "coding-agent", "ai-coding", "claude-code", "mcp", "agentic-ai", "llm", "ai-coding-assistant",
          "spec-driven-development", "code-review", "developer-tools", "llmops", "agents"]
KEYWORDS = ["coding agent", "spec-driven", "claude code", "agent orchestration", "ai code review", "mcp server"]
SNAP = DATA / "github_snapshot.json"
API = "https://api.github.com/search/repositories?"


def search(q, sort="stars", n=30):
    hdr = {"Accept": "application/vnd.github+json"}
    tok = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if tok and tok != "proxy-injected":
        hdr["Authorization"] = "Bearer " + tok
    url = API + urllib.parse.urlencode({"q": q, "sort": sort, "order": "desc", "per_page": n})
    return get(url, headers=hdr).get("items", [])


def slim(r):
    return {"name": r["full_name"], "url": r["html_url"], "stars": r["stargazers_count"],
            "description": (r.get("description") or "")[:200], "language": r.get("language"),
            "created": r["created_at"][:10], "pushed": r["pushed_at"][:10], "topics": r.get("topics", [])[:8]}


def collect():
    now = datetime.now(timezone.utc)
    month_ago = (now - timedelta(days=30)).strftime("%Y-%m-%d")
    week_ago = (now - timedelta(days=7)).strftime("%Y-%m-%d")
    repos = {}
    queries = [f"topic:{t} pushed:>{week_ago} stars:>500" for t in TOPICS]          # established and active
    queries += [f"topic:{t} created:>{month_ago} stars:>100" for t in TOPICS]       # new this month
    queries += [f'"{k}" in:name,description,readme created:>{month_ago} stars:>150' for k in KEYWORDS]
    for q in queries:
        try:
            for r in search(q):
                repos[r["full_name"]] = slim(r)
        except OSError as e:
            print(f"github: '{q}' failed: {e}", file=sys.stderr)
        time.sleep(6.5)  # stay under 10 searches a minute without a token
    prev = json.loads(SNAP.read_text()) if SNAP.exists() else {"date": None, "stars": {}}
    for r in repos.values():
        before = prev["stars"].get(r["name"])
        r["gained"] = (r["stars"] - before) if before is not None else None
        r["new_this_month"] = r["created"] > month_ago
    stars = dict(prev["stars"])
    stars.update({r["name"]: r["stars"] for r in repos.values()})
    result = {"date": today(), "previous_snapshot": prev["date"],
              "rising": sorted([r for r in repos.values() if r["gained"]], key=lambda r: -r["gained"])[:25],
              "new": sorted([r for r in repos.values() if r["new_this_month"]], key=lambda r: -r["stars"])[:25]}
    SNAP.write_text(json.dumps({"date": today(), "stars": stars}))
    return result


if __name__ == "__main__":
    res = collect()
    p = save("github.json", res)
    print(f"github: {len(res['rising'])} rising, {len(res['new'])} new -> {p}")
    for r in res["new"][:10]:
        print(f"  new {r['stars']:>6}* | {r['name']} | {r['description'][:80]}")
    for r in res["rising"][:10]:
        print(f"  +{r['gained']:>5}* since {res['previous_snapshot']} | {r['name']}")
