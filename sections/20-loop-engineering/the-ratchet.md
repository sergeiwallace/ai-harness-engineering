---
title: "The ratchet"
parent: "Loop Engineering"
nav_order: 4
last_updated: "2026-12-11"
---

{% include page_nav.html %}

# The ratchet

Part of [Loop Engineering]({{ '/sections/20-loop-engineering/' | relative_url }}). The graders that produce its scores are on [Graders: deterministic first]({{ '/sections/24-evaluations/graders.html' | relative_url }}).

![Score over ten rounds. Kept candidates step the best-so-far line up; reverted ones leave it flat, so the line never goes down.]({{ '/assets/images/20-loop-engineering/ratchet.svg' | relative_url }}){: style="width:100%"}

*The ratchet keeps only gains. Illustrative chart drawn for this page.*

A ratchet is a rule that lets the measure move only one way. In a loop, it keeps a candidate only when it is better than the best version so far, and otherwise reverts to that best version. The next round starts from the best, never from the last attempt.

Compare per case, not by the average. An average can rise while one important case breaks:

| Case | Best so far | Candidate |
|---|---|---|
| 1 to 30 | 24 pass | 28 pass |
| 31, a case that always passed | pass, 3 of 3 | fail, 0 of 3 |
| Total | 25 | 28 |

The total rose by three, and a reliable case broke. A per-case ratchet reverts this candidate, or holds it for a confirmation run with more trials. A break in a case that never failed before is unlikely to be noise.

### Compare like with like

Two runs are comparable only if they differ in the candidate alone. Record what else could change the score and refuse to compare runs that differ:

- the model and its version
- the reasoning effort or temperature
- the case set's version
- the grader and its prompt
- the tools and limits the agent had.

A model upgrade between the baseline and the candidate measures the upgrade.

## Sources

- The human checkpoint that a script cannot replace, and the absence of a measured gate in loop 4: Sydney Runkle, [The Art of Loop Engineering](https://www.langchain.com/blog/the-art-of-loop-engineering), LangChain blog, 2026-06-16. Verified 2026-12-09.
- Capability and regression suites, repeated trials, held-out sets: Anthropic, [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents), 2026-01-09. Verified 2026-12-09.
- Averages hiding per-example regressions, and overfitting to the development cases: Dhruv Santhanam, LangChain, [What Is Eval-Driven Development? How to Improve AI Agents](https://www.langchain.com/blog/what-is-eval-driven-development), 2026. Verified 2026-12-09.
- Per-case comparison as the place the climb happens: Google Developers Blog, [Hill-Climbing Agent Quality with Agents CLI Evaluation](https://developers.googleblog.com/hill-climbing-agent-quality-with-agents-cli-evaluation/), 2026. Verified 2026-12-09.
- Paired comparisons and the statistics of eval results: Anthropic, [A statistical approach to model evaluations](https://www.anthropic.com/research/statistical-approach-to-model-evals), 2024. Verified 2026-12-09.
- The one-sided 95 percent upper confidence limit with zero failures is the exact binomial bound under independent trials with a fixed failure probability, computed for this page. The worked example is illustrative.

{% include page_nav.html %}

{% include page_nav.html %}
