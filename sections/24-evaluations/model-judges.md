---
title: "Model judges and how to trust them"
parent: "Evaluations"
nav_order: 2
last_updated: "2026-12-11"
---

{% include page_nav.html %}

# Model judges and how to trust them

Part of [Evaluations]({{ '/sections/24-evaluations/' | relative_url }}).

A model judge is a model given an output and a rubric and asked for a verdict. Use one only for what a program cannot check, such as clarity, tone or fit for an audience. Treat it as advisory until you have measured how often it agrees with a person on cases you labeled yourself.

![A two by two table of 60 labelled outputs: the judge catches 12 of 15 real failures, misses 3, raises 4 false alarms and passes 41 good outputs.]({{ '/assets/images/24-evaluations/judge-calibration.svg' | relative_url }}){: style="width:100%"}

*Calibrating a judge against human labels, with the example numbers from this page. Diagram drawn for this page.*

## Contents
{: .no_toc .text-delta }

1. TOC
{:toc}

## Writing a model judge

A judge is a prompt, and the same care applies as for any prompt. These rules come up across the practitioner and lab guidance:

1. Ask one atomic question with a binary answer. "Does the summary state the customer's problem? yes or no" is gradable. "Rate the summary from 1 to 10" is not, because two people, or two judge runs, read the scale differently.
2. Ask for the reason before the verdict, so the verdict follows from something you can read.
3. Give it the rubric and examples of a pass and a fail, taken from real outputs.
4. Keep the judge from a different model family than the generator where you can, and do not tell it which system produced the output. Judges tend to favor outputs like their own.
5. For a comparison of two outputs, run it in both orders. Judges tend to favor the first option shown.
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
2. Split the labeled outputs: one part for writing and tuning the judge prompt, one part kept aside for measuring it.
3. Run the judge on the kept-aside part.
4. Count four numbers:

| | Person: pass | Person: fail |
|---|---|---|
| Judge: pass | true pass | missed failure |
| Judge: fail | false alarm | caught failure |

5. Report two rates. Here a caught failure counts as the positive event, as in a defect detector. The true positive rate is the share of real failures the judge catches. The true negative rate is the share of good outputs it passes.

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

## Pitfalls

| Pitfall | What happens | Instead |
|---|---|---|
| A 1-to-10 judge scale | scores drift between runs and reviewers | binary verdicts on atomic questions |
| The generator grading its own work | it praises what it wrote | a separate grader, ideally from another model family |
| A judge with no calibration gating a release | an unknown share of failures ships | measure its rates on held-out human labels first |
| Changing the judge mid-climb | the score moves because the judge changed | pin it for the climb |
| Only deterministic checks on prose | the page is valid and still unclear | add one narrow judge question and a human sample |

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
