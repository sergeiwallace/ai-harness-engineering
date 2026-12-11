---
title: "Model judges and how to trust them"
parent: "Evaluations"
nav_order: 2
last_updated: "2026-12-11"
---

{% include page_nav.html %}

# Model judges and how to trust them

A model judge is a model that reads an output and answers one question about it, for the things a program cannot check.

**Key points**

- Use a judge only for what code cannot check: clarity, tone, fit for a reader.
- Ask one yes-or-no question. A score from 1 to 10 drifts between runs.
- Measure the judge against a person's labels before it blocks anything.
- Read two rates: failures caught and good outputs passed. Raw agreement hides the misses.
- Judges favour longer answers, the first option shown and their own writing.

![A two by two table of 60 labelled outputs: the judge catches 12 of 15 real failures, misses 3, raises 4 false alarms and passes 41 good outputs.]({{ '/assets/images/24-evaluations/judge-calibration.svg' | relative_url }}){: style="width:100%;max-width:72rem"}

*Calibrating a judge against human labels, with the example numbers from this page. Diagram drawn for this page.*

## Words on this page

| Word | Meaning |
|---|---|
| Model judge | a model that reads an output and answers one question |
| Calibrate | measure how often the judge agrees with a person |
| Rubric | the written question or rule a judge grades by |
| Model family | the models from one maker, such as Claude or GPT |
| Pinned | fixed at one version, so it cannot change unnoticed |
| Climb | a run of rounds that each try to raise a score |
| Ablation | removing one part to see whether the result changes |

Read more: [Evaluations]({{ '/sections/24-evaluations/' | relative_url }}), [Graders: deterministic first]({{ '/sections/24-evaluations/graders.html' | relative_url }})

## Where a judge fits

A judge comes after the code checks on [Graders: deterministic first]({{ '/sections/24-evaluations/graders.html' | relative_url }}), and before a person.

| Question about a ticket summary | Who answers it | Why |
|---|---|---|
| Is it under 60 words? | code check | a program can count |
| Does it contain the error code? | code check | a program can search |
| Does it state the customer's actual problem? | model judge | needs reading for meaning |
| Is the tone right for an upset customer? | model judge | no rule captures tone |
| Is it safe to send to a regulator? | a person | the cost of a wrong answer is too high |

Read more: [Graders: deterministic first]({{ '/sections/24-evaluations/graders.html' | relative_url }}), [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)

## Why calibration matters

Calibrating a judge means measuring how often it agrees with a person who knows the work.

![Two panels. Judge A passes everything, agrees with the person 95 percent of the time and catches 0 of 5 real failures. Judge B asks one narrow question, agrees 90 percent of the time and catches 4 of 5.]({{ '/assets/images/24-evaluations/agreement-trap.svg' | relative_url }}){: style="width:100%;max-width:72rem"}

*Two judges on the same 100 outputs. The emphasised figure is judge A's catch rate: it agrees most often and catches nothing. Illustrative numbers. Diagram drawn for this page.*

