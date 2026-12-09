---
title: "Anatomy of an eval-driven loop"
parent: "Loop engineering and eval-driven loops"
nav_order: 3
last_updated: "2026-12-09"
---

{% include page_nav.html %}

# Anatomy of an eval-driven loop

Part of [Loop engineering and eval-driven loops]({{ '/sections/20-loop-engineering/' | relative_url }}).

An eval-driven loop has seven parts: a generator, a case set, graders, a ratchet, a budget, a stop rule and human checkpoints. The generator proposes a candidate, and the graders score it on a fixed case set. The ratchet keeps the candidate only if it beats the best version so far. Each part guards against its own failure, named in the last column of the table below.

![A flow diagram. A generator proposes a candidate. The candidate runs on a frozen case set several times. Graders score each run, deterministic checks first and a model judge second. A ratchet compares the scores with the best version so far, case by case. If no reliable case got worse and the score rose, the candidate becomes the new best; otherwise it is reverted. Every round is written to an append-only record. A budget check and a stop rule sit before the next round. A person reviews the kept versions at set points.]({{ '/assets/images/20-loop-engineering/eval-loop-anatomy.svg' | relative_url }}){: style="width:100%"}

*The seven parts of one round. Diagram drawn for this page.*

To watch these parts work over several rounds, open the [loop visualization]({{ '/loop-visualization/app/' | relative_url }}). It steps through a baseline, a kept round, a reverted round and the stop rule. The [visualization page]({{ '/loop-visualization/' | relative_url }}) lists its controls.

## Contents
{: .no_toc .text-delta }

1. TOC
{:toc}

## The parts

| Part | What it is | Example for a prompt that writes test names | Without it |
|---|---|---|---|
| Generator | whatever proposes the next candidate: an agent editing a prompt, a script trying settings, a person | an agent rewrites one sentence of the prompt each round | nothing new is proposed |
| Case set | fixed inputs with a known way to judge each output, frozen for the whole climb | 40 functions, each with the behavior its test must name | scores from different rounds measure different things |
| Graders | the checks that turn an output into pass or fail | a regex that the name follows `test_<given>_<when>_<then>`, then a model judge asked whether the name states the behavior | there is no way to tell a pass from a fail |
| Ratchet | the keep-or-revert rule, applied per case against the best version so far | keep only if the pass count rises and no case that passed reliably now fails | a worse candidate can replace a better one |
| Budget | a limit on money, time or rounds, checked before each round | at most 10 rounds and a set dollar amount of model calls | cost has no ceiling |
| Stop rule | when the loop ends, decided before it starts | stop at 38 of 40, at the budget, or after 3 rounds with no gain | the loop runs until something looks like a gain |
| Human checkpoints | where a person reads results and decides | before a kept prompt is used by the team; when the loop stops | output a grader wrongly passes reaches users unseen |

## The generator

The generator is the only part that is creative. Everything else in the loop exists to check it.

A generator can be a person, a script or an agent. An agent is the usual choice once the case set and graders exist, because it can read the failures and propose a targeted change. Give it the failures, not the case set's answers. An agent that can read the expected outputs will write a candidate that matches them, which is a form of the overfitting described in [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }}).

## The case set

A case is one input plus a way to judge its output. A case set is frozen: nobody edits it during a climb, because a change to the cases changes the score for reasons unrelated to the candidate.

Split it in two:

| Split | Used for | Who may see it |
|---|---|---|
| Development | scoring each round | the loop and the generator's failure reports |
| Held out | confirming a kept candidate, each round or at the end | only the ratchet's check; the generator sees at most a generic revert notice |

A candidate that climbs on the development cases and stays flat on the held-out cases has learned the development cases, not the task.

Tell the generator nothing about the held-out results beyond keep or revert. If it learns which held-out cases failed, it can tune to them, and they stop being held out. A held-out set checked every round still leaks a little through which candidates survive. Refresh it between climbs.

### Run each case more than once

Agents give different results on the same input. One run per case measures luck. Run each case several times, and read the results with [pass@k and pass^k]({{ '/sections/16-logging-and-evaluation/pass-at-k.html' | relative_url }}). Three runs per case is enough to flag an unstable case during a climb. It is weak evidence that a case is reliable, as the table below shows.

This page uses two views of a case, and keeps them apart:

| View | A case counts when | Used for |
|---|---|---|
| Capability | at least 2 of its 3 runs pass | the development score, which the climb tries to raise |
| Reliable | all k of its k runs passed at baseline, the pass^k view | the regression guard: the ratchet reverts a candidate that breaks one |

A pass count also bounds how reliable a case is. Assume the runs are independent trials with a fixed failure probability. If a case passed all k runs, the one-sided 95 percent upper confidence limit on its failure rate is 1 - 0.05^(1/k). Agent runs that share a cache, a seed or a flaky service are correlated, and then the true limit is higher.

| Passed in a row | One-sided 95 percent upper confidence limit on the failure rate |
|---|---|
| 3 of 3 | 63 percent |
| 10 of 10 | 26 percent |
| 29 of 29 | 10 percent |
| 59 of 59 | 5 percent |

