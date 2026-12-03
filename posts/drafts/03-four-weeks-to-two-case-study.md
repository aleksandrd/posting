# How 50+ engineers cut cycle time from about four weeks to about two

## Idea

The case study of the spec-driven AI rollout, told as one story: the six-month pilot on an acquired product, legacy code turned into specs, the spec as the contract, sprints kept as checkpoints, and a framework that did not depend on one tool. A halved cycle time will be doubted unless I say what was measured, over which months, what else changed and what happened to quality.

## Metadata

| Field | Value |
| --- | --- |
| ID | 03 |
| Status | Draft |
| Planned date | Tue 15 Dec 2026 |
| Theme | AI-driven software delivery |
| Format | Text with one chart first, carousel version later |
| Length | About 1,630 characters, carousel of 8 slides later |
| Card | #4 |

## Sources

- First-hand: the AI-driven delivery rollout I led.
- My own work history (Jellyfish and DORA metrics, throughput up 30%).
- AWS AI-DLC (bolts, units of work), which I follow.
- Outside evidence to set the claim against, from my research notes: a Harvard paper finds agents lift issues resolved by 13.7%; leaders in a Bain survey self-report 27% faster releases. Verify each at source before citing.

## Post text

A typical feature at my last engineering organization went from about 4 weeks to about 2. It started with a deadline nobody believed in.

We built regulated wealthtech software: 400,000+ users, 6 product teams, legacy code, and client deadlines that came with financial penalties. Management gave us 6 months to move an acquired product onto our platform. With traditional development the honest answer was no. So one team went all in on AI-driven delivery, from requirements to testing.

We started where the engineers were sure AI would fail, in the legacy code. AI read the acquired product's code and listed every operation, call and parameter. That list became the spec for the rebuild on our stack. It also answered the engineers who said AI can't handle legacy code.

From there the spec was the contract. Business analysts wrote it together with QA, architects and the dev team reviewed it, and people and agents built from the same document. It is close to what AWS describes as its AI-driven development lifecycle.

We kept the sprints, as checkpoints. The real work moved to cycles of hours or days.

The framework did not depend on one tool. Engineers used Claude Code and Codex, with Palantir as the agent runtime. Tools change every quarter, and a process should outlive at least a few of them.

The migration shipped in 6 months, and the approach became the standard for all 50+ engineers. Cycle time went from about 4 weeks to about 2, measured with Jellyfish and DORA metrics. Throughput went up 30% without matching growth in headcount.

[TODO: what exactly was measured and over which months, what else changed in that time, and what happened to quality.]

[TODO: one case where a spec was too heavy for the job.]

What is slowing AI adoption in your team: the tools, the code or the process?

### Carousel outline, for later

1. Cover. About 4 weeks per feature became about 2. How 50+ engineers got there.
2. Where. Regulated wealthtech SaaS, 400,000+ users, 6 product teams, legacy code, client deadlines with financial penalties.
3. The deadline. 6 months to move an acquired product onto our platform. With traditional development the honest answer was no. One team went all in on AI-driven delivery, from requirements to testing.
4. Legacy code became the spec. AI read the acquired product's code and listed every operation, call and parameter. We rebuilt from that list on our stack.
5. The spec was the contract. Business analysts wrote it with QA. Architects and the dev team reviewed it. People and agents built from the same document.
6. We kept the sprints, as checkpoints. The work moved to cycles of hours or days, which AWS AI-DLC calls "bolts".
7. No dependence on one tool. Claude Code and Codex, with Palantir as the agent runtime. Tools change every quarter.
8. Results. Shipped in 6 months and became the standard for all teams. Cycle time from about 4 weeks to about 2 (Jellyfish, DORA). Throughput up 30% with no matching headcount growth. Then the question.

## Media

One chart of cycle time before and after. A carousel of 8 slides later.

## To do before posting

- Define the metric: from which event to which event.
- Name the "before" and "after" months.
- List what else changed in that period.
- Add a quality counter-metric: incidents, defects or change failure rate.
- Say where specs were too heavy for the job.
- Make the chart.
- Dry lines I added, cut any I would not say: "a deadline nobody believed in" and "a process should outlive at least a few of them".
