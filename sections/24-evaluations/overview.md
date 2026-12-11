---
title: "Evaluations"
permalink: /sections/24-evaluations/
nav_order: 30.5
has_children: true
has_toc: false
last_updated: "2026-12-11"
---

{% include page_nav.html %}

# Evaluations

An evaluation, or eval, is a repeatable test that scores what an AI system produced, so a number decides whether a change helped.

**Key points**

- An eval has three parts: fixed cases, a grader for each case, and a rule that reads the scores.
- Grade with code first, a model judge second and a person at checkpoints.
- Run every case more than once. One pass can be luck.
- Hold some cases back. A gain that shows only on cases you tuned on is not a gain.
- A check has to use the product the way a person does.

![Forty fixed cases: thirty development cases the loop tunes against and ten held-out cases it never sees.]({{ '/assets/images/24-evaluations/case-set.svg' | relative_url }}){: style="width:100%;max-width:72rem"}

*A case set with held-out cases. Diagram drawn for this page.*

## Words on this page

The terms and method follow Anthropic's guide and Hamel Husain's, both linked below, with the full list under [Sources](#sources).

| Word | Meaning |
|---|---|
| Eval | a repeatable test that scores what an AI system produced |
| Case | one input plus a way to judge its output |
| Grader | the check that turns one output into pass or fail |
| Model judge | a model that reads an output and answers one question |
| Agent loop | an AI system working in repeated rounds on one job |
| Climb | a run of rounds that each try to raise a score |

Read more: [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents), [AI Evals: Everything You Need to Know](https://hamel.dev/blog/posts/evals-faq/)

## What an eval is

![Six boxes in a loop: the case set feeds each input to your system, which runs three times and writes outputs. The graders check the outputs and mark pass or fail into a scorecard, which is compared case by case to decide keep or revert.]({{ '/assets/images/24-evaluations/eval-run.svg' | relative_url }}){: style="width:100%;max-width:72rem"}

*One run of an eval. The graders, box 4, are emphasised: they decide what "good" means, so they decide what the loop climbs toward. Diagram drawn for this page.*

Read more: [Anatomy of an eval-driven loop]({{ '/sections/20-loop-engineering/anatomy-of-an-eval-loop.html' | relative_url }}), [Graders: deterministic first]({{ '/sections/24-evaluations/graders.html' | relative_url }})

## The five parts of an eval

| Part | Plain meaning | Example: a prompt that summarizes support tickets |
|---|---|---|
| Case | one input plus a way to judge its output | a ticket, and the two facts a good summary must contain |
| Case set | the list of cases, frozen while you tune | 40 real tickets |
| Grader | the check that turns one output into pass or fail | "the summary contains the error code" |
| Scorecard | the pass or fail for every case | 26 of 30, with the four failures named |
| Keep rule | when a new version replaces the old one | keep it only if no reliable case broke |

Read more: [Anatomy of an eval-driven loop]({{ '/sections/20-loop-engineering/anatomy-of-an-eval-loop.html' | relative_url }}), [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)

## Why it matters

| Without an eval | With an eval |
|---|---|
| "The new prompt feels better" | 21 of 30 became 26 of 30 on the same tickets |
| A fix for one ticket quietly breaks another | the scorecard names the case that broke |
| You test on whichever example is open | the same cases every time |
| An agent loop has no reason to stop or to undo a change | the loop keeps a change only when the score holds |

An agent that improves its own work needs this more than a person does. It tries many changes quickly, and each one needs a verdict that is not the agent's own opinion.

<details markdown="1">
<summary>Two kinds of eval suite: one to climb, one to guard</summary>

Anthropic's guide separates two suites, and a loop needs both.

| Suite | Pass rate when you start | What it is for |
|---|---|---|
| Capability | low, on hard tasks | gives the loop a hill to climb |
| Regression | close to 100 percent | catches a change that breaks what already worked |

- A capability case that passes every time has nothing left to teach. Move it to the regression suite.
- Replace it with a harder case, taken from a real failure.

</details>

Read more: [Anatomy of an eval-driven loop]({{ '/sections/20-loop-engineering/anatomy-of-an-eval-loop.html' | relative_url }}), which shows where the eval sits in that loop, [Evaluating a harness change]({{ '/sections/16-logging-and-evaluation/evaluating-changes.html' | relative_url }}), [AI Evals: Everything You Need to Know](https://hamel.dev/blog/posts/evals-faq/)

## This section in seven pages

| Step | Question it answers | Page |
|---|---|---|
| 1. Case set | What do I test on? | this page |
| 2. Graders | What decides pass or fail? | [Graders: deterministic first]({{ '/sections/24-evaluations/graders.html' | relative_url }}) |
| 3. Model judges | When can a model do the grading? | [Model judges and how to trust them]({{ '/sections/24-evaluations/model-judges.html' | relative_url }}) |
| 4. Repeated runs | Was that pass luck? | [Repeated runs: pass@k and pass^k]({{ '/sections/24-evaluations/repeated-runs.html' | relative_url }}) |
| 5. Controls | Can my graders say no? | [Negative controls and ablations]({{ '/sections/24-evaluations/controls-and-ablations.html' | relative_url }}) |
| 6. A real failure | What if every check passes and the page is broken? | [Case study: green checks, broken page]({{ '/sections/24-evaluations/case-study-green-checks-broken-page.html' | relative_url }}) |
| 7. Benchmarks | Why not use a public leaderboard? | [Benchmarks and saturation]({{ '/sections/24-evaluations/benchmarks.html' | relative_url }}) |

Read more: [Loop Engineering]({{ '/sections/20-loop-engineering/' | relative_url }}), [Further reading: loops, evals and self-improving harnesses]({{ '/sections/20-loop-engineering/further-reading.html' | relative_url }})

## How it works: one climb with numbers

Three versions of a ticket-summary prompt are scored on 30 development cases and 10 held-out cases.

![Paired bars for three versions of a prompt. Version A passes 21 of 30 development cases and 7 of 10 held-out cases. Version B passes 26 and 8. Version C passes 29 development cases and only 6 held-out cases.]({{ '/assets/images/24-evaluations/climb-held-out.svg' | relative_url }}){: style="width:100%;max-width:72rem"}

*Three versions of a ticket-summary prompt, every case run three times. The outlined bar is the one to watch: version C's held-out score falls while its development score rises. Illustrative numbers. Diagram drawn for this page.*

Read more: [The ratchet]({{ '/sections/20-loop-engineering/the-ratchet.html' | relative_url }}), [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }})

## The climb, version by version

| Version | What changed | Development, of 30 | Held out, of 10 | Verdict |
|---|---|---|---|---|
| A | the starting prompt | 21 | 7 | baseline |
| B | one rule: "always include the error code" | 26 | 8 | keep |
| C | five example summaries copied from development tickets | 29 | 6 | revert |

<details markdown="1">
<summary>Worked example: how each number in the table is counted</summary>

| Step | Count |
|---|---|
| Runs in one round | 40 cases x 3 runs = 120 runs |
| A development case passes when | at least 2 of its 3 runs pass |
| A case is reliable when | all 3 of its 3 runs passed for the last kept version |
| Version A, development | 21 of 30 cases pass, 70 percent |
| Version B, development | 26 of 30, 87 percent, a gain of 5 cases |
| Version B, held out | 8 of 10, up from 7 |
| Version C, development | 29 of 30, 97 percent |
| Version C, held out | 6 of 10, down 2 from version B |

A one-case move on ten held-out cases can be noise. A two-case drop while the development score rises is the pattern to act on. [The ratchet]({{ '/sections/20-loop-engineering/the-ratchet.html' | relative_url }}) covers the keep rule.

</details>

Read more: [The ratchet]({{ '/sections/20-loop-engineering/the-ratchet.html' | relative_url }}), [Anatomy of an eval-driven loop]({{ '/sections/20-loop-engineering/anatomy-of-an-eval-loop.html' | relative_url }})

## What the numbers say

1. Version B gains five development cases, and the held-out score moves the same way. Keep it.
2. Version C scores highest on development and drops on the held-out cases. It learned those 30 tickets, not the task. Revert it.
3. The total alone would have picked C.

Read more: [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }}), [Negative controls and ablations]({{ '/sections/24-evaluations/controls-and-ablations.html' | relative_url }})

