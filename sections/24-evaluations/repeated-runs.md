---
title: "Repeated runs: pass@k and pass^k"
parent: "Evaluations"
nav_order: 3
last_updated: "2026-12-11"
---

{% include page_nav.html %}

# Repeated runs: pass@k and pass^k

Part of [Evaluations]({{ '/sections/24-evaluations/' | relative_url }}).

An agent gives different results on the same input, so one run of a case is one sample. Run each case several times and report two numbers. pass@k is the chance that at least one of k tries succeeds. pass^k is the chance that all k tries succeed.

![Bars for k from 1 to 5 tries at 75 percent per try: pass@k rises from 75 to almost 100 percent, pass^k falls from 75 to 24 percent.]({{ '/assets/images/24-evaluations/pass-at-k.svg' | relative_url }}){: style="width:100%"}

*pass@k and pass^k at 75 percent per try, computed for this page. Diagram drawn for this page.*

## Which one to read

| Question | Read | Why |
|---|---|---|
| Can the agent do this at all? | pass@k | one success is enough, as when a person picks the best of several drafts |
| Can I rely on it every time? | pass^k | every run must work, as in an unattended job |
| Did a change break something? | pass^k at baseline, per case | a case that passed every run before and fails now is unlikely to be noise |

The arithmetic assumes independent tries at a fixed success rate. Runs that share a cache, a seed or a flaky service are correlated, and then the numbers are only a guide. For a keep-or-revert decision, reliability matters most: a task that passes once in five tries is not fixed.

[pass@k and pass^k]({{ '/sections/16-logging-and-evaluation/pass-at-k.html' | relative_url }}), in the logging and evaluation section, works through the arithmetic and the bound a run of passes gives.

## Sources

- pass@k: Mark Chen et al., [Evaluating Large Language Models Trained on Code](https://arxiv.org/abs/2107.03374), 2021. Verified 2026-12-09.
- pass^k: Shunyu Yao et al., [τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains](https://arxiv.org/abs/2406.12045), 2024. Verified 2026-12-09.
- Repeated trials for agents, and pass^k for agents that must be reliable: Anthropic, [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents), 2026-01-09. Verified 2026-12-09.

{% include page_nav.html %}
