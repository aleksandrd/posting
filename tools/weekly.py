"""Weekly topic collection: runs every collector and writes tools/data/<date>/digest.md.
A collector that fails (no network, feed down) is reported and skipped; the others still run.
Usage: python3 tools/weekly.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import collect_feeds
import collect_github
import collect_hn
from common import out_dir, save, today


def run(name, fn):
    try:
        return fn()
    except Exception as e:  # one broken source must not stop the weekly run
        print(f"{name}: FAILED {type(e).__name__}: {e}", file=sys.stderr)
        return None


def main():
    hn = run("hn", collect_hn.collect)
    gh = run("github", collect_github.collect)
    feeds = run("feeds", collect_feeds.collect)
    lines = [f"# Topic digest, week ending {today()}", ""]
    lines += ["## Hacker News: most-discussed stories (7 days)", ""]
    if hn:
        save("hn.json", hn)
        lines += [f"- {i['comments']} comments, {i['points']} points [{', '.join(i['themes'])}]: {i['title']} ({i['discussion']})" for i in hn[:20]]
    else:
        lines.append("- not collected this week")
    lines += ["", "## GitHub: tools radar", ""]
    if gh:
        save("github.json", gh)
        if gh["rising"]:
            lines.append(f"Stars gained since {gh['previous_snapshot']}:")
            lines += [f"- +{r['gained']} (now {r['stars']}): {r['name']} - {r['description']}" for r in gh["rising"][:10]]
        else:
            lines.append("First snapshot taken; stars gained will show from the next run.")
        lines += ["", "New this month:"]
        lines += [f"- {r['stars']} stars, created {r['created']}: {r['name']} - {r['description']}" for r in gh["new"][:10]]
    else:
        lines.append("- not collected this week")
    lines += ["", "## Newsletters and blogs (7 days)", ""]
    if feeds:
        save("feeds.json", feeds)
        lines += [f"- {i['date']} {i['source']}: {i['title']} ({i['url']})" for i in feeds["items"][:40]]
        lines += [f"- FAILED {f['source']}: {f['error']}" for f in feeds["failed"]]
    else:
        lines.append("- not collected this week")
    p = out_dir() / "digest.md"
    p.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"digest -> {p}")


if __name__ == "__main__":
    main()
