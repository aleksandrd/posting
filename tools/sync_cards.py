"""Keep one GitHub issue per post, so every post is a card on the project board.
Needs the GitHub CLI (gh), signed in, run inside a clone of your repo.

- A post with no Card row in its Metadata gets a new issue, and the number is written back into the file.
- A post whose issue has the wrong status label (idea, draft, ready, posted) gets the label fixed.
- A post whose title changed gets its issue renamed.
- A posted post gets its issue closed.

Usage: python3 tools/sync_cards.py          (add --dry-run to see what it would do)"""
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from posts import load, section, set_field

LABELS = {"idea": ("c5def5", "Hook and sources, no text yet"),
          "draft": ("fbca04", "Text exists, still needs facts or a final read"),
          "ready": ("0e8a16", "Nothing open, can be posted"),
          "posted": ("5319e7", "Published")}
REPO = "repos/{owner}/{repo}"  # gh fills in the owner and name of the current repository


def gh(args, payload=None):
    r = subprocess.run(["gh", "api"] + args, input=json.dumps(payload) if payload is not None else None,
                       capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(r.stderr.strip() or r.stdout.strip())
    return json.loads(r.stdout) if r.stdout.strip() else {}


def body(p):
    todo = [line[2:] for line in section(p["text"], "To do before posting").splitlines() if line.startswith("- ")]
    return (f"{section(p['text'], 'Idea')}\n\n**Planned:** {p['planned']}\n**Format:** {p['format']}\n"
            f"**Theme:** {p['theme']}\n**File:** `posts/{p['rel']}`\n\n### To do before posting\n\n"
            + "\n".join(f"- [ ] {t}" for t in todo))


def main():
    dry = "--dry-run" in sys.argv
    if not dry:
        have = {label["name"] for label in gh([REPO + "/labels?per_page=100"])}
        for name, (color, desc) in LABELS.items():
            if name not in have:
                gh([REPO + "/labels", "--input", "-"], {"name": name, "color": color, "description": desc})
    for p in load():
        want = p["status"].lower()
        if not p["card"]:
            print(f"{p['id']}: create card [{want}]")
            if not dry:
                issue = gh([REPO + "/issues", "--input", "-"],
                           {"title": f"{p['id']} {p['title']}", "body": body(p), "labels": [want]})
                p["path"].write_text(set_field(p["text"], "Card", f"#{issue['number']}"), encoding="utf-8")
            continue
        num = p["card"].lstrip("#")
        if dry:
            print(f"{p['id']}: card #{num} should be [{want}]")
            continue
        issue = gh([f"{REPO}/issues/{num}"])
        labels = [label["name"] for label in issue["labels"]]
        fixed = [name for name in labels if name not in LABELS] + [want]
        patch = {}
        if issue["title"] != f"{p['id']} {p['title']}":
            patch["title"] = f"{p['id']} {p['title']}"
        if sorted(fixed) != sorted(labels):
            patch["labels"] = fixed
        if want == "posted" and issue["state"] == "open":
            patch["state"] = "closed"
        if patch:
            gh([f"{REPO}/issues/{num}", "-X", "PATCH", "--input", "-"], patch)
            print(f"{p['id']}: card #{num} -> {patch}")


if __name__ == "__main__":
    main()
