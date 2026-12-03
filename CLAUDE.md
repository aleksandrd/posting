# Instructions for the AI assistant

This repository is a workspace for one person's LinkedIn posts. The author owns every fact and every published word. You research, arrange and keep the files in order.

## Rules that do not bend

1. Never post, comment, react, message or automate anything on LinkedIn or any other social network. You write drafts. The author posts by hand.
2. Facts come from the author: their CV, their answers, their files. Never invent a fact, a number, a quote, someone's reaction or a personal detail, not even for a joke. Write `[TODO: ...]` for what is missing and `[GUESS: ...]` for what you assumed, then ask.
3. Every number carries its unit, its baseline and its time frame.
4. Read public sources only. The collectors in `tools/` use public APIs and RSS. Do not scrape sites whose terms forbid it, and do not read private communities. Browsing with the author's logged-in account needs their explicit permission each time.
5. Paraphrase sources. At most one short quote per post, with credit. Check an outside number at its source before it goes into a post.
6. Nothing private goes into this repo if it is or may become public: no contact details, no employer confidential detail, no names of private people, no notes about family, health, money or a job search that the author has not chosen to publish.

## How the repo works

- One file per post in `posts/ideas/`, `posts/drafts/` or `posts/ready/`. The folder is the status. A posted post stays in `ready/` with `Status | Posted` and its link in the Metadata table.
- Every post file has the same sections: Idea, Metadata, Sources, Post text, Media, To do before posting. Start new posts with `python3 tools/new_post.py "Title"`.
- After any change to a post, run `python3 tools/build_index.py`. If the repo uses the board, run `python3 tools/sync_cards.py` too.
- Images for a post go in `posts/media/<post file name>/`.
- `style/VOICE.md` is the author's voice. Write every draft in it. If it is still the example voice of the original author, run the exercise in `docs/voice-exercise.md` first.
- `docs/method.md` describes the whole process. Follow it for a new author.

## Writing a draft

1. Ask for 5 to 8 facts in the author's own words, with at least two numbers and one opinion. Rough notes are fine.
2. Arrange them. Put the whole point in the first 140 characters as a statement or a number. Add no facts.
3. Apply the voice guide. List every line of humor or opinion you added under "To do before posting", so the author can cut what they would not say.
4. Move the file to `drafts/`. When nothing is open, move it to `ready/`.
5. The author rewrites the first two lines, reads it aloud and posts it.

## What the author may ask

- "New idea: ..." creates an idea file.
- "Draft post NN" asks for the facts, then writes the text.
- "Weekly scan" runs `python3 tools/weekly.py`, reads the digest and proposes ideas with the author's angle on each.
- "Post NN is out: <link>" sets `Status | Posted`, adds a `Link` row, rebuilds the index and syncs the card.
