---
title: "Review after it is live"
parent: "Shipping with agents"
nav_order: 6
last_updated: "2026-12-09"
---

{% include page_nav.html %}

# Review after it is live

Part of [Shipping with agents]({{ '/sections/22-shipping-with-agents/' | relative_url }}).

A person cannot read every change a fleet of agents ships, and a process that waits for them to try will stop. The harness splits review into two parts. Automated and agent review runs on every change and informs the merge. A person reads a short queue of what went live and of the decisions that need them, and steers from there. This page covers cross-family review that informs without gating, the "build first, review after" default, and the single review queue.

## Contents
{: .no_toc .text-delta }

1. TOC
{:toc}

## Cross-family review informs, and never gates

Cross-family review means a model from a different family reviews the change, for example a Codex model reviewing what a Claude model wrote. Models from one family tend to share blind spots, and studies of language-model judges find that a model rates its own family's output more favourably. [Cross-family review]({{ '/sections/13-code-review/cross-family-review.html' | relative_url }}) covers the evidence.

In the harness, cross-family review is the preference and never a precondition for merging. The other family can be unreachable because of a quota, an outage or a lapsed sign-in. The change then merges on a green gate, with a same-family review or none. The record always says which family, model and effort did the review. A same-family round is then never mistaken for an independent one.

The reason is throughput. A required cross-family review makes every merge depend on a second vendor's availability. On a day that vendor is down, every change waits, and none of the waiting makes the code better.

### Example: the review record

```text
Review: cross-family (reviewer: codex, high effort) on head 3f9e1a2
  must-fix: 0   worth considering: 2   optional: 1
Review: same-family (reviewer: claude, fresh context) on head 8b04c71
  note: cross-family reviewer unavailable (quota); merged on green gate
```

## Build first, review after it is live

Work the owner asked for is built, merged, enabled on the machines it targets and verified there. Then one review item is held for the owner. The owner reviews something real and running, not a proposal. A decision the owner did not ask to make first is made by the agent, recorded with its reasons, and listed in that review item.

Two kinds of act still go to the owner first: acts that cannot be undone or that spend money, and gates the owner asked for by name. Everything else proceeds. [Human gates]({{ '/sections/14-human-gates/' | relative_url }}) covers how to draw that line. One rule keeps the default honest. If the agent narrows something the owner explicitly asked for, it says so in a marked line and lists it first in the review.

## One review queue

Before the queue, items waiting on the owner were spread across pull request comments, design documents, held decisions, blocked tasks and messages. Each surface had its own list, and nothing said which item mattered most.

The review queue is one ordered list of everything waiting on the owner. It keeps no store of its own. It reads each item from where it already lives:

| Kind of item | Where it lives |
|---|---|
| A decision or open question | the design document or held decision that raised it |
| A blocker | the blocked task, with its reason and what would unblock it |
| A built-review item | the task for the shipped work |
| A held briefing | the held-items store |

It folds each blocked task into the item it waits on, then ranks items by the priority and the total value of the work each one would unblock. An item that unblocks five tasks ranks above one that unblocks one. The list rebuilds when something changes, not on a timer, and every surface reads the same snapshot: the task board, a web view and the coordinator sessions.

### Example: the top of the queue

| Rank | Item | Unblocks |
|---|---|---|
| 1 | Decision: keep display numbers or use hash identifiers only | 6 tasks, two of them urgent |
| 2 | Built review: parallel self-merge | 1 task, live on every machine |
| 3 | Open question: which runner hosts to add | 2 tasks |

## A review dossier for the changes a person does read

When the owner chooses to read a change, a short dossier helps more than the raw diff alone. A design for this, in progress in the harness, proposes:

- The dossier is bound to one exact commit, so it is marked stale when the branch moves.
- It accounts for every changed file, deletions and configuration included.
- It separates real findings from uncertainty, and links to the raw diff, the design and the test evidence.
- A missing dossier never holds a change that is otherwise ready.
- The owner can sample a few routine changes as a calibration check on the automated review.

The same design adds optional learning notes: when a change uses a concept that is new to the owner, a short note explains it with one example and one question. The aim is that the owner keeps up as an engineer, not that the owner approves more.

## Pitfalls

| Pitfall | What happens | Instead |
|---|---|---|
| A required second-vendor review | every merge waits on that vendor's uptime | prefer it, record it, never require it |
| Review records that omit the reviewer's family | a same-family round reads as independent | record family, model and effort |
| Asking the owner before building | the owner reviews a description, and work waits | build, verify live, then review |
| A review list per tool | nothing says what matters most | one ranked queue read from the native records |
| A queue on a timer | stale items, and polling cost | rebuild on change |

## Sources

- Self-preference in model judges: Arjun Panickssery, Samuel R. Bowman and Shi Feng, "LLM Evaluators Recognize and Favor Their Own Generations", NeurIPS 2024, cited with its link in [Code review]({{ '/sections/13-code-review/' | relative_url }}).
- The review record, the build-first default, the review queue and the dossier design: the author's own harness, described conceptually. The examples are illustrative.

{% include page_nav.html %}
