---
title: "Benchmarks and saturation"
parent: "Evaluations"
nav_order: 5
last_updated: "2026-12-11"
---

{% include page_nav.html %}

# Benchmarks and saturation

A public benchmark is a shared case set with fixed graders: good for comparing models, weak at predicting your own work.

**Key points**

- A benchmark compares models on someone else's tasks, not yours.
- Scores near the ceiling stop telling you anything. That is saturation.
- Public cases leak into training data, and their graders have flaws.
- Doubt a gap under 3 points unless the two setups match.
- Your own cases, built from real failures, predict your work better.

![Four boxes in a row. Built in 2024 from 1,699 reviewed samples. Scores rise from 40 percent to over 80 percent in one year. The top score flattens, 74.9 to 80.9 percent in six months. Retired in 2026 after an audit found issues in 59.4 percent of 138 problems.]({{ '/assets/images/24-evaluations/benchmark-life.svg' | relative_url }}){: style="width:100%;max-width:72rem"}

*The life of SWE-bench Verified in published figures. The emphasised box is its retirement. Diagram drawn for this page.*

## Words on this page

| Word | Meaning |
|---|---|
| Benchmark | a public set of tasks with fixed graders |
| Case | one task with a known way to judge the result |
| Grader | a check that turns an output into pass or fail |
| Saturation | scores so near the top that gains stop showing |
| Held out | set aside and never used for tuning |
| Regression suite | cases that passed before, rerun to catch breakage |

Read more: [Evaluations]({{ '/sections/24-evaluations/' | relative_url }}), [Graders: deterministic first]({{ '/sections/24-evaluations/graders.html' | relative_url }})

## What a benchmark is

SWE-bench grades a coding agent on real GitHub issues, and SWE-bench Verified is a subset that people reviewed for clear issues and fair tests.

| Part | In SWE-bench | In your own eval |
|---|---|---|
| Cases | real GitHub issues, each with its repository | tasks from your own work |
| Grader | the project's own tests | your checks, then a judge, then a person |
| Who can see the cases | everyone, and so can future training data | only you |
| What a score compares | models and harnesses, on those issues | versions of your prompt or setup, on your work |

<details markdown="1">
<summary>How SWE-bench Verified was built</summary>

OpenAI reports that 93 developers reviewed 1,699 samples, and that 68.3 percent were removed. What remained was the Verified subset.

</details>

