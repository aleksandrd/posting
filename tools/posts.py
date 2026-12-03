"""Shared reading of post files for the tools in this folder. Python 3 standard library only."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
POSTS = ROOT / "posts"
FOLDERS = {"ideas": "Idea", "drafts": "Draft", "ready": "Ready"}


def field(text, name):
    m = re.search(r"^\| " + re.escape(name) + r" \| (.*?) \|$", text, flags=re.M)
    return m.group(1).strip() if m else ""


def set_field(text, name, value, after="Length"):
    """Replace a Metadata row, or add it after the row named `after`."""
    row = f"| {name} | {value} |"
    if field(text, name) or re.search(r"^\| " + re.escape(name) + r" \| ", text, flags=re.M):
        return re.sub(r"^\| " + re.escape(name) + r" \| .*$", row, text, flags=re.M)
    return re.sub(r"(^\| " + re.escape(after) + r" \| .*$)", r"\1\n" + row, text, count=1, flags=re.M)


def section(text, name):
    m = re.search(r"^## " + re.escape(name) + r"\n\n(.*?)(?=\n## |\Z)", text, flags=re.M | re.S)
    return m.group(1).strip() if m else ""


def load():
    """Every post as a dict, sorted by ID. Status comes from the folder, or 'Posted' if the file says so."""
    out = []
    for folder, status in FOLDERS.items():
        for p in sorted((POSTS / folder).glob("*.md")):
            t = p.read_text(encoding="utf-8")
            if field(t, "Status") == "Posted":
                status_now = "Posted"
            else:
                status_now = status
            out.append({
                "path": p, "rel": f"{folder}/{p.name}", "text": t, "status": status_now,
                "title": t.split("\n", 1)[0].lstrip("# ").strip(),
                "id": field(t, "ID") or p.name.split("-")[0],
                "planned": field(t, "Planned date") or "Open",
                "format": field(t, "Format"), "theme": field(t, "Theme"), "card": field(t, "Card"),
            })
    return sorted(out, key=lambda x: x["id"])
