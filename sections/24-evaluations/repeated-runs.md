---
title: "Repeated runs: pass@k and pass^k"
parent: "Evaluations"
nav_order: 3
last_updated: "2026-12-11"
---

{% include page_nav.html %}

# Repeated runs: pass@k and pass^k

An agent gives different results on the same input, so one run of a case is one sample.

**Key points**

- Run each case several times. One run is one sample.
- pass@k: at least one of k tries succeeds. Read it when a person picks the best draft.
- pass^k: all k tries succeed. Read it for work that runs unattended.
- At 75 percent per try, three passes in a row happen 42 percent of the time.
- Doubt a small gap between two scores until you know how much one setup varies.

![Bars for k from 1 to 5 tries at 75 percent per try: pass@k rises from 75 to almost 100 percent, pass^k falls from 75 to 24 percent.]({{ '/assets/images/24-evaluations/pass-at-k.svg' | relative_url }}){: style="width:100%;max-width:72rem"}

*pass@k and pass^k at 75 percent per try, computed for this page. Diagram drawn for this page.*

## Words on this page

| Word | Meaning |
|---|---|
| Case | one fixed input with a known way to judge the output |
| Sample | one result out of many that could have come out |
| Baseline | the scores before a change, kept for comparison |
| Pinned | fixed at one version, so it cannot change unnoticed |
| Seed | a number that fixes a program's random choices |
| Cache | saved results that a program reuses instead of redoing work |
| Grader | a check that turns an output into pass or fail |
| Eval | a repeatable test that scores an output |
| Regression | something that worked before and fails now |
| 95 percent confidence | the method gives a right answer 95 times in 100 |

Read more: [Evaluations]({{ '/sections/24-evaluations/' | relative_url }}), [Graders: deterministic first]({{ '/sections/24-evaluations/graders.html' | relative_url }})

## Why one run is not enough

A score from one run per case mixes how good the agent is with how lucky the run was.

![A grid of three cases by five runs. Case A passes five of five, case B passes three of five and case C passes none.]({{ '/assets/images/24-evaluations/five-runs.svg' | relative_url }}){: style="width:100%;max-width:72rem"}

*Three cases run five times each. The emphasised row is case B: one run of it says pass or fail by luck. Illustrative. Diagram drawn for this page.*

Read more: [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents), [Evaluating a harness change]({{ '/sections/16-logging-and-evaluation/evaluating-changes.html' | relative_url }})

## What varies between runs

Three things vary between runs of the same case.

| What varies | Example | What to do |
|---|---|---|
| The model | the same prompt gives a different plan or wording | run each case several times |
| The environment | a slow service, a time limit, less memory | same resources for every run you compare |
| The grader | a model judge changes its verdict | pin the judge, as on [Model judges]({{ '/sections/24-evaluations/model-judges.html' | relative_url }}) |

