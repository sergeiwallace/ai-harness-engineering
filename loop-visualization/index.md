---
title: "Loop visualization"
parent: "Appendix: work in progress"
nav_order: 1
last_updated: "2026-12-11"
---

{% include page_nav.html %}

# An eval-driven loop, step by step

{% assign app_url = "/loop-visualization/app/" | relative_url %}

A small hill-climb runs in your browser, so you can watch each step of an eval-driven loop and check every number.

### Key points

- An agent tunes a spam rule, a list of words, against labelled messages.
- 12 development cases teach the agent; 6 held-out cases are hidden from it.
- Keep a rule only if development rises and held-out does not fall.
- Every number on screen is computed from the cases shown.

[Present the visualization]({{ app_url }}){: .btn .btn-primary target="_blank" rel="noopener" }

[![The loop visualization at round 2: the rule adds meds and account, development rises to 10 of 12, held-out falls to 3 of 6, and the ratchet reverts it]({{ '/assets/images/loop-visualization/round-2-reverted.png' | relative_url }}){: style="width: 100%" }]({{ app_url }}){: target="_blank" rel="noopener" }
*Round 2: development rises, held-out falls, and the ratchet reverts the rule. Screenshot of this site's loop visualization.*

## Why the held-out cases matter

A development case is one the agent sees while it tunes the rule. A held-out case is one it never sees, so it shows whether a gain carries over to new messages.

| Round 2 rule: free, winner, claim, meds, account | Judged on development cases only | Judged on development and held-out cases |
|---|---|---|
| Development cases right | 10 of 12, up from 9 | 10 of 12, up from 9 |
| Held-out cases right | not looked at | 3 of 6, down from 4 |
| Verdict | kept | reverted |
| Why | "account" matched the missed spam | "account" also matches a normal message |

## The four rounds

Each round, the agent proposes a rule, the loop grades it on both case sets, and the ratchet keeps it or goes back to the best kept rule.

| Round | What the rule does | Development | Held-out | Ratchet |
|---|---|---|---|---|
| Baseline | flags messages with "free" | 7 of 12 | 3 of 6 | kept, as the starting point |
| 1 | adds "winner" and "claim" | 9 of 12 | 4 of 6 | kept: both rise |
| 2 | adds "meds" and "account", copied from the misses | 10 of 12 | 3 of 6 | reverted: held-out falls |
| 3 | drops "free", adds "cheap" and "urgent" | 12 of 12 | 5 of 6 | kept: both rise |

<details markdown="1">
<summary>Controls and links for presenting</summary>

| Control | What it does |
|---|---|
| Right arrow, Page Down or the Next button | Moves one step forward |
| Left arrow, Page Up or the Back button | Moves one step back |
| Home or the Restart button | Goes back to the first step |
| End | Jumps to the last step |
| Space or the Play button | Plays or pauses the steps |

Each step has its own address, such as `loop-visualization/app/#round-2-ratchet`, so a slide or a page can link straight to it. With reduced motion turned on, each step appears at once.

</details>

## What goes wrong, and what catches it

| What goes wrong | Where the demo shows it | What catches it |
|---|---|---|
| The rule fits the cases it was tuned on, not new messages | Round 2 | The held-out cases and the ratchet |
| The grading cannot tell a useless rule from a real one | The baseline step | A negative control: "flag every message" gets 6 of 12, below the baseline's 7 |
| The loop never stops | Every round | A budget of five rounds and a stop rule: stop when all 12 development cases pass |
| A rule that passes every check still misses something | The last step | A person: the kept rule still misses "Lowest loan rates, apply now" |

<details markdown="1">
<summary>How the demo is built and checked</summary>

The source is in the `viz/loop/` folder of the [repository](https://github.com/sergeiwallace/ai-harness-engineering). The cases and the rules are in `viz/loop/src/problem.js`, and the loop that grades them is in `viz/loop/src/loop.js`.

The site's quality loop drives the demo in a headless browser on every change. It clicks and keys through every step at 1920x1080 and 1280x720 and checks that:

- each move follows a drawn arrow
- the arrows and boxes are uniform, and no label overlaps a line or another label
- nothing is hidden, cut off, too small or too faint to read
- every number matches the cases and the rule shown

</details>

{: .new-title }
> Try this Monday
>
> 1. Write ten short examples of a task with the answer you want, for example emails marked "reply today" or "can wait". Set three aside.
> 2. Ask Claude, ChatGPT or Copilot for an instruction that sorts them. Count how many of the seven it gets right, then try the three it never saw.
> 3. Change the instruction once. Keep the change only if the seven do better and the three do no worse, and write down both counts each round.

## Sources

- The loop structure and the human checkpoint: Sydney Runkle, [The Art of Loop Engineering](https://www.langchain.com/blog/the-art-of-loop-engineering), LangChain blog, 2026-06-16. Verified 2026-12-09.
- Held-out sets, regression checks and graders: Anthropic, [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents), 2026-01-09. Verified 2026-12-09.
- The animation uses [Motion](https://motion.dev), MIT license. The bundled libraries and their licenses are listed in [THIRD-PARTY-NOTICES.txt]({{ "/loop-visualization/app/THIRD-PARTY-NOTICES.txt" | relative_url }}).

{% include page_nav.html %}
