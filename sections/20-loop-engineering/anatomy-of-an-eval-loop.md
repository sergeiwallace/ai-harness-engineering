---
title: "Anatomy of an eval-driven loop"
parent: "Loop Engineering"
nav_order: 3
last_updated: "2026-12-11"
---

{% include page_nav.html %}

# Anatomy of an eval-driven loop

An eval-driven loop has seven parts, and each part guards against one way the loop can fool you.

**Key points**

- A case set is a fixed list of inputs, each with a known way to judge the output.
- Graders score every candidate, with code checks first.
- The ratchet keeps a candidate only if it beats the best version so far.
- A budget, a stop rule and a person at set checkpoints keep the loop honest.

![A flow diagram. A generator proposes a candidate. The candidate runs on a frozen case set several times. Graders score each run, deterministic checks first and a model judge second. A ratchet compares the scores with the best version so far, case by case. If no reliable case got worse and the score rose, the candidate becomes the new best; otherwise it is reverted. Every round is written to an append-only record. A budget check and a stop rule sit before the next round. A person reviews the kept versions at set points.]({{ '/assets/images/20-loop-engineering/eval-loop-anatomy.svg' | relative_url }}){: style="width:100%;max-width:71rem"}

*The seven parts of one round. Diagram drawn for this page.*

<details markdown="1">
<summary>On this page</summary>

1. TOC
{:toc}

</details>

## Words on this page

| Word | Meaning |
|---|---|
| Candidate | one proposed version: a changed prompt, setting or tool setup |
| Harness | everything around the model: instructions, tools, checks and settings |
| Model judge | a model asked one question about another model's output |
| Held-out cases | cases the loop never tunes on, kept to confirm a gain |
| Reliable case | a case that passed every run for the best version |
| Climb | one run of the loop, from the baseline to the stop |
| Hill-climbing | one small change at a time, keeping what scores better |
| Paired comparison | comparing two versions on the same cases, case by case |
| Append-only | lines can be added, never changed or removed |

Read more: [Evaluations]({{ '/sections/24-evaluations/' | relative_url }}), [Model judges and how to trust them]({{ '/sections/24-evaluations/model-judges.html' | relative_url }}).

## The seven parts

| Part | What it is | Without it |
|---|---|---|
| Generator | whatever proposes the next candidate: a person, a script or an agent | nothing new is proposed |
| Case set | fixed inputs, each with a known way to judge its output | scores from different rounds measure different things |
| Graders | the checks that turn an output into pass or fail | there is no way to tell a pass from a fail |
| Ratchet | the keep-or-revert rule, applied per case against the best version so far | a worse candidate can replace a better one |
| Budget | a limit on money, time or rounds, checked before each round | cost has no ceiling |
| Stop rule | when the loop ends, decided before it starts | the loop runs until something looks like a gain |
| Human checkpoints | where a person reads results and decides | output a grader wrongly passes reaches users unseen |

Read more: [Evaluations]({{ '/sections/24-evaluations/' | relative_url }}), [The ratchet]({{ '/sections/20-loop-engineering/the-ratchet.html' | relative_url }}).

## One round, step by step

1. The generator proposes one change.
2. The candidate runs on every case, several times each.
3. The graders score each run.
4. The ratchet compares the scores with the best version so far, case by case.
5. The candidate is kept or reverted, and the round is written to the record.
6. The budget and the stop rule are checked. The next round starts from the best version, not the last attempt.

Read more: [The ratchet]({{ '/sections/20-loop-engineering/the-ratchet.html' | relative_url }}), [Repeated runs: pass@k and pass^k]({{ '/sections/24-evaluations/repeated-runs.html' | relative_url }}).

## Worked example: five rounds on one prompt

The prompt writes test names, on 40 development cases run 3 times each, and a case passes when at least 2 of its 3 runs pass.

| Round | Change | Score | Best before | Reliable cases broken | Verdict |
|---|---|---|---|---|---|
| 0 | baseline | 27 of 40 | | | baseline |
| 1 | add two example names | 31 | 27 | 0 | keep |
| 2 | ask for the behavior before the name | 34 | 31 | 1 | hold, then revert |
| 3 | forbid the word "works" in names | 33 | 31 | 0 | keep |
| 4 | name the three parts of the pattern | 35 | 33 | 0 | keep |
| 5 | shorten the instructions | 35 | 35 | 0 | no gain, revert |

- Round 2 scored highest so far and was still reverted, because it broke a case that had always passed.
- Round 3 scored lower than round 2 and was kept, because the bar was round 1's 31.
- The stop rule ended the loop after round 5.

