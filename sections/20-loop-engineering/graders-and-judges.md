---
title: "Graders and judges"
parent: "Loop engineering and eval-driven loops"
nav_order: 4
last_updated: "2026-12-09"
---

{% include page_nav.html %}

# Graders and judges

Part of [Loop engineering and eval-driven loops]({{ '/sections/20-loop-engineering/' | relative_url }}).

A grader is the check that turns an output into pass or fail. Use deterministic graders wherever the property can be checked by a program, and use a model as a judge only for what a program cannot check. Treat a model judge as advisory until you have measured how often it agrees with a person on cases you labelled yourself. The grader decides what the loop climbs toward, so a wrong grader produces a confident climb in the wrong direction.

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

## Writing a model judge

A judge is a prompt, and the same care applies as for any prompt. These rules come up across the practitioner and lab guidance:

1. Ask one atomic question with a binary answer. "Does the summary state the customer's problem? yes or no" is gradable; "rate the summary from 1 to 10" is not, because two people (or two judge runs) read the scale differently.
2. Ask for the reason before the verdict, so the verdict follows from something you can read.
3. Give it the rubric and examples of a pass and a fail, taken from real outputs.
4. Keep the judge from a different model family than the generator where you can, and do not tell it which system produced the output. Judges tend to favour outputs like their own.
5. For a comparison of two outputs, run it in both orders. Judges tend to favour the first option shown.
6. Treat a change to the judge's prompt or model as a new grader. Scores from before and after are not comparable.

### Example: one judge prompt

```text
You are checking a support-ticket summary.

Question: does the summary state the customer's actual problem, as written
in the ticket, in the summary's first sentence?

Ticket:
<ticket text>

Summary:
<summary text>

First write one sentence quoting the problem from the ticket. Then answer
PASS or FAIL on its own line.
```

## Calibrate the judge before it blocks anything

Calibrating a judge means measuring how often it agrees with a person who knows the domain. Until you have, its verdicts are suggestions.

1. Take 50 to 100 real outputs. A person who knows the domain labels each pass or fail and writes a one-line reason.
2. Split the labelled outputs: one part for writing and tuning the judge prompt, one part kept aside for measuring it.
3. Run the judge on the kept-aside part.
4. Count four numbers:

| | Person: pass | Person: fail |
|---|---|---|
| Judge: pass | true pass | missed failure |
| Judge: fail | false alarm | caught failure |

5. Report two rates. The true positive rate is the share of real failures the judge catches. The true negative rate is the share of good outputs it passes.

#### Example: a judge for summaries

The kept-aside set has 60 outputs, of which the person failed 15.

| Count | Value |
|---|---|
| Caught failures | 12 of 15, a true positive rate of 80 percent |
| Good outputs passed | 41 of 45, a true negative rate of 91 percent |

A judge that misses one failure in five can advise but should not gate a release on its own. Improve the prompt on the tuning part and measure again on the kept-aside part.

### Two calibration traps

- Your criteria change as you read outputs. Shankar and colleagues call this criteria drift: you need criteria to grade, and grading is how you discover them. Label some outputs before you fix the rubric.
- High agreement can hide a weak judge. If 95 percent of outputs pass, a judge that passes everything agrees with the person 95 percent of the time and catches nothing. Read the two rates, not raw agreement.

## When a model judge may block

| Condition | Why |
|---|---|
| its true positive and true negative rates are measured on outputs it was not tuned on | otherwise you are measuring the tuning |
| the rates are good enough for the cost of a wrong verdict | a judge on a release gate needs higher rates than one that flags drafts |
| its prompt and model are pinned | a silent change to either makes old rates meaningless |
| a person samples its passes | a judge can agree with your labels and still miss what matters, as the next section shows |

## What graders cannot see

A grader checks what it was written to check. Two failure patterns recur:

- The grader and the person agree, and both measure the wrong thing. A 2026 study of user-simulated agent evals (GAUGE) found a judge validated against human satisfaction ratings that carried almost no information about whether the task was done.
- The output satisfies the grader without doing the task. An agent can special-case the test inputs so tests pass. [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }}) covers this as reward hacking.

The defence in both cases is a second, independent check: a different kind of grader, a held-out set, or a person reading a sample.

## Repeated runs

A grader's verdict on one run is one sample. Run each case several times and report both pass@k (any of k runs passed) and pass^k (all k runs passed). [pass@k and pass^k]({{ '/sections/16-logging-and-evaluation/pass-at-k.html' | relative_url }}) has the arithmetic.

## Pitfalls

| Pitfall | What happens | Instead |
|---|---|---|
| A 1-to-10 judge scale | scores drift between runs and reviewers | binary verdicts on atomic questions |
| The generator grading its own work | it praises what it wrote | a separate grader, ideally from another model family |
| A judge with no calibration gating a release | an unknown share of failures ships | measure its rates on held-out human labels first |
| Changing the judge mid-climb | the score moves because the judge changed | pin it for the climb |
| Only deterministic checks on prose | the page is valid and still unclear | add one narrow judge question and a human sample |

## Sources

- Grade outcomes not paths; calibrate model graders against human experts; pass@k and pass^k: Anthropic, [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents), 2026-01-09. Checked accessible 2026-11-24 in an earlier research pass; not re-fetched for this page.
- Binary labels from one domain expert, train and test splits, true positive and true negative rates: Hamel Husain and Shreya Shankar, [AI evals: everything you need to know](https://hamel.dev/blog/posts/evals-faq/), 2026. Checked accessible 2026-11-24; not re-fetched for this page.
- Criteria drift: Shreya Shankar, J.D. Zamfirescu-Pereira, Björn Hartmann, Aditya Parameswaran and Ian Arawjo, [Who validates the validators? Aligning LLM-assisted evaluation of LLM outputs with human preferences](https://arxiv.org/abs/2404.12272), 2024. Checked accessible 2026-11-24; not re-fetched for this page.
- Separating the worker from the judge, and a judge talking itself out of real issues: Prithvi Rajasekaran, Anthropic, [Harness design for long-running application development](https://www.anthropic.com/engineering/harness-design-long-running-apps), 2026-03-24. Checked accessible 2026-11-24; not re-fetched for this page.
- Judge biases toward longer and first-shown answers, and atomic binary criteria: Anthropic, [Building strong safety evaluations](https://www.anthropic.com/research/building-strong-safety-evaluations), 2026-11-13. Checked accessible 2026-11-24; not re-fetched for this page.
- A human-validated judge measuring the wrong construct: Bodhwani, Tran and Wei, [GAUGE: When not to trust LLM-as-a-judge in user-simulated evaluation of task-oriented agents](https://arxiv.org/abs/2609.12191), 2026, preprint. Checked accessible 2026-11-24; not re-fetched for this page.
- Judges favouring answers from their own model: Lianmin Zheng and colleagues, [Judging LLM-as-a-judge with MT-Bench and Chatbot Arena](https://arxiv.org/abs/2306.05685), 2023. Not fetched for this page.
- The page-grading table, judge prompt and calibration numbers are illustrative.

{% include page_nav.html %}
