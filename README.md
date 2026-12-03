# posting

A way to run LinkedIn posting like a small engineering project: one file per post, a status for each, a board, and an AI assistant that does the legwork while you do the talking.

I did not post for 12 years. In December 2026 I started again and built this to keep myself honest. My own posts live here as the worked example. Clone it, empty `posts/`, and use the rest for yours.

## What is in the repo

| Path | What it is |
| --- | --- |
| `posts/ideas/` | Posts with a hook and sources and no text yet |
| `posts/drafts/` | Posts with text that still needs a fact or a final read |
| `posts/ready/` | Posts with nothing open. A post stays here after it goes out |
| `posts/INDEX.md` | Every post with its status and planned date. Generated, do not edit by hand |
| `style/VOICE.md` | The voice every draft follows. Mine is in there now |
| `templates/` | The post file and a plan skeleton |
| `docs/method.md` | The whole process in 8 steps |
| `docs/voice-exercise.md` | How to stop sounding like a machine, in 20 minutes |
| `docs/linkedin-2026.md` | Common posting rules checked against 2026 evidence |
| `docs/commenting.md` | The daily commenting routine |
| `tools/` | Small Python scripts: new post, index, board cards, weekly topic scan |
| `CLAUDE.md` | Instructions the AI assistant follows in this repo |

## How it works

A post moves through three folders. The folder is the status.

```
ideas/  ->  drafts/  ->  ready/  ->  posted (stays in ready/, marked Posted)
```

Every post file has the same six sections: Idea, Metadata, Sources, Post text, Media, To do before posting. The last one is the useful one. It lists the facts still missing, so you always know what to send next.

The work is split like this:

| You | The assistant |
| --- | --- |
| Pick the themes and the point of each post | Proposes a plan and a calendar |
| Supply the facts: numbers, dates, what went wrong | Arranges them into a draft in your voice |
| Cut, rewrite the first two lines, read it aloud | Lists every line it added so you can cut it |
| Post and comment by hand | Keeps files, index and board in step |
| Decide what is true | Checks outside claims and collects weekly topics |

Each post is also a GitHub issue with a label (`idea`, `draft`, `ready`, `posted`), so a project board shows the pipeline at a glance.

## Start in 15 minutes

You need Python 3 and git. An AI coding assistant is optional but it is the point. The GitHub CLI is needed only for the board.

1. Use this repo as a template or clone it, then clear my posts:
   ```
   rm posts/ideas/*.md posts/drafts/*.md posts/ready/*.md
   python3 tools/build_index.py
   ```
2. Open the folder with your assistant. Claude Code reads `CLAUDE.md` by itself. Point any other assistant at that file first.
3. Say: "Read docs/method.md. Here is my CV. I want to post in order to ..." and let it propose themes and a plan.
4. Do the voice exercise in `docs/voice-exercise.md` on your first draft. It replaces `style/VOICE.md` with your voice.
5. Add ideas as they come:
   ```
   python3 tools/new_post.py "The hardest part of the migration was not the code"
   ```
6. Optional board. Create the cards, then make a project from the repo's Projects tab with the Board layout and let it import the open issues. Name the columns Ideas, Drafts, Ready, Posted.
   ```
   python3 tools/sync_cards.py
   ```
7. Optional weekly topic scan. Read `tools/data/<date>/digest.md` afterwards.
   ```
   python3 tools/weekly.py
   ```

## Tailor it to your needs

| You want to change | Where |
| --- | --- |
| Themes and schedule | Your plan, started from `templates/plan.md` |
| How you sound | `style/VOICE.md`, through `docs/voice-exercise.md` |
| The sections of a post file | `templates/post.md`. Keep the Metadata table, the tools read it |
| The topics the weekly scan looks for | `QUERIES` in `tools/collect_hn.py`, `TOPICS` and `KEYWORDS` in `tools/collect_github.py` |
| The newsletters and blogs it reads | `tools/feeds.txt`, one `label \| url` per line |
| What the assistant may and may not do | `CLAUDE.md` |
| Posting rules you follow | `docs/linkedin-2026.md`. It ages, so have your assistant check it again |
| A different network | Nothing here is tied to LinkedIn except the docs. Rewrite `docs/linkedin-2026.md` for your network |
| No AI assistant | It all works by hand. The files, the index and the board do not care who types |
| No board | Skip `sync_cards.py`. `posts/INDEX.md` is enough |

My scan topics are engineering leadership and AI in software delivery. Yours will differ, so change the queries before the first run.

## Rules worth keeping

- The assistant never posts, comments or messages for you. A restricted account ends the project.
- It never invents a fact, a number or a reaction. What is missing is marked `[TODO]`, what is assumed is marked `[GUESS]`.
- Every number has a unit, a baseline and a time frame.
- Nothing private goes into a public repo: no contact details, no employer confidential detail, no notes about other people. Keep your list of people to comment on somewhere else.

## About the example posts

The files under `posts/` are mine, at whatever stage they are. Drafts contain `[TODO]` lines where I still owe a fact. An AI assistant researched and arranged them, and I cut, rewrote and posted by hand. Read them for the shape. Please write your own.

## License

MIT. See `LICENSE`.
