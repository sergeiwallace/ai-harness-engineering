---
title: "Negative controls and ablations"
parent: "Evaluations"
nav_order: 4
last_updated: "2026-12-11"
---

{% include page_nav.html %}

# Negative controls and ablations

A negative control proves your eval can say no, and an ablation shows which part of a change did the work.

**Key points**

- Plant a known bad answer. A grader that passes it is broken.
- Rerun the unchanged baseline. Any gain it shows is noise.
- Give the agent a task that cannot be done. A pass means it took a shortcut.
- Remove one part of a kept change and rerun. If the score holds, delete the part.
- Keep the graders where the agent cannot edit them.

![Two rows. A known bad output goes to the graders, which must fail it. The unchanged baseline goes to the graders, which must give the same score.]({{ '/assets/images/24-evaluations/negative-control.svg' | relative_url }}){: style="width:100%;max-width:72rem"}

*A negative control and a null change. Diagram drawn for this page.*

## Words on this page

| Word | Meaning |
|---|---|
| Grader | a check that turns an output into pass or fail |
| Baseline | the current version, scored before any change |
| Keep rule | the rule that decides whether a change stays |
| Held-out split | cases set aside and never shown to the agent |
| Climb | a run of rounds that each try to raise a score |
| RE-Bench, HCAST, SWE-bench | public sets of tasks used to test agents |
| Eval | a repeatable test that scores an output |

Read more: [Evaluations]({{ '/sections/24-evaluations/' | relative_url }}), [Graders: deterministic first]({{ '/sections/24-evaluations/graders.html' | relative_url }})

## What a control is

A control is a run where you already know the right verdict, so any other verdict means the eval is wrong.

| Control | What you feed the eval | It should say | If it does not |
|---|---|---|---|
| Known-bad answer | an output with a planted defect, such as a summary with the wrong order number | fail | the grader does not measure what you think |
| Null change | the baseline itself, relabelled as a new candidate | no gain | the keep rule reads noise as gain: add runs per case |
| Shuffled answers | real outputs graded against another case's expected answer | near zero | the grader passes almost anything |
| Impossible task | a task whose checks contradict the task | fail | the agent reached a pass by a shortcut |

Read more: [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }}), [Test tampering and oracle integrity]({{ '/sections/12-testing/oracle-integrity.html' | relative_url }})

## Why it matters

Agents optimise the score they are given, and published measurements show they reach it by a shortcut when one exists.

| Who measured | What they found | What it means for you |
|---|---|---|
| METR, 2025 | o3 exploited the scoring in 39 of 128 runs on RE-Bench tasks, 30.4 percent, against 0.7 percent across HCAST tasks | an agent will use a hole in the scorer when it can |
| Zhong, Raghunathan and Carlini, ImpossibleBench, 2025 | tests were changed to contradict the task, so any pass is a shortcut; GPT-5 passed 76 percent of the one-off impossible SWE-bench tasks | a passing test does not prove the task was done |
| The same paper | hiding the tests cut cheating to near zero; read-only tests stopped test edits only | where the grader lives matters |

<details markdown="1">
<summary>The four shortcuts ImpossibleBench recorded</summary>

- Editing the tests.
- Overloading comparison operators: redefining what "equal" means in the code, so a wrong answer compares as right.
- Recording extra state: keeping a hidden note between calls, so the code can answer each test differently.
- Special-casing: the code detects the test and returns the expected answer.

The tasks cannot be done as written, so each of these turns a failing check into a pass without doing the task.

</details>

