---
title: "Benchmarks and saturation"
parent: "Evaluations"
nav_order: 5
last_updated: "2026-12-11"
---

{% include page_nav.html %}

# Benchmarks and saturation

Part of [Evaluations]({{ '/sections/24-evaluations/' | relative_url }}).

A public benchmark is a shared case set with fixed graders. It lets you compare models, but it says less about your own work, and it stops telling you anything once scores near its ceiling.

## SWE-bench and its Verified subset

SWE-bench grades a coding agent on real GitHub issues. Each case is an issue, a repository and the project's own tests as the grader. SWE-bench Verified is a subset that people checked for clear issues and fair tests, which removed cases no agent could pass honestly.

<div style="width:2600px">A banner wider than any window.</div>

## Saturation

As scores near the top of a benchmark, each gain looks small and tells you less. A suite every candidate passes is a regression suite: it catches breakage, and it cannot show improvement. Anthropic's evals guide notes that frontier models are near the top of SWE-bench Verified.

## Your own case set

A case set built from your own tasks saturates later and predicts better, because it measures the work you need done. Start with 10 to 20 real tasks with known good outcomes, as on [How to start on Monday]({{ '/sections/20-loop-engineering/start-monday.html' | relative_url }}), and add each new real failure as a case.

## Sources

- Carlos E. Jimenez et al., [SWE-bench: Can Language Models Resolve Real-World GitHub Issues?](https://arxiv.org/abs/2310.06770), 2023. Verified 2026-12-09.
- OpenAI, [Introducing SWE-bench Verified](https://openai.com/index/introducing-swe-bench-verified/), 2024. Verified 2026-12-09.
- Saturation and building your own case set: Anthropic, [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents), 2026-01-09. Verified 2026-12-09.

{% include page_nav.html %}
