"""Rebuild posts/INDEX.md from the post files. Run it after you add, move or edit a post.
A post's status is the folder it sits in (ideas, drafts, ready), or Posted when its Metadata says so.
Usage: python3 tools/build_index.py"""
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from posts import POSTS, field, load, set_field

ORDER = ["Posted", "Ready", "Draft", "Idea"]
HEAD = {"Posted": "Posted", "Ready": "Ready", "Draft": "Drafts", "Idea": "Ideas"}


def main():
    posts = load()
    for p in posts:  # keep the Status row in each file in step with its folder
        if field(p["text"], "Status") != p["status"]:
            p["path"].write_text(set_field(p["text"], "Status", p["status"], after="ID"), encoding="utf-8")
    n = {s: sum(p["status"] == s for p in posts) for s in ORDER}
    today = date.today()
    lines = ["# Posts: index", "",
             f"Last updated {today.day} {today.strftime('%b %Y')}. {len(posts)} posts: {n['Posted']} posted, "
             f"{n['Ready']} ready, {n['Draft']} drafts, {n['Idea']} ideas.", ""]
    for s in ORDER:
        rows = [p for p in posts if p["status"] == s]
        if not rows and s == "Posted":
            continue
        lines += [f"## {HEAD[s]}", "", "| ID | Post | Planned | Format |", "| --- | --- | --- | --- |"]
        lines += [f"| {p['id']} | [{p['title']}]({p['rel']}) | {p['planned']} | {p['format']} |" for p in rows]
        lines.append("")
    (POSTS / "INDEX.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"INDEX.md: {len(posts)} posts", n)


if __name__ == "__main__":
    main()