## The case set: tune on some, hold some back

| Split | Used for | Who may see the results |
|---|---|---|
| Development | scoring every round | the loop, and whoever is writing the change |
| Held out | confirming a kept change | only the keep rule; the writer learns keep or revert, nothing more |

<details markdown="1">
<summary>Caveat: why the held-out results stay secret, and why the set still wears out</summary>

- If the writer of a change learns which held-out cases failed, the next change gets tuned to them. They stop being held out.
- A held-out set checked every round still leaks a little. Changes that happen to suit it survive, and the rest are reverted.
- Refresh the held-out cases between climbs, with new cases from real work.

</details>

Read more: [How to start on Monday]({{ '/sections/20-loop-engineering/start-monday.html' | relative_url }}), [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }})

## Three rules for a case set

- Freeze the cases. An edit to a case changes the score for a reason that has nothing to do with your change.
- Take cases from real work, and include the ones that went badly.
- Split by the thing that could leak. If five tickets came from one customer, they all go on the same side.

Read more: [How to start on Monday]({{ '/sections/20-loop-engineering/start-monday.html' | relative_url }}), [Benchmarks and saturation]({{ '/sections/24-evaluations/benchmarks.html' | relative_url }})

## Run each case more than once

The same prompt on the same input gives different outputs on different runs.