Three clean runs is a weak claim. State the bound with the result.

## The ratchet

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

## The budget

Every round costs model calls, compute and time. Set the budget before the first round and check it before each one:

1. Estimate the round's cost from a measured sample: cases times runs times the cost per run.
2. Compare it with what is left.
3. Refuse the round if it would exceed the budget.

[Spend tracking and budget checks]({{ '/sections/16-logging-and-evaluation/spend-and-budgets.html' | relative_url }}) works through the arithmetic.

## The stop rule

A stop rule names when the loop ends. Write it before the first round, so the loop does not keep going because it has not yet found a gain.

| Stop when | Example |
|---|---|
| a target is reached | 38 of 40 cases pass |
| the budget is spent | 10 rounds, or the dollar cap |
| progress stalls | 3 rounds in a row with no kept candidate |

When it stops, the loop reports the best version, its scores on both splits, and the cases that still fail, so a person can see what is left.

## Human checkpoints

A person checks the loop at the points where a wrong result is expensive. Typical points:

- approving the case set and graders before the first round, because every later number depends on them
- reading the failures when the loop stops
- promoting a kept candidate into use
- reviewing a sample of passing outputs, since a grader can pass work a person would reject.

The last point catches problems no grader was written for. LangChain's article puts it in terms of links: a script can check that links resolve, and it takes a person to see that the framing is wrong for the audience.

## The record

Write every round to an append-only record: the candidate's identity, the comparability fields, the per-case results and the verdict. An append-only file means a line is never edited or deleted after it is written. The record lets you reproduce a decision, and it is the evidence a person reads at a checkpoint. An agent's summary of what it improved is not evidence until the record confirms it.

## Worked example: five rounds

The prompt that writes test names, 40 development cases and 10 held-out cases, 3 runs per case. For the development score, a case passes if at least 2 of its 3 runs pass. A reliable case is one that passed 3 of 3 in the best kept version. Each round is compared with the best kept version, not with the round before it.

| Round | Change | Development | Best kept before the round | Reliable cases broken | Verdict |
|---|---|---|---|---|---|
| 0 | baseline | 27 of 40 | | | baseline |
| 1 | add two example names | 31 | 27 | 0 | keep |
| 2 | ask for the behavior before the name | 34 | 31 | 1 | hold; a 10-run confirmation fails the case 6 times, so revert |
| 3 | forbid the word "works" in names | 33 | 31 | 0 | keep |
| 4 | name the three parts of the pattern | 35 | 33 | 0 | keep |
| 5 | shorten the instructions | 35 | 35 | 0 | no gain, revert |

Round 2 scored highest so far and was still reverted, because it broke a case that had always passed. Round 3 scored lower than round 2 and was kept, because the bar was round 1's 31.

After round 5 the loop runs the round-4 prompt on the held-out cases: 8 of 10, against 6 of 10 for the baseline. Two cases out of ten is consistent with a gain, but it does not establish one. A paired comparison over repeated trials, or a larger held-out set, would be needed before the team relies on it. A person also reads the five development cases that still fail, finds two whose expected behavior is ambiguous, and fixes those cases before the next climb.

## Pitfalls

| Pitfall | What happens | Instead |
|---|---|---|
| Starting each round from the last attempt | a reverted change's damage carries forward | start from the best kept version |
| Gating on the average | a broken reliable case hides under gains elsewhere | compare per case |
| Editing cases mid-climb | the score moves for reasons unrelated to the candidate | freeze the set; fix cases between climbs |
| No held-out split | you cannot tell learning the task from learning the cases | keep a split the generator never sees |
| A stop rule written after the climb starts | the loop runs until something looks like a gain | write it first |

## Sources

- The human checkpoint that a script cannot replace, and the absence of a measured gate in loop 4: Sydney Runkle, [The Art of Loop Engineering](https://www.langchain.com/blog/the-art-of-loop-engineering), LangChain blog, 2026-06-16. Verified 2026-12-09.
- Capability and regression suites, repeated trials, held-out sets: Anthropic, [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents), 2026-01-09. Verified 2026-12-09.
- Averages hiding per-example regressions, and overfitting to the development cases: Dhruv Santhanam, LangChain, [What Is Eval-Driven Development? How to Improve AI Agents](https://www.langchain.com/blog/what-is-eval-driven-development), 2026. Verified 2026-12-09.
- Per-case comparison as the place the climb happens: Google Developers Blog, [Hill-Climbing Agent Quality with Agents CLI Evaluation](https://developers.googleblog.com/hill-climbing-agent-quality-with-agents-cli-evaluation/), 2026. Verified 2026-12-09.
- Paired comparisons and the statistics of eval results: Anthropic, [A statistical approach to model evaluations](https://www.anthropic.com/research/statistical-approach-to-model-evals), 2024. Verified 2026-12-09.
- The one-sided 95 percent upper confidence limit with zero failures is the exact binomial bound under independent trials with a fixed failure probability, computed for this page. The worked example is illustrative.

{% include page_nav.html %}
