---
title: "Loop visualization"
parent: "Appendix: work in progress"
nav_order: 1
last_updated: "2026-12-11"
---

{% include page_nav.html %}

# An eval-driven loop, step by step

{% assign app_url = "/loop-visualization/app/" | relative_url %}

[Present the visualization]({{ app_url }}){: .btn .btn-primary target="_blank" rel="noopener" }

[![The visualization at step 9 of 24. On the left, the loop drawn as a ring of eight boxes, with "Ratchet: keep or revert" highlighted and "Round 1, kept" in the middle. On the right, a chart of the score by round: it rises from a baseline of 0.55 to 0.675, marked kept, under a dashed target line at 0.80. Below the chart: 7 of 10 held-out cases pass and 4.10 of 15.00 dollars are spent.]({{ '/assets/images/loop-visualization/round-1-kept.png' | relative_url }}){: style="width:100%"}]({{ app_url }}){: target="_blank" rel="noopener" }

*Step 9 of 24: the ratchet keeps round 1, and the best score rises from 0.55 to 0.675. A screenshot of the visualization. Select it to open the visualization at its first step.*

This page links to an animated walk through one eval-driven agent loop. In an eval-driven loop, an agent proposes a change and graders score the result against a fixed set of test cases. The change is kept when its score shows no regression against the baseline. The visualization shows the loop as a diagram with the current step highlighted. Beside it, a chart shows each round over time, and a caption under both says what happens at that step and why.

The example follows a coding agent that is being tuned to fix more bugs. It has a case set of 40 bug reports and 10 held-out cases that the agent never sees. The 24 steps cover a baseline, a budget and a stop rule, and a first round that is kept. A person then checks the work. A second round adds narrow rules that overfit, and it is reverted when the held-out score falls. The agent gets only a revert notice, never the held-out results. A third round is kept. The loop ends when the money left cannot pay for another round. The kept score is drawn as a line that only rises, which is the ratchet the [anatomy page]({{ "/sections/20-loop-engineering/anatomy-of-an-eval-loop.html" | relative_url }}) describes. The reverted round stays on the chart as a crossed point, so the audience can see what the held-out cases caught. All numbers in the example are illustrative.

The visualization opens in a new tab and works in a 16:9 window. These controls work in it:

| Control | What it does |
|---|---|
| Space or the Play button | Plays or pauses the steps |
| Right and left arrows, or Next and Prev | Moves one step forward or back |
| Home and End | Jumps to the first or last step |
| Speed | Plays at half, normal, one and a half or double speed |
| Step slider | Jumps to any step |

Each step has its own address, such as `loop-visualization/app/#round-2-held-out`, so a slide or a page can link straight to it. If the operating system asks for reduced motion, each step appears at once with no animation. The source, the step data in `viz/loop/src/scenario.json` and the build commands are in the `viz/loop/` folder of the [repository](https://github.com/sergeiwallace/ai-harness-engineering). The library choice is recorded in the repository's decision records.

## Sources

- The loop structure and the human checkpoint: Sydney Runkle, [The Art of Loop Engineering](https://www.langchain.com/blog/the-art-of-loop-engineering), LangChain blog, 2026-06-16. Verified 2026-12-09.
- Held-out sets, regression checks and graders: Anthropic, [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents), 2026-01-09. Verified 2026-12-09.
- The animation uses [Motion](https://motion.dev), MIT license. The bundled libraries and their licenses are listed in [THIRD-PARTY-NOTICES.txt]({{ "/loop-visualization/app/THIRD-PARTY-NOTICES.txt" | relative_url }}).

{% include page_nav.html %}