| View of a case | It counts when | Used for |
|---|---|---|
| Capability | at least 2 of its 3 runs pass | the development score the climb tries to raise |
| Reliable | every run passed for the last kept version | the guard: a change that breaks one is reverted |

Three runs per case are enough to flag an unstable case, and they are weak proof that a case is solid.

Read more: [Repeated runs: pass@k and pass^k]({{ '/sections/24-evaluations/repeated-runs.html' | relative_url }}), which has the numbers, [pass@k and pass^k]({{ '/sections/16-logging-and-evaluation/pass-at-k.html' | relative_url }})

## What goes wrong

| What goes wrong | How it shows up | Do this instead |
|---|---|---|
| The cases are edited during a climb | the score moves and nobody knows why | freeze the set and give it a version |
| Only easy cases | everything passes on day one | add cases from real failures |
| One run per case | a lucky pass is counted as a fix | run each case three times or more |
| Every case is used for tuning | the score climbs and real work does not improve | hold some cases back |
| Only the total is read | a case that always passed breaks unnoticed | compare case by case |
| The checks never use the product | every check passes and the page is broken | check it the way a person uses it, as on [Graders]({{ '/sections/24-evaluations/graders.html' | relative_url }}) |

Read more: [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }}), [Negative controls and ablations]({{ '/sections/24-evaluations/controls-and-ablations.html' | relative_url }}), [Case study: green checks, broken page]({{ '/sections/24-evaluations/case-study-green-checks-broken-page.html' | relative_url }})

## Try it

{: .new-title }
> Try this Monday
>
> 1. Pick one prompt you reuse in claude.ai, Claude Desktop or Copilot Chat. Collect ten real inputs it has handled, including three it handled badly.
> 2. In a spreadsheet, write one row per input with the two facts a good answer must contain. That sheet is your case set.
> 3. Run the prompt on all ten, each in a fresh chat, and mark pass or fail. Write the score down before you change anything.

## Next

- [Start here: loops without a custom harness]({{ '/sections/20-loop-engineering/beginner-on-ramp.html' | relative_url }}): the same idea by hand, in a chat app.
- [Anatomy of an eval-driven loop]({{ '/sections/20-loop-engineering/anatomy-of-an-eval-loop.html' | relative_url }}): where the evaluation sits in one round of the loop.
- [Evaluating a harness change]({{ '/sections/16-logging-and-evaluation/evaluating-changes.html' | relative_url }}): the same ideas applied to a change in your own harness.

## Sources

- Cases, graders, capability and regression suites, repeated trials and held-out sets: Anthropic, [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents), 2026-01-09. Verified 2026-12-09.
- Starting from your own real examples and pass or fail labels: Hamel Husain, with contributions from Shreya Shankar, [AI Evals: Everything You Need to Know](https://hamel.dev/blog/posts/evals-faq/), 2026. Verified 2026-12-09.
- Averages hiding per-case regressions, and overfitting to the development cases: Divya Santhanam, LangChain, [What Is Eval-Driven Development? How to Improve AI Agents](https://www.langchain.com/blog/what-is-eval-driven-development), 2026-11-09. Verified 2026-12-11.
- The climb table, its counts and the support-ticket example are illustrative and were written for this page.

{% include page_nav.html %}
