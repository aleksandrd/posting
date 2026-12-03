# We moved review upstream to the spec

## Idea

Agents produce code faster than engineers can review it. So we reviewed the spec before any code existed, and code review became a check against a spec that was already approved.

## Metadata

| Field | Value |
| --- | --- |
| ID | 11 |
| Status | Draft |
| Planned date | Thu 21 Jan 2027 |
| Theme | AI-driven software delivery |
| Format | Text |
| Length | About 600 characters before the open slots are filled |
| Card | #12 |

## Sources

- First-hand: the AI-driven delivery rollout I led.
- Harvard paper: time from submission to merge up 56.1% with agents (verify at source before citing).
- A topic engineering leaders were discussing in November 2026: review queues growing with agent-written code.

## Post text

Agents write code faster than people can review it. We stopped trying to win that race and moved the review to the spec.

In our setup business analysts wrote the spec together with QA. Architects and the dev team reviewed it before any code existed. People argue better about a page of plain text than about a large generated diff.

After that, code review had a narrower question: does this do what the approved spec says. [TODO: confirm, and say what code review still caught.]

[TODO: one number. Spec review time against the code review time it replaced.]

It has a cost. A weak spec does more damage now, because everything after it trusts it. [GUESS: confirm with one case.] And for a small change the spec can be heavier than the change.

[Optional outside number, to verify at its source first: a Harvard paper reports time from submission to merge up 56.1% with agents.]

Where do your reviews pile up now?

## Media

None planned yet.

## To do before posting

- Spec review time against the code review it replaced.
- Fill every [TODO] in the text and confirm or cut every [GUESS].
- Dry lines I added, cut any I would not say: "We stopped trying to win that race"; "People argue better about a page of plain text than about a large generated diff.".