<details markdown="1">
<summary>The setup: the seven parts for this example</summary>

| Part | In this example |
|---|---|
| Generator | an agent rewrites one sentence of the prompt each round |
| Case set | 40 development functions and 10 held-out ones, each with the behavior its test must name |
| Graders | a pattern check that the name follows `test_<given>_<when>_<then>`, then a model judge asked whether the name states the behavior |
| Ratchet | keep only if the pass count rises and no case that passed reliably now fails |
| Budget | at most 10 rounds and a set dollar amount of model calls |
| Stop rule | stop at 38 of 40, at the budget, or after 3 rounds with no gain |
| Human checkpoints | before a kept prompt is used by the team, and when the loop stops |

A reliable case is one that passed 3 of 3 runs in the best kept version. In round 2 the loop held the candidate and ran the broken case 10 more times. It failed 6 of them, so the candidate was reverted.

</details>

<details markdown="1">
<summary>After the loop: the held-out check, and what a person found</summary>

| Check | Baseline prompt | Round-4 prompt |
|---|---|---|
| Development cases | 27 of 40 | 35 of 40 |
| Held-out cases, never seen by the generator | 6 of 10 | 8 of 10 |

- Two cases out of ten is consistent with a gain. It does not establish one.
- A paired comparison over repeated trials, or a larger held-out set, would be needed before the team relies on it.
- A person read the five development cases that still fail. Two had an ambiguous expected behavior, so the cases were fixed before the next climb.

The numbers in this example are illustrative.

</details>