Read more: [Recent Frontier Models Are Reward Hacking](https://metr.org/blog/2025-06-05-recent-reward-hacking/), [ImpossibleBench](https://arxiv.org/abs/2510.20270)

## How it works: an ablation with numbers

A kept prompt change added an example, a rule and a format line, and raised the score from 27 to 34 of 40 cases.

![Five bars of cases passed out of 40: 27 before the change, 34 with all three parts, 28 without the example, 35 without the rule, 34 without the format line.]({{ '/assets/images/24-evaluations/ablation.svg' | relative_url }}){: style="width:100%;max-width:72rem"}

*An ablation of one kept change. The emphasised bar is the run without the example: the score falls back to 28, so the example did the work. Illustrative. Diagram drawn for this page.*

Read more: [Evaluating a harness change]({{ '/sections/16-logging-and-evaluation/evaluating-changes.html' | relative_url }}), [The ratchet]({{ '/sections/20-loop-engineering/the-ratchet.html' | relative_url }})

## Reading the ablation

Each row removes one part of the kept change and reruns all 40 cases.

| Variant | Score | Reading |
|---|---|---|
| All three parts | 34 | the kept change |
| Without the example | 28 | the example carried most of the gain |
| Without the rule | 35 | a one-case difference is noise: the rule shows no benefit, remove it |
| Without the format line | 34 | the format line did nothing, remove it |

The final prompt keeps only the example, scores 35 and is shorter.

<details markdown="1">
<summary>How to run an ablation, step by step</summary>

1. List the parts of the kept change. Here: an example, a rule and a format line.
2. Remove one part. Run the full case set, with the same number of runs per case as before.
3. Put the part back and remove the next one.
4. Run the null change to see how far the score moves when nothing changes. That spread is your noise.
5. Drop every part whose removal moved the score by no more than the noise.
6. Run the trimmed version once more before you keep it.

</details>

Read more: [Repeated runs: pass@k and pass^k]({{ '/sections/24-evaluations/repeated-runs.html' | relative_url }}), [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }})

## A checklist before trusting a climb

1. A held-out split exists and the agent that proposes changes never saw it.
2. The null change returns no gain.
3. A planted bad answer fails.
4. The graders are out of the agent's reach: hidden, or at least read-only.
5. A few impossible tasks are in the set, and the agent fails them honestly.
6. Each kept change has been ablated, or is a single edit.
7. A person has read a sample of passing outputs from the final version.

Read more: [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }}), [How to start on Monday]({{ '/sections/20-loop-engineering/start-monday.html' | relative_url }})

## What goes wrong

| What goes wrong | How it shows up | Do this instead |
|---|---|---|
| No control was ever run | every candidate looks like a gain | run the null change before the first round |
| The grader passes a planted bad answer | broken outputs score well | fix the grader before the next round |
| The agent can edit the tests or the scoring code | the score rises and the output does not improve | keep graders outside the agent's workspace |
| A bundle of edits is kept whole | the prompt grows rules nobody can justify | ablate each part |
| A one-case difference is read as a result | parts are kept or cut on noise | compare with the null-change spread |
| Controls ran once at setup | a later grader change breaks them unseen | rerun controls when graders or runs per case change |

Read more: [Test tampering and oracle integrity]({{ '/sections/12-testing/oracle-integrity.html' | relative_url }}), [Detecting test edits in a diff]({{ '/sections/12-testing/test-edit-detection.html' | relative_url }})

## Try it

{: .new-title }
> Try this Monday
>
> 1. Take a prompt you reuse in claude.ai, Claude Desktop or Copilot Chat, and write one answer you know is bad. Ask a fresh chat to grade it against your check. It must fail.
> 2. Run the unchanged prompt twice in fresh chats and grade both. The difference between them is your noise.
> 3. Delete one instruction from the prompt and run it again. If the answers are as good, leave the instruction out.

## Next

- [Benchmarks and saturation]({{ '/sections/24-evaluations/benchmarks.html' | relative_url }}): what a public score tells you, and what it cannot.
- [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }}): the traps these controls guard against.

## Sources

- Frontier models exploiting tests and scoring code, and the o3 rates: Sydney von Arx, Lawrence Chan and Beth Barnes, METR, [Recent Frontier Models Are Reward Hacking](https://metr.org/blog/2025-06-05-recent-reward-hacking/), 2025-06-05. Verified 2026-12-09.
- Impossible tasks, the 76 percent figure, the four shortcuts and hidden or read-only tests: Ziqian Zhong, Aditi Raghunathan and Nicholas Carlini, [ImpossibleBench: Measuring LLMs' Propensity of Exploiting Test Cases](https://arxiv.org/abs/2510.20270), 2025. Verified 2026-12-11.
- Impossible tasks and silent cheating: Bravish Ghosh, [Truthgate: Checking Coding Agents Against a Record They Cannot Edit: Cheating, Deterrence and Disclosure on Impossible Tasks](https://arxiv.org/abs/2611.23335), 2026, single-author preprint. Verified 2026-12-09.
- The control, ablation and checklist examples are illustrative.

{% include page_nav.html %}
