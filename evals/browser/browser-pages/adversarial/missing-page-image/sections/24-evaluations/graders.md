---
title: "Graders: deterministic first"
parent: "Evaluations"
nav_order: 1
redirect_from:
  - /sections/20-loop-engineering/graders-and-judges.html
last_updated: "2026-12-11"
---

{% include page_nav.html %}

# Graders: deterministic first

Part of [Evaluations]({{ '/sections/24-evaluations/' | relative_url }}). The loop that uses these graders is on [Anatomy of an eval-driven loop]({{ '/sections/20-loop-engineering/anatomy-of-an-eval-loop.html' | relative_url }}).

A grader is the check that turns an output into pass or fail. Use deterministic graders wherever the property can be checked by a program, and use a model as a judge only for what a program cannot check. The grader decides what the loop climbs toward, so a wrong grader produces a confident climb in the wrong direction.

![Three steps from cheapest to costliest: code checks every round, model judges for what code cannot check, and a person at checkpoints.]({{ '/assets/images/24-evaluations/grader-ladder.svg' | relative_url }}){: style="width:100%"}

*Graders, deterministic first. Diagram drawn for this page.*

## Contents
{: .no_toc .text-delta }

1. TOC
{:toc}

## Two kinds of grader

| Kind | What it is | Strengths | Weaknesses |
|---|---|---|---|
| Deterministic | a program: a test, a regex, a schema check, a link checker, a diff against a known answer | gives the same verdict every time, costs almost nothing, cannot be argued with | checks only what someone thought to write down |
| Model judge | a model given the output and a rubric, asked for a verdict | can check meaning, tone, completeness and fit for an audience | varies between runs, has known biases, can be persuaded by the output it grades |

### Deterministic first

Order the graders so the cheap, exact ones run first, and the model judge runs only on outputs that passed them. An output with a broken link or invalid JSON fails without spending a judge call.

#### Example: grading a generated how-to page

| Order | Grader | Kind | Fails the page when |
|---|---|---|---|
| 1 | front matter parses and has a title | deterministic | the YAML is invalid or the title is missing |
| 2 | every internal link resolves | deterministic | a link points to a page that does not exist |
| 3 | every code block runs | deterministic | a shell example exits non-zero in a clean container |
| 4 | no banned phrases | deterministic | the page contains a phrase from a style list |
| 5 | "does each section define its terms before using them?" | model judge | the judge answers no, with the term it found |

Graders 1 to 4 settle most failures. The judge answers one narrow question.

## Grade the outcome, not the route

Agents often find a valid path the case author did not expect. A grader that checks the steps ("it must call the search tool first") fails a correct answer reached another way. Grade the final state: the file contents, the test results, the answer. Anthropic's guide to agent evals makes the same recommendation.

Check the route only when the route is the requirement, for example "the agent must ask before deleting files".

## What graders cannot see

A grader checks what it was written to check. Two failure patterns recur:

- The grader and the person agree, and both measure the wrong thing. A 2026 study of user-simulated agent evals (GAUGE) found a judge validated against human satisfaction ratings that carried almost no information about whether the task was done.
- The output satisfies the grader without doing the task. An agent can special-case the test inputs so tests pass. [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }}) covers this as reward hacking.

The defense in both cases is a second, independent check: a different kind of grader, a held-out set, or a person reading a sample.

## Repeated runs

A grader's verdict on one run is one sample. Run each case several times and report both pass@k (any of k runs passed) and pass^k (all k runs passed). [pass@k and pass^k]({{ '/sections/16-logging-and-evaluation/pass-at-k.html' | relative_url }}) has the arithmetic.

For the judge itself, see [Model judges and how to trust them]({{ '/sections/24-evaluations/model-judges.html' | relative_url }}).

## Pitfalls

| Pitfall | What happens | Instead |
|---|---|---|

![A missing chart]({{ '/assets/images/no-such-chart.svg' | relative_url }})

## Sources

- Grade outcomes not paths; calibrate model graders against human experts; pass@k and pass^k: Anthropic, [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents), 2026-01-09. Verified 2026-12-09.
- Binary labels from one domain expert, train and test splits, true positive and true negative rates: Hamel Husain, with contributions from Shreya Shankar, [AI Evals: Everything You Need to Know](https://hamel.dev/blog/posts/evals-faq/), 2026. Verified 2026-12-09.
- Criteria drift: Shreya Shankar, J. D. Zamfirescu-Pereira, Björn Hartmann, Aditya Parameswaran and Ian Arawjo, [Who Validates the Validators? Aligning LLM-Assisted Evaluation of LLM Outputs with Human Preferences](https://arxiv.org/abs/2404.12272), 2024. Verified 2026-12-09.
- Separating the worker from the judge, and a judge talking itself out of real issues: Prithvi Rajasekaran, Anthropic, [Harness design for long-running application development](https://www.anthropic.com/research/harness-design-long-running-apps), 2026. Verified 2026-12-09.
- Judge biases toward longer and first-shown answers, and atomic binary criteria: Anthropic, [Building Strong Safety Evaluations](https://www.anthropic.com/research/building-strong-safety-evaluations), 2026. Verified 2026-12-09.
- A human-validated judge measuring the wrong construct: Umesh Bodhwani, Thanh Tran and Kai Wei, [GAUGE: When Not to Trust LLM-as-a-Judge in User-Simulated Evaluation of Task-Oriented Agents](https://arxiv.org/abs/2609.12191), 2026, preprint. Verified 2026-12-09.
- Judges favoring answers from their own model: Lianmin Zheng et al., [Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena](https://arxiv.org/abs/2306.05685), 2023. Verified 2026-12-09.
- The page-grading table, judge prompt and calibration numbers are illustrative.

{% include page_nav.html %}