Read more: [Negative controls and ablations]({{ '/sections/24-evaluations/controls-and-ablations.html' | relative_url }}), [A statistical approach to model evaluations](https://www.anthropic.com/research/statistical-approach-to-model-evals).

## A published example: four cases, one bad change

Google's post on hill-climbing agent quality scores an agent on four cases, then makes one bad prompt change and scores it again.

| Case | Before the change | After the change |
|---|---|---|
| greeting | 5.0 | 4.0 |
| sf_weather | 4.0 | 2.0 |
| rome_weather | 2.0 | 2.0 |
| off_topic | 5.0 | 3.0 |
| Mean | 4.0 | 2.75 |

- The mean says "worse". The rows say where: three cases fell and one held.
- The row that held, rome_weather, was already the weakest case.
- A ratchet reverts this change. A person reads the three falling rows to see why.

Read more: [Hill-Climbing Agent Quality with Agents CLI Evaluation](https://developers.googleblog.com/hill-climbing-agent-quality-with-agents-cli-evaluation/), [Case studies]({{ '/sections/20-loop-engineering/case-studies.html' | relative_url }}).

## The rule for each part

| Part | The rule | Why |
|---|---|---|
| Generator | give it the failures, not the expected answers | an agent that reads the answers writes a candidate that matches them |
| Case set | freeze it for the whole climb, and hold some cases out | a change to the cases moves the score for reasons unrelated to the candidate |
| Graders | code checks first, a model judge only where code cannot check | a wrong grader keeps wrong changes |
| Ratchet | compare per case against the best version so far | an average can rise while a reliable case breaks |
| Budget | set it before the first round and check it before each one | a round costs cases times runs times the cost of one run |
| Stop rule | write it before the first round | otherwise the loop runs until something looks like a gain |
| Human checkpoints | approve the cases and graders first, and read the failures at the stop | a grader can pass work a person would reject |
| Record | append one line per round and never edit it | the record, not the agent's summary, is the evidence |

<details markdown="1">
<summary>Worked example: what one round costs</summary>

Assume one run of one case costs 5 cents. The price is an assumption for the arithmetic, not a quoted rate.

| Quantity | Calculation | Result |
|---|---|---|
| Runs in one round | 40 cases times 3 runs | 120 runs |
| Cost of one round | 120 runs times 5 cents | 6 dollars |
| Cost of the 10-round budget | 10 rounds times 6 dollars | 60 dollars |
| A 10-run confirmation of one case | 10 runs times 5 cents | 50 cents |

Before each round the loop compares the round's cost with what is left of the budget, and refuses the round if it would go over.

</details>

<details markdown="1">
<summary>Where a person looks, and why a script cannot replace them</summary>

| Checkpoint | Why a person |
|---|---|
| Before the first round: approve the case set and the graders | every later number depends on them |
| When the loop stops: read the cases that still fail | failures show what the loop could not learn |
| Before use: promote a kept candidate | a wrong result is expensive here |
| Now and then: read a sample of passing output | a grader can pass work a person would reject |

LangChain's article puts the last row in terms of links. A script can check that links resolve. It takes a person to see that the framing is wrong for the audience.

</details>

Read more: [Graders: deterministic first]({{ '/sections/24-evaluations/graders.html' | relative_url }}), [Spend tracking and budget checks]({{ '/sections/16-logging-and-evaluation/spend-and-budgets.html' | relative_url }}), [Human gates, decisions and alignment]({{ '/sections/14-human-gates/' | relative_url }}).

## The same parts in the tools you use

| Part | By hand in Claude Desktop, claude.ai or Copilot Chat | With a coding agent or an eval tool |
|---|---|---|
| Generator | you edit the prompt | an agent proposes the change |
| Case set | one document of inputs and the facts each answer must contain | a folder with one file per case |
| Graders | you mark pass or fail | scripts first, then a model judge checked against your marks |
| Ratchet | one spreadsheet column per version, compared row by row | a compare step that returns keep, hold or revert |
| Budget and stop rule | "5 rounds, or 2 with no gain", written at the top of the sheet | a round cap and a spend cap, checked before each round |
| Record | dated rows in the spreadsheet | an append-only log |
| Human checkpoints | you are at every step | you approve the cases first and review at the stop |

Tools that do the bookkeeping in the right column include Inspect AI, LangSmith and [eval-ratchet](https://github.com/sergeiwallace/eval-ratchet).

Read more: [Case studies]({{ '/sections/20-loop-engineering/case-studies.html' | relative_url }}), [Start here: loops without a custom harness]({{ '/sections/20-loop-engineering/beginner-on-ramp.html' | relative_url }}).

## What goes wrong

| Pitfall | What happens | Instead |
|---|---|---|
| Starting each round from the last attempt | a reverted change's damage carries forward | start from the best kept version |
| Gating on the average | a broken reliable case hides under gains elsewhere | compare per case |
| Editing cases mid-climb | the score moves for reasons unrelated to the candidate | freeze the set and fix cases between climbs |
| No held-out split | you cannot tell learning the task from learning the cases | keep a split the generator never sees |
| A stop rule written after the climb starts | the loop runs until something looks like a gain | write it first |
| Scores that nobody acts on | more evals run and nothing changes | end every round in keep or revert |

Read more: [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }}), [Negative controls and ablations]({{ '/sections/24-evaluations/controls-and-ablations.html' | relative_url }}).

## Try it

{: .new-title }
> Try this Monday
>
> 1. Before you change a prompt in Claude Desktop, claude.ai or Copilot Chat, write your stop rule at the top of a spreadsheet: a target score, a round limit and "stop after 2 rounds with no gain".
> 2. Split ten real inputs: eight to tune on, and two held back that you do not look at while you change the prompt.
> 3. When the stop rule fires, run the kept prompt on the two held-back inputs. If it fails them, the prompt learned the eight and not the task.

Read more: [How to start on Monday]({{ '/sections/20-loop-engineering/start-monday.html' | relative_url }}).

## Sources

- The human checkpoint that a script cannot replace, and the absence of a measured gate in loop 4: Sydney Runkle, [The Art of Loop Engineering](https://www.langchain.com/blog/the-art-of-loop-engineering), LangChain blog, 2026-06-16. Verified 2026-12-09.
- Capability and regression suites, repeated trials, held-out sets: Anthropic, [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents), 2026-01-09. Verified 2026-12-09.
- Averages hiding per-example regressions, and overfitting to the development cases: Divya Santhanam, LangChain, [What Is Eval-Driven Development? How to Improve AI Agents](https://www.langchain.com/blog/what-is-eval-driven-development), 2026-11-09. Verified 2026-12-11.
- The four-case example with its scores before and after one bad change, and acting on evals as the point of running them: Pier Paolo Ippolito and Elia Secchi, Google Developers Blog, [Hill-Climbing Agent Quality with Agents CLI Evaluation](https://developers.googleblog.com/hill-climbing-agent-quality-with-agents-cli-evaluation/), 2026-10-28. Verified 2026-12-11.
- Paired comparisons and the statistics of eval results: Anthropic, [A statistical approach to model evaluations](https://www.anthropic.com/research/statistical-approach-to-model-evals), 2024. Verified 2026-12-09.
- Inspect AI: UK AI Security Institute and Meridian Labs, [Inspect](https://inspect.aisi.org.uk/). Verified 2026-12-09.
- The engine that returns keep, hold or revert: Sergei Wallace and contributors, [eval-ratchet: eval-driven hill climbing for coding-agent harnesses](https://github.com/sergeiwallace/eval-ratchet). Verified 2026-12-09.
- The five-round example and the cost arithmetic are illustrative.

{% include page_nav.html %}
