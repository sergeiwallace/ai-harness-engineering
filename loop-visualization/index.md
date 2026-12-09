---
title: "Loop visualization"
nav_exclude: true
last_updated: "2026-12-09"
---

# An eval-driven loop, step by step

{% assign app_url = "/loop-visualization/app/" | relative_url %}

[Present the visualization]({{ app_url }}){: .btn .btn-primary target="_blank" rel="noopener" }

This page links to an animated walk through one eval-driven agent loop. In an eval-driven loop, an agent proposes a change and graders score the result against a fixed set of test cases. The change is kept only when the score improves. The visualization shows the loop as a diagram with the current step highlighted. Beside it, a chart shows each round over time, and a caption under both says what happens at that step and why.

The example follows a coding agent that is being tuned to fix more bugs. It has a case set of 40 bug reports and 10 held-out cases that the agent never sees. The 24 steps cover a baseline, a budget and a stop rule, and a first round that is kept. A person then checks the work, a second round overfits and is reverted when the held-out score falls, and a third round is kept. The loop ends when the money left cannot pay for another round. The kept score is drawn as a line that only rises, which is the ratchet the [anatomy page]({{ "/sections/20-loop-engineering/anatomy-of-an-eval-loop.html" | relative_url }}) describes. The reverted round stays on the chart as a crossed point, so the audience can see what the held-out cases caught. All numbers in the example are illustrative.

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
- Overfitting to the tuning set: Dhruv Santhanam, LangChain, [What is eval-driven development?](https://www.langchain.com/blog/what-is-eval-driven-development), 2026-11-09. Checked accessible 2026-11-24; not re-fetched for this page.
- The animation uses [Motion](https://motion.dev), MIT licence. The bundled libraries and their licences are listed in [THIRD-PARTY-NOTICES.txt]({{ "/loop-visualization/app/THIRD-PARTY-NOTICES.txt" | relative_url }}).
