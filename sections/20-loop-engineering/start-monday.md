---
title: "How to start on Monday"
parent: "Loop Engineering"
nav_order: 9
last_updated: "2026-12-11"
---

{% include page_nav.html %}

# How to start on Monday

Part of [Loop Engineering]({{ '/sections/20-loop-engineering/' | relative_url }}).

This is the whole loop as a checklist. You do not need a platform to start: a script that runs the cases and a spreadsheet of results is enough for the first month.

![Six numbered steps: collect real tasks, write code checks first, plant one bad answer, run each task three or more times, keep a change only if nothing got worse, set a budget and a review time.]({{ '/assets/images/20-loop-engineering/start-monday.svg' | relative_url }}){: style="width:100%"}

*Six steps to a first eval-driven loop. Diagram drawn for this page.*

1. Collect 10 to 20 real tasks with known good outcomes. They are your [case set]({{ '/sections/24-evaluations/' | relative_url }}).
2. Write the deterministic checks first, and add a model judge only where code cannot check, as on [Graders: deterministic first]({{ '/sections/24-evaluations/graders.html' | relative_url }}).
3. Plant one bad answer and confirm your graders fail it, as on [Negative controls and ablations]({{ '/sections/24-evaluations/controls-and-ablations.html' | relative_url }}). People skip this step, and it is the one that tells you whether the graders can be trusted.
4. Run each task three or more times, before and after each change, as on [Repeated runs: pass@k and pass^k]({{ '/sections/24-evaluations/repeated-runs.html' | relative_url }}).
5. Keep a change only if nothing reliable got worse, as on [The ratchet]({{ '/sections/20-loop-engineering/the-ratchet.html' | relative_url }}).
6. Set a budget and a review time, then let it run, as on [Long-running autonomy with a person in the loop]({{ '/sections/20-loop-engineering/long-running-autonomy.html' | relative_url }}).

When the loop works by hand, automate what you repeat, or adopt a tool such as Inspect AI, LangSmith or eval-ratchet for the bookkeeping.

## Sources

- Starting small with your own data: Hamel Husain, [Your AI Product Needs Evals](https://hamel.dev/blog/posts/evals/index.html), 2024. Verified 2026-12-09.
- Deterministic graders first, repeated trials and reference solutions: Anthropic, [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents), 2026-01-09. Verified 2026-12-09.

{% include page_nav.html %}
