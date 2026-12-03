"""Create a new idea file from templates/post.md with the next free ID, then rebuild the index.
Usage: python3 tools/new_post.py "Working title of the post" """
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_index
from posts import POSTS, ROOT, load


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    title = sys.argv[1].strip()
    ids = [int(p["id"]) for p in load() if p["id"].isdigit()]
    new_id = f"{(max(ids) + 1 if ids else 0):02d}"
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")[:60]
    text = (ROOT / "templates" / "post.md").read_text(encoding="utf-8")
    text = text.replace("{{title}}", title).replace("{{id}}", new_id)
    path = POSTS / "ideas" / f"{new_id}-{slug}.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    print(f"created {path.relative_to(ROOT)}")
    build_index.main()


if __name__ == "__main__":
    main()
