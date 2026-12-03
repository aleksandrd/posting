"""Shared helpers for the topic collectors. Python 3 standard library only.
Collectors read PUBLIC data only (APIs and RSS feeds that allow it). Nothing here logs in anywhere or touches LinkedIn."""
import json
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
UA = {"User-Agent": "topic-digest-personal-script/1.0", "Accept": "application/json, application/xml, text/xml, */*"}


def get(url, as_json=True, headers=None, tries=3):
    """GET with retries. Returns parsed JSON (or text). Raises OSError after the last try."""
    h = dict(UA)
    h.update(headers or {})
    for attempt in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=40) as r:
                raw = r.read(8_000_000).decode("utf-8", "replace")
            return json.loads(raw) if as_json else raw
        except urllib.error.HTTPError as e:
            if e.code in (403, 429) and attempt < tries - 1:  # rate limited: wait and retry
                time.sleep(20 * (attempt + 1))
                continue
            raise
        except OSError:
            if attempt == tries - 1:
                raise
            time.sleep(5 * (attempt + 1))


def today():
    return datetime.now(timezone.utc).strftime("%Y-%m-%d")


def out_dir(day=None):
    d = DATA / (day or today())
    d.mkdir(parents=True, exist_ok=True)
    return d


def save(name, obj, day=None):
    p = out_dir(day) / name
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf-8")
    return p