Read more: [AI Evals: Everything You Need to Know](https://hamel.dev/blog/posts/evals-faq/), [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)

## Agreement alone says almost nothing

When most outputs are good, a judge that passes everything agrees with the person almost every time.

| Measured on 100 outputs, 5 of them real failures | Judge A: passes everything | Judge B: one narrow question |
|---|---|---|
| Verdicts that match the person | 95 of 100 | 90 of 100 |
| Share of failures caught | 0 percent | 80 percent |
| Share of good outputs passed | 100 percent | 91 percent |

Judge A looks better on agreement and is useless. Always report the last two rows.

<details markdown="1">
<summary>Worked example: the arithmetic behind the two judges</summary>

One hundred outputs. A person fails 5 and passes 95.

| | Judge A: passes everything | Judge B: one narrow question |
|---|---|---|
| Real failures caught | 0 of 5 | 4 of 5 |
| Good outputs passed | 95 of 95 | 86 of 95 |
| Verdicts that match the person | 0 + 95 = 95 of 100 | 4 + 86 = 90 of 100 |
| Share of failures caught | 0 percent | 80 percent |
| Share of good outputs passed | 100 percent | 91 percent |

Judge A looks better on agreement and is useless. Always report the last two rows.

</details>

Read more: [AI Evals: Everything You Need to Know](https://hamel.dev/blog/posts/evals-faq/)

## How to write one

1. Ask one question with a yes-or-no answer. "Does the summary state the customer's problem?" can be graded. "Rate it from 1 to 10" cannot, because two runs read the scale differently.
2. Ask for the reason before the verdict, so you can read why.
3. Show it one real pass and one real fail.
4. Use a different model family from the one that wrote the output, and do not say which system wrote it.
5. To compare two outputs, run both orders.
6. Treat a change to the judge's prompt or model as a new grader. Old scores no longer compare.

<details markdown="1">
<summary>Example: one judge prompt you can copy</summary>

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

</details>

Read more: [AI Evals: Everything You Need to Know](https://hamel.dev/blog/posts/evals-faq/), [Building Strong Safety Evaluations](https://www.anthropic.com/research/building-strong-safety-evaluations)

## How to calibrate one

1. A person who knows the work labels 50 to 100 real outputs pass or fail, with a one-line reason each.
2. Split the labels: one part for tuning the judge prompt, one part kept aside.
3. Run the judge on the kept-aside part and fill in the four counts.
4. Report the two rates. Improve the prompt on the tuning part, then measure again on the kept-aside part.

Read more: [AI Evals: Everything You Need to Know](https://hamel.dev/blog/posts/evals-faq/), [Who Validates the Validators?](https://arxiv.org/abs/2404.12272)

## Read the two rates

These are the rates for the 60 kept-aside outputs in the figure at the top of the page.

| Rate | Count | Value |
|---|---|---|
| Failures caught, the true positive rate | 12 of 15 | 80 percent |
| Good outputs passed, the true negative rate | 41 of 45 | 91 percent |
| Raw agreement | 53 of 60 | 88 percent, and it hides the 3 misses |

A judge that misses one failure in five can advise. It should not block a release on its own.

<details markdown="1">
<summary>The four counts behind these rates</summary>

| On 60 kept-aside outputs | Person: fail (15) | Person: pass (45) |
|---|---|---|
| Judge: fail | 12 caught | 4 false alarms |
| Judge: pass | 3 missed | 41 passed |

</details>

Read more: [AI Evals: Everything You Need to Know](https://hamel.dev/blog/posts/evals-faq/), [Repeated runs: pass@k and pass^k]({{ '/sections/24-evaluations/repeated-runs.html' | relative_url }})

## Known biases and their fixes

| Bias | What the judge does | Fix | Reported by |
|---|---|---|---|
| Position | favours the first option shown | run both orders and keep only verdicts that agree | Zheng and colleagues, measured |
| Length | favours the longer answer | ask one narrow question, not "which is better" | Zheng and colleagues, measured |
| Self-preference | favours text its own model wrote, which it can recognise | judge with a different model family | Zheng and colleagues, measured; Panickssery and colleagues |
| Leniency | finds a real problem, then talks itself out of it | a separate judge with a strict rubric, reason first | Rajasekaran, Anthropic, "Harness design for long-running application development" |
| Criteria drift | your own standard moves as you read outputs | label some outputs before you fix the rubric | Shankar and colleagues, who named it |

Read more: [Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena](https://arxiv.org/abs/2306.05685), [LLM Evaluators Recognize and Favor Their Own Generations](https://arxiv.org/abs/2404.13076)

## When a judge may block

| Condition | Why |
|---|---|
| Its two rates were measured on outputs it was not tuned on | otherwise you measured the tuning |
| The rates are good enough for the cost of a wrong verdict | a release gate needs higher rates than a draft flag |
| Its prompt and model are pinned | a silent change makes the old rates meaningless |
| A person still reads a sample of its passes | a judge extends human review and does not replace it |

Read more: [Repeated runs: pass@k and pass^k]({{ '/sections/24-evaluations/repeated-runs.html' | relative_url }}), [Negative controls and ablations]({{ '/sections/24-evaluations/controls-and-ablations.html' | relative_url }})

## What goes wrong

| What goes wrong | How it shows up | Do this instead |
|---|---|---|
| A 1-to-10 scale | scores drift between runs and reviewers | yes-or-no answers to narrow questions |
| The writer grades its own work | it praises what it wrote | a separate judge from another model family |
| An unmeasured judge blocks a release | an unknown share of failures ships | measure both rates on kept-aside labels first |
| The judge changes during a climb | the score moves because the judge moved | pin the prompt and the model |
| Only code checks on prose | the page is valid and still unclear | one narrow judge question and a human sample |
| Agreement is the only number reported | a judge that passes everything looks excellent | report failures caught and good outputs passed |

Read more: [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }}), [Negative controls and ablations]({{ '/sections/24-evaluations/controls-and-ablations.html' | relative_url }})

## Try it

{: .new-title }
> Try this Monday
>
> 1. Take 20 answers from your own chats in claude.ai, Claude Desktop or Copilot Chat. Mark each pass or fail yourself, with one line saying why.
> 2. Open a fresh chat. Paste the judge prompt above with one answer at a time, and write its verdict next to yours.
> 3. Count the failures it caught and the good answers it passed. If it misses more than one failure in five, it advises and you decide.

## Next

- [Repeated runs: pass@k and pass^k]({{ '/sections/24-evaluations/repeated-runs.html' | relative_url }}): a judge's verdict on one run is one sample.
- [Negative controls and ablations]({{ '/sections/24-evaluations/controls-and-ablations.html' | relative_url }}): plant a known-bad output and confirm the judge fails it.

## Sources

- Calibrating model graders against human experts: Anthropic, [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents), 2026-01-09. Verified 2026-12-09.
- Pass or fail labels from one domain expert, kept-aside labels, true positive and true negative rates: Hamel Husain, with contributions from Shreya Shankar, [AI Evals: Everything You Need to Know](https://hamel.dev/blog/posts/evals-faq/), 2026. Verified 2026-12-09.
- Criteria drift: Shreya Shankar, J. D. Zamfirescu-Pereira, Björn Hartmann, Aditya Parameswaran and Ian Arawjo, [Who Validates the Validators? Aligning LLM-Assisted Evaluation of LLM Outputs with Human Preferences](https://arxiv.org/abs/2404.12272), 2024. Verified 2026-12-09.
- A judge talking itself out of real issues, and separating the worker from the judge: Prithvi Rajasekaran, Anthropic, [Harness design for long-running application development](https://www.anthropic.com/research/harness-design-long-running-apps), 2026. Verified 2026-12-09.
- Judge biases toward longer and first-shown answers, and narrow yes-or-no criteria: Anthropic, [Building Strong Safety Evaluations](https://www.anthropic.com/research/building-strong-safety-evaluations), 2026. Verified 2026-12-09.
- Position, length and self-preference bias measured: Lianmin Zheng et al., [Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena](https://arxiv.org/abs/2306.05685), 2023. Verified 2026-12-09.
- A judge recognising and favouring its own writing: Arjun Panickssery, Samuel R. Bowman and Shi Feng, [LLM Evaluators Recognize and Favor Their Own Generations](https://arxiv.org/abs/2404.13076), 2024. Verified 2026-12-11.
- The judge prompt and every count on this page are illustrative.

{% include page_nav.html %}
