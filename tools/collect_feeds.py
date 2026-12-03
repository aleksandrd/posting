"""Newsletters and blogs: titles published in the last N days from the RSS/Atom feeds listed in tools/feeds.txt
(one 'label | url' per line, # for comments). Titles and links only; article text is not stored.
Usage: python3 tools/collect_feeds.py [days=7]"""
import re
import sys
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, get, save

FEEDS = ROOT / "feeds.txt"


def when(text):
    text = (text or "").strip()
    if not text:
        return None
    try:
        d = parsedate_to_datetime(text)  # RSS: RFC 822
    except (TypeError, ValueError):
        try:
            d = datetime.fromisoformat(text.replace("Z", "+00:00"))  # Atom: ISO 8601
        except ValueError:
            return None
    return d if d.tzinfo else d.replace(tzinfo=timezone.utc)


def entries(xml_text):
    root = ET.fromstring(xml_text.encode("utf-8"))
    for el in root.iter():
        tag = el.tag.split("}")[-1]
        if tag not in ("item", "entry"):
            continue
        f = {c.tag.split("}")[-1]: c for c in el}
        link = f.get("link")
        href = (link.get("href") or (link.text or "")).strip() if link is not None else ""
        date = next((f[k].text for k in ("pubDate", "published", "updated", "date") if k in f), None)
        yield {"title": re.sub(r"\s+", " ", (f["title"].text or "") if "title" in f else "").strip(),
               "url": href, "date": when(date)}


def collect(days=7):
    since = datetime.now(timezone.utc) - timedelta(days=days)
    out, failed = [], []
    for line in FEEDS.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.lstrip().startswith("#") or "|" not in line:
            continue
        label, url = [s.strip() for s in line.split("|", 1)]
        try:
            for e in entries(get(url, as_json=False)):
                if e["date"] and e["date"] >= since and e["title"]:
                    out.append({"source": label, "title": e["title"], "url": e["url"], "date": e["date"].strftime("%Y-%m-%d")})
        except (OSError, ET.ParseError) as ex:
            failed.append({"source": label, "error": str(ex)[:120]})
    return {"items": sorted(out, key=lambda x: x["date"], reverse=True), "failed": failed}


if __name__ == "__main__":
    res = collect(int(sys.argv[1]) if len(sys.argv) > 1 else 7)
    p = save("feeds.json", res)
    print(f"feeds: {len(res['items'])} articles, {len(res['failed'])} feeds failed -> {p}")
    for f in res["failed"]:
        print(f"  FAILED {f['source']}: {f['error']}")
    for it in res["items"][:20]:
        print(f"  {it['date']} | {it['source']} | {it['title']}")
