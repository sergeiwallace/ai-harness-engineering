---
title: "Loop visualization"
nav_order: 30.7
last_updated: "2026-12-11"
---

{% include page_nav.html %}

# An eval-driven loop, step by step

{% assign app_url = "/loop-visualization/app/" | relative_url %}

[Present the visualization]({{ app_url }}){: .btn .btn-primary target="_blank" rel="noopener" }

[![The loop visualization at round 2: the rule adds meds and account, development rises to 10 of 12, held-out falls to 3 of 6, and the ratchet reverts it]({{ '/assets/images/loop-visualization/round-2-reverted.png' | relative_url }}){: style="width: 100%" }]({{ app_url }}){: target="_blank" rel="noopener" }
*Round 2: development rises, held-out falls, and the ratchet reverts the rule.*

- A small hill-climb runs in your browser: an agent tunes a spam rule, a list of words, against labelled cases.
- 12 development cases teach the agent; 6 held-out cases are kept from it.
- The ratchet keeps a rule only when development rises and held-out does not fall.
- Every number on screen is computed from the cases shown, so any count can be checked by eye.
- Arrow keys step, Home restarts, Space plays.

<details markdown="1">
<summary>The four rounds</summary>

| Round | What the rule does | What the loop does |
|---|---|---|
| Baseline | flags messages with "free" | measures the starting point, and runs a negative control, a rule that flags every message, to show the grading can tell a useless rule from a real one |
| 1 | adds "winner" and "claim" | keeps it: development and held-out both improve |
| 2 | adds "meds" and "account", copied from the missed messages | reverts it: development rises but held-out falls, because the new words also match normal messages |
| 3 | drops "free" and adds "cheap" and "urgent" | keeps it: all development cases pass, so the stop rule ends the loop |

Each round spends one round of a five-round budget. The last step is the human checkpoint: the kept rule still misses one held-out spam message, and a person decides whether that is good enough and which cases to add next.

</details>

<details markdown="1">
<summary>Controls and links</summary>

| Control | What it does |
|---|---|
| Right arrow, Page Down or the Next button | Moves one step forward |
| Left arrow, Page Up or the Back button | Moves one step back |
| Home or the Restart button | Goes back to the first step |
| End | Jumps to the last step |
| Space or the Play button | Plays or pauses the steps |

Each step has its own address, such as `loop-visualization/app/#round-2-ratchet`, so a slide or a page can link straight to it. With reduced motion turned on, each step appears at once.

</details>

<details markdown="1">
<summary>How it is built and checked</summary>

The source is in the `viz/loop/` folder of the [repository](https://github.com/sergeiwallace/ai-harness-engineering). The cases and the rules are in `viz/loop/src/problem.js`, and the loop that scores them is in `viz/loop/src/loop.js`.

The site's quality loop drives this page in a headless browser on every change. It clicks and keys through every step at 1920x1080 and 1280x720 and checks four things:

- each move follows a drawn arrow
- the arrows and boxes are uniform, and no label overlaps a line or another label
- nothing is cut off or too small to read
- every number matches the cases and the rule shown

</details>

## Sources

- The loop structure and the human checkpoint: Sydney Runkle, [The Art of Loop Engineering](https://www.langchain.com/blog/the-art-of-loop-engineering), LangChain blog, 2026-06-16. Verified 2026-12-09.
- Held-out sets, regression checks and graders: Anthropic, [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents), 2026-01-09. Verified 2026-12-09.
- The animation uses [Motion](https://motion.dev), MIT license. The bundled libraries and their licenses are listed in [THIRD-PARTY-NOTICES.txt]({{ "/loop-visualization/app/THIRD-PARTY-NOTICES.txt" | relative_url }}).

{% include page_nav.html %}