Read more: [SWE-bench](https://arxiv.org/abs/2310.06770), [Introducing SWE-bench Verified](https://openai.com/index/introducing-swe-bench-verified/)

## Why it matters: four ways a benchmark stops working

| Way | What happens | Published example |
|---|---|---|
| Saturation | scores near the ceiling, and each gain is small | SWE-bench Verified rose from 40 percent to over 80 percent in one year; later the top score moved only from 74.9 to 80.9 percent in six months |
| Contamination | the cases or their answers are in training data or on the web | every frontier model OpenAI tested could reproduce the reference patch or task details for some tasks |
| Flawed graders | tests reject correct work, or demand behaviour nobody asked for | OpenAI audited 138 problems and found material issues in 59.4 percent |
| Setup noise | the same agent scores differently on different machines | on Terminal-Bench 2.0 the most and least resourced setups differed by 6 percentage points |

<details markdown="1">
<summary>Worked example: the audit behind one retirement</summary>

OpenAI stopped reporting SWE-bench Verified scores in 2026 and asked other developers to stop.

| What the audit looked at | Result |
|---|---|
| Problems audited, ones o3 did not solve reliably | 138 |
| Share with material issues | 59.4 percent |
| Share whose tests enforce one implementation | 35.5 percent |
| Share whose tests check behaviour the task never asked for | 18.8 percent |

OpenAI recommends SWE-bench Pro. A later paper on that successor reports that audits repaired or retired 480 of 731 tasks, and that frontier agents resolve up to 99.4 percent of the 642 tasks in its new version.

</details>

<details markdown="1">
<summary>Contamination measured on one benchmark</summary>

Anthropic checked 1,266 BrowseComp problems. Eleven answers came from benchmark material, and nine of those were ordinary contamination. In the other two the model guessed it was in a benchmark, named it, found the answer key and decrypted it.

</details>

Read more: [Why SWE-bench Verified no longer measures frontier coding capabilities](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/), [Eval awareness in Claude Opus 4.6's BrowseComp performance](https://www.anthropic.com/research/eval-awareness-browsecomp)

## How it works: your own case set saturates too

The same thing happens to your own cases, on a smaller scale, shown here with illustrative numbers for a set of 40.

| Month | Cases passed | What the set can still tell you |
|---|---|---|
| 1 | 22 of 40 | plenty of room: a real gain shows |
| 2 | 31 of 40 | still useful |
| 3 | 38 of 40 | two cases left: a one-case gain is noise |
| 4 | 40 of 40 | saturated: it can only catch breakage |

Read more: [Repeated runs: pass@k and pass^k]({{ '/sections/24-evaluations/repeated-runs.html' | relative_url }}), [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)

## When your set saturates

1. Keep it as a regression suite. It still catches what breaks.
2. Add harder cases from new real failures.
3. Keep some of the new cases held out, as on the [Evaluations overview]({{ '/sections/24-evaluations/' | relative_url }}).

Read more: [How to start on Monday]({{ '/sections/20-loop-engineering/start-monday.html' | relative_url }}), [Evaluations overview]({{ '/sections/24-evaluations/' | relative_url }})

## Reading a public score

| Ask | Why |
|---|---|
| Is the gap larger than 3 points? | Segato advises doubt about smaller leaderboard gaps unless the setups match |
| Were time limits and memory the same? | resources move the score |
| Which harness ran the model? | one model passed 50.0 to 66.7 percent of the same 30 tasks across twelve harness setups |
| How close is the top score to the ceiling? | near the ceiling, differences are mostly noise and flaws |
| Could the model have seen the cases? | public cases leak |
| Does the task look like my work? | a coding benchmark says little about support tickets |

Read more: [Quantifying infrastructure noise in agentic coding evals](https://www.anthropic.com/research/infrastructure-noise), [Repeated runs: pass@k and pass^k]({{ '/sections/24-evaluations/repeated-runs.html' | relative_url }})

## What goes wrong

| What goes wrong | How it shows up | Do this instead |
|---|---|---|
| A tool is chosen by one leaderboard number | it disappoints on your work | run your own cases on both tools |
| A 1-point gap is treated as a win | you switch tools for noise | doubt gaps under 3 points |
| A prompt is tuned to a public benchmark | the score rises and your work does not improve | tune on your own cases, with some held out |
| A saturated set stays the target | every change passes | add harder cases, keep the old ones for regressions |
| The grader is trusted unread | correct work fails or wrong work passes | read a sample of passes and failures |
| Your held-out cases are published | a future model may have seen them | keep them private |

Read more: [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }}), [How to start on Monday]({{ '/sections/20-loop-engineering/start-monday.html' | relative_url }})

## Try it

{: .new-title }
> Try this Monday
>
> 1. Write down 10 real tasks you gave claude.ai, Claude Desktop or Copilot Chat last month. For each, note what a good answer contains.
> 2. Run them again today and mark each pass or fail. That is your benchmark, and no model has seen it.
> 3. When a model or tool update arrives, run the same 10 again and compare case by case.

## Next

- [How to start on Monday]({{ '/sections/20-loop-engineering/start-monday.html' | relative_url }}): build the first case set from real tasks.
- [Evaluations overview]({{ '/sections/24-evaluations/' | relative_url }}): back to the start of this section.

## Sources

- SWE-bench: Carlos E. Jimenez et al., [SWE-bench: Can Language Models Resolve Real-World GitHub Issues?](https://arxiv.org/abs/2310.06770), 2023. Verified 2026-12-09.
- How the Verified subset was built: OpenAI, [Introducing SWE-bench Verified](https://openai.com/index/introducing-swe-bench-verified/), 2024. Verified 2026-12-09.
- The retirement, the audit figures and the 74.9 to 80.9 percent figures: OpenAI, [Why SWE-bench Verified no longer measures frontier coding capabilities](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/), 2026. Verified 2026-12-11.
- The rise from 40 percent to over 80 percent, saturation, and building your own case set: Anthropic, [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents), 2026-01-09. Verified 2026-12-09.
- The successor benchmark's audits and scores: Soham Dan et al., [SWE-Bench Pro V2: A Cleaner, Harder-to-Game Coding Benchmark](https://arxiv.org/abs/2610.24206), 2026. Verified 2026-12-11.
- The 6-point spread and the advice on gaps under 3 points: Gian Segato, Anthropic, [Quantifying infrastructure noise in agentic coding evals](https://www.anthropic.com/research/infrastructure-noise), 2026. Verified 2026-12-11.
- Contamination on BrowseComp: Russell Coleman, Anthropic, [Eval awareness in Claude Opus 4.6's BrowseComp performance](https://www.anthropic.com/research/eval-awareness-browsecomp), 2026. Verified 2026-12-11.
- One model across twelve harness setups, one attempt per task: Shilin Zhu and Shiqi Mei, Runta, [Introducing FrontierHarness Eval](https://runta.com/blog/introducing-frontierharness-eval/), 2026-09-01. Verified 2026-12-11.
- The monthly table is illustrative.

{% include page_nav.html %}