Read more: [pass@k and pass^k]({{ '/sections/16-logging-and-evaluation/pass-at-k.html' | relative_url }}), [Quantifying infrastructure noise in agentic coding evals](https://www.anthropic.com/research/infrastructure-noise)

## Which number to read

| Question | Read | Why |
|---|---|---|
| Can the agent do this at all? | pass@k | one success is enough, as when a person picks the best of several drafts |
| Can I rely on it every time? | pass^k | every run must work, as in an unattended job |
| Did a change break something? | pass^k at baseline, per case | a case that passed every run before and fails now is unlikely to be noise |

Read more: [pass@k and pass^k]({{ '/sections/16-logging-and-evaluation/pass-at-k.html' | relative_url }})

## How it works: the arithmetic

Here p is the chance that one try succeeds, set to 75 percent as in the chart at the top.

| Tries (k) | pass@k = 1 − (1 − p)^k: at least one succeeds | pass^k = p^k: all succeed |
|---|---|---|
| 1 | 75 percent | 75 percent |
| 2 | 94 percent | 56 percent |
| 3 | 98 percent | 42 percent |
| 4 | 99.6 percent | 32 percent |
| 5 | 99.9 percent | 24 percent |

The same agent looks almost perfect on one number and unreliable on the other. Say which one you report.

<details markdown="1">
<summary>Worked example: how reliable must one try be?</summary>

pass^k for five and ten tries in a row, at different per-try rates. Computed for this page.

| One try succeeds | All of 5 succeed | All of 10 succeed |
|---|---|---|
| 50 percent | 3 percent | 0.1 percent |
| 75 percent | 24 percent | 6 percent |
| 90 percent | 59 percent | 35 percent |
| 95 percent | 77 percent | 60 percent |
| 99 percent | 95 percent | 90 percent |

A job of ten steps that each work 95 percent of the time finishes clean 60 percent of the time.

</details>

<details markdown="1">
<summary>What a clean run of passes proves</summary>

If every one of k runs passed, the true failure rate could still be this high. The limit is 1 − 0.05^(1/k), at 95 percent confidence. Computed for this page.

| Runs, all passed | Failure rate could still be up to |
|---|---|
| 3 | 63 percent |
| 5 | 45 percent |
| 10 | 26 percent |
| 29 | 10 percent |
| 59 | 5 percent |

Three passes in a row do not show that a fix is reliable.

</details>

<details markdown="1">
<summary>Caveat: the arithmetic assumes independent tries</summary>

The formulas assume each try is independent and has the same chance of success. Runs that share a cache, a seed or a flaky service are correlated, and then the numbers are only a guide. Start each run in a fresh session.

</details>

Read more: [pass@k and pass^k]({{ '/sections/16-logging-and-evaluation/pass-at-k.html' | relative_url }}), [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)

## What published results show

| Source | Result | What it shows |
|---|---|---|
| Chen and colleagues, Codex on HumanEval, 2021 | 28.8 percent of problems solved with one sample, 70.2 percent with 100 samples | pass@k rises as k grows |
| Yao and colleagues, τ-bench, 2024 | gpt-4o solved under 50 percent of tasks, and pass^8 fell below 25 percent in the retail domain | pass^k falls as k grows |
| Anthropic, "Demystifying evals for AI agents", 2026 | at 75 percent per trial, three passes in a row happen about 42 percent of the time | the arithmetic on this page |
| Segato, Anthropic, 2026 | on Terminal-Bench 2.0 the most and least resourced setups differed by 6 percentage points | the environment moves the score too; Segato advises doubt about leaderboard gaps under 3 points unless the setups match |

Read more: [Evaluating Large Language Models Trained on Code](https://arxiv.org/abs/2107.03374), [τ-bench](https://arxiv.org/abs/2406.12045)

## Repeated runs inside a loop

1. Run each case 3 to 5 times before any change. Record passes per case, not only the average.
2. Mark the cases that passed every run as reliable.
3. After a change, run each case the same number of times.
4. Compare case by case, using the table in the next section.
5. Before you keep a change, run the winner again on fresh runs.

Read more: [The ratchet]({{ '/sections/20-loop-engineering/the-ratchet.html' | relative_url }}), [Anatomy of an eval-driven loop]({{ '/sections/20-loop-engineering/anatomy-of-an-eval-loop.html' | relative_url }})

## Reading one case, before and after

Each row is one case, run five times before a change and five times after.

| Before the change | After the change | Read it as |
|---|---|---|
| 5 of 5 | 5 of 5 | no change |
| 5 of 5 | 2 of 5 | a regression: revert, or find the cause |
| 3 of 5 | 4 of 5 | within noise: run more before you claim a gain |
| 0 of 5 | 5 of 5 | fixed |

Read more: [The ratchet]({{ '/sections/20-loop-engineering/the-ratchet.html' | relative_url }}), [Evaluating a harness change]({{ '/sections/16-logging-and-evaluation/evaluating-changes.html' | relative_url }})

## What goes wrong

| What goes wrong | How it shows up | Do this instead |
|---|---|---|
| One run per case | the score moves when nothing changed | 3 to 5 runs per case |
| The best of several runs is reported as the score | the score is higher than what users see | say whether it is pass@k or pass^k |
| Only the average is compared | the average rose and a reliable case broke | compare case by case |
| Three passes are taken as proof | the failure shows up a week later | more runs where a failure is costly |
| Scores from two setups are compared | the gap is the environment | same resources and time limits for both |
| Runs share a cache or a seed | repeat runs agree too well | a fresh session for each run |

Read more: [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }})

## Try it

{: .new-title }
> Try this Monday
>
> 1. Pick one prompt you use often in claude.ai, Claude Desktop or Copilot Chat. Write one yes-or-no check for its answer.
> 2. Run the prompt five times, each in a new chat. Mark each answer pass or fail.
> 3. Count. Five of five: rely on it. Three or four: use it when you read the result. Fewer: fix the prompt, then count again.

## Next

- [Negative controls and ablations]({{ '/sections/24-evaluations/controls-and-ablations.html' | relative_url }}): prove the eval can fail, and find which part of a change did the work.
- [pass@k and pass^k]({{ '/sections/16-logging-and-evaluation/pass-at-k.html' | relative_url }}), in the logging and evaluation section, goes through the arithmetic in more detail.

## Sources

- pass@k, and the HumanEval figures: Mark Chen et al., [Evaluating Large Language Models Trained on Code](https://arxiv.org/abs/2107.03374), 2021. Verified 2026-12-09.
- pass^k, and the τ-bench figures: Shunyu Yao et al., [τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains](https://arxiv.org/abs/2406.12045), 2024. Verified 2026-12-09.
- Repeated trials for agents, pass^k for agents that must be reliable, and the 75 percent example: Anthropic, [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents), 2026-01-09. Verified 2026-12-09.
- The 6-point spread and the advice on gaps under 3 points: Gian Segato, Anthropic, [Quantifying infrastructure noise in agentic coding evals](https://www.anthropic.com/research/infrastructure-noise), 2026. Verified 2026-12-11.
- The tables headed "computed for this page" and every count in the loop table are this page's own arithmetic or illustration.

{% include page_nav.html %}
