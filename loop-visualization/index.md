---
title: "Loop visualization"
nav_order: 30.5
last_updated: "2026-12-11"
---

{% include page_nav.html %}

# An eval-driven loop, step by step

{% assign app_url = "/loop-visualization/app/" | relative_url %}

[Present the visualization]({{ app_url }}){: .btn .btn-primary target="_blank" rel="noopener" }

This page links to a small eval-driven hill-climb that runs in your browser. In an eval-driven loop, an agent proposes a change, graders score it against a fixed set of labelled cases, and a ratchet keeps the change only when the score improves without anything else getting worse. The visualization draws the loop as a diagram and moves the highlight one arrow at a time, so each step follows from the one before.

The toy problem is a spam filter. The rule under tuning is a list of words: a message that contains one of them is flagged as spam. There are 12 labelled development cases, which the agent learns from, and 6 held-out cases, which it never sees. Every number on the screen is computed in the browser by running the rule over the cases shown, so the audience can check any count by eye.

The walk has 26 steps over four rounds:

| Round | What the rule does | What the loop does |
|---|---|---|
| Baseline | flags messages with "free" | measures the starting point, and runs a negative control, a rule that flags every message, to show the grading can tell a useless rule from a real one |
| 1 | adds "winner" and "claim" | keeps it: development and held-out both improve |
| 2 | adds "meds" and "account", copied from the missed messages | reverts it: development rises but held-out falls, because the new words also match normal messages |
| 3 | drops "free" and adds "cheap" and "urgent" | keeps it: all development cases pass, so the stop rule ends the loop |

Each round spends one round of a five-round budget. The last step is the human checkpoint: the kept rule still misses one held-out spam message, and a person decides whether that is good enough and which cases to add next.

These controls work in the visualization:

| Control | What it does |
|---|---|
| Right arrow, Page Down or the Next button | Moves one step forward |
| Left arrow, Page Up or the Back button | Moves one step back |
| Home or the Restart button | Goes back to the first step |
| End | Jumps to the last step |
| Space or the Play button | Plays or pauses the steps |

Each step has its own address, such as `loop-visualization/app/#round-2-ratchet`, so a slide or a page can link straight to it. If the operating system asks for reduced motion, each step appears at once with no animation. The source and the build commands are in the `viz/loop/` folder of the [repository](https://github.com/sergeiwallace/ai-harness-engineering). The cases and the rules are in `viz/loop/src/problem.js`, and the loop that scores them is in `viz/loop/src/loop.js`.

The site's own quality loop drives this page in a headless browser on every change: it clicks and keys through every step at 1920x1080 and 1280x720, checks that each move follows a drawn arrow, that the arrows and boxes are uniform, that nothing is cut off, and that every number on the screen matches the cases and the rule shown. The library choice and the checks are recorded in the repository's decision records.

## Sources

- The loop structure and the human checkpoint: Sydney Runkle, [The Art of Loop Engineering](https://www.langchain.com/blog/the-art-of-loop-engineering), LangChain blog, 2026-06-16. Verified 2026-12-09.
- Held-out sets, regression checks and graders: Anthropic, [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents), 2026-01-09. Verified 2026-12-09.
- The animation uses [Motion](https://motion.dev), MIT license. The bundled libraries and their licenses are listed in [THIRD-PARTY-NOTICES.txt]({{ "/loop-visualization/app/THIRD-PARTY-NOTICES.txt" | relative_url }}).

{% include page_nav.html %}
