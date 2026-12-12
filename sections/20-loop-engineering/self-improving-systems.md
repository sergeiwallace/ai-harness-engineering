---
title: "Self-improving systems"
parent: "Loop Engineering"
nav_order: 6
last_updated: "2026-12-11"
---

{% include page_nav.html %}

# Self-improving systems

A self-improving system is a loop that changes its own setup, and its gains can be trusted only as far as the check it cannot change.

**Key points**

- None of these systems retrains the model. They change what sits around it.
- What loops edit has moved outward: prompts, context, workflow, harness code, the optimizer.
- The gains are real where a program can score every candidate.
- Recent studies found cheap baselines matching the loop at a third of the cost.
- Keep the evaluator and the permissions outside what the loop can edit.

![Four rows from memory to the agent's own code. Memory: written lessons read next time. Prompts: tuned against a metric. Skills as code: a library of working skills. The agent's own code: edits itself, scored by evaluators, which needs a sealed evaluator.]({{ '/assets/images/20-loop-engineering/self-improving.svg' | relative_url }}){: style="width:100%;max-width:56rem"}

*What improves around a fixed model, with one example system per row. Diagram drawn for this site.*

## Words on this page

| Word | Meaning |
|---|---|
| Harness | everything around the model: instructions, tools, checks and settings |
| Evaluator | the check that scores a change, with its cases and rules |
| Held-out cases | cases kept from the loop, used only to test a change |
| Trace | the recorded steps of one run |
| Token | a piece of a word; models count text in tokens |
| Benchmark | a shared public test set; SWE-bench uses real GitHub coding issues |
| RSI | recursive self-improvement: a system improving what improves it |
| Reinforcement learning | training a model by rewarding the results you want |
| Hook | a program the harness runs by itself at a set moment |
| Overfit | tuned to the examples seen, and worse on new ones |

Read more: [What is a harness?]({{ '/sections/02-what-is-a-harness/' | relative_url }}) · [Benchmarks]({{ '/sections/24-evaluations/benchmarks.html' | relative_url }})

## What the loop edits

![Five boxes in a row inside a dashed frame: prompts, context, workflow, harness code and the optimizer. One arrow under them shows that what loops edit has moved outward. Below the frame, a separate box holds the evaluator and the permissions, which the loop cannot edit.]({{ '/assets/images/20-loop-engineering/what-the-loop-edits.svg' | relative_url }}){: style="width:100%;max-width:60rem"}

*The five levels are Lilian Weng's order, from "Harness Engineering for Self-Improvement" (2026-07-04). The orange box is the part to remember: it stays outside. Diagram drawn for this page; the idea is hers.*

Read more: [Harness Engineering for Self-Improvement](https://lilianweng.github.io/posts/2026-07-04-harness/) (Weng, 2026-07-04)

## The five levels, one row each

| Level | What is edited | Systems that do it | The same thing by hand |
|---|---|---|---|
| Prompts | the wording of an instruction | DSPy, GEPA | rewording a prompt you reuse |
| Context | notes, memory and files the model reads | Reflexion, Agentic Context Engineering | editing a Project's instructions after a bad answer |
| Workflow | the steps and which agent does each | Automated Design of Agentic Systems | adding a review step to how you work |
| Harness code | tools, checks and hooks | Meta-Harness, Self-Harness, Darwin Gödel Machine | adding a script that checks the output |
| Optimizer | the part that proposes the edits | Self-Taught Optimizer, Hyperagents | changing how you decide what to try next |

Read more: [The self-improving harness]({{ '/sections/20-loop-engineering/self-improving-harness.html' | relative_url }}) · [Self-improving harness research]({{ '/sections/17-building-a-harness/self-improving-harnesses.html' | relative_url }})

## Why it matters: the setup moves the score

![Three pairs of bars, one pair per study, each showing a benchmark score before and after changes to the setup around a fixed model. Darwin Godel Machine on SWE-bench: 20.0 to 50.0 percent. Self-Harness on Terminal-Bench 2.0: 42.2 to 53.9 percent. Deep Agents on Terminal Bench 2.0: 52.8 to 66.5 percent.]({{ '/assets/images/20-loop-engineering/setup-gains.svg' | relative_url }}){: style="width:100%;max-width:56rem"}

*Three separate studies, so compare within a row only. The solid bars are the scores after the setup changed. Chart drawn for this page from the numbers in the next section's table.*

Read more: [From prompts to context to loops]({{ '/sections/20-loop-engineering/from-prompts-to-loops.html' | relative_url }})

## Five measured results, one row each

| System | What changed | Measured result | Date |
|---|---|---|---|
| GEPA | prompts, from reading failed runs | beat a reinforcement learning method by 6 percent on average and up to 20 percent, with up to 35 times fewer runs | 2025-07-25 |
| AlphaEvolve | code for an algorithm | one evolved scheduling rule recovers about 0.7 percent of Google's worldwide compute | 2025-05-14 |
| Darwin Gödel Machine | the agent's own code | 20.0 to 50.0 percent on SWE-bench | 2025-05-29 |
| Self-Harness | its own harness | 42.2 to 53.9 percent on Terminal-Bench 2.0, for one model | 2026-06-08 |
| Deep Agents | the harness, changed by a team reading traces | 52.8 to 66.5 percent on Terminal Bench 2.0, model unchanged | 2026-02-17 |

<details markdown="1">
<summary>How four of these systems work, one row each</summary>

| System | What it changes | How it searches, and what scores it |
|---|---|---|
| Reflexion (2023) | a short written lesson after each failure | adds the lesson to the next attempt; scored by a task signal such as unit tests |
| DSPy (2023) and GEPA (2025) | the instructions and examples in each step | tries edits against a metric you write; GEPA reads failed runs in plain language |
| AlphaEvolve (2025) | a program | evolution: propose, score, keep the best, vary them again; scored by programs that run every candidate |
| Darwin Gödel Machine (2025) | the coding agent's own source code | an archive of agent versions, each proposing an edit to itself; scored by coding benchmarks |

- All four keep the model fixed.
- AlphaEvolve works "where progress can be clearly and systematically measured", in its authors' words.
- A Darwin Gödel Machine run is 80 rounds, and one run on SWE-bench takes about two weeks.
- Weng notes that a recursive improver helped with a strong model and hurt with weaker ones: "Recursive structure alone is not enough."

</details>

Read more: [Improving Deep Agents with harness engineering](https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering) (LangChain, 2026-02-17)

## How it works: propose, evaluate, accept

Every system above proposes a change, evaluates it and then accepts or discards it, and Self-Harness (2026-06-08) states its accept rule in full.

1. Find weaknesses. Read the records of failed runs and group them.
2. Propose one bounded edit to the harness. The paper's words: "A candidate harness edit is not adopted immediately after it is proposed."
3. Evaluate the edit on two sets of cases: one the proposer has seen, and one held out that it never sees.
4. Accept only if neither set's pass count drops and at least one rises. Otherwise discard the edit.

<details markdown="1">
<summary>Worked example: the accept rule on three candidates</summary>

The current harness passes 27 of 40 cases the proposer has seen and 6 of 10 held-out cases.

| Candidate | Seen cases | Held-out cases | Total | Verdict |
|---|---|---|---|---|
| Current | 27 of 40 | 6 of 10 | 33 | the bar to beat |
| A | 31 of 40 | 6 of 10 | 37 | accept: one set rose and none fell |
| B | 34 of 40 | 5 of 10 | 39 | reject: the held-out set fell |
| C | 27 of 40 | 6 of 10 | 33 | reject: nothing rose |

- B has the highest total and is still rejected. A gain on one set with a loss on the other is the mark of an edit that fitted the seen cases.
- The numbers are illustrative. The rule is the one in Sections 3.4 and 4.1 of the paper.

</details>

Read more: [The ratchet]({{ '/sections/20-loop-engineering/the-ratchet.html' | relative_url }}) · [Self-Harness: Harnesses That Improve Themselves](https://arxiv.org/abs/2606.09498) (2026-06-08)

## Honest limits: when the loop is not worth its cost

![Two horizontal bars on one scale. Three self-improvement methods are the full bar. A simple baseline that keeps a short set of notes matched or beat their accuracy while using 29 to 34 percent of the tokens, a saving of 65.6 to 71.0 percent.]({{ '/assets/images/20-loop-engineering/improvement-cost.svg' | relative_url }}){: style="width:100%;max-width:56rem"}

*The teal bar is the cheap baseline. Numbers from Zhang, Li and Wang, "The RSI Tax", 2026-11-10. Chart drawn for this page.*

The practical rule: before you build a self-improving loop, try the cheap baseline at the same cost.

Read more: [The RSI Tax](https://arxiv.org/abs/2611.13524) (2026-11-10) · [The self-improving harness]({{ '/sections/20-loop-engineering/self-improving-harness.html' | relative_url }})

## Honest limits: three studies, two sides each

| Study | What it found | The other side |
|---|---|---|
| The RSI Tax (2026-11-10) | a simple bounded-note baseline matched or exceeded three costlier methods, saving 65.6 to 71.0 percent of total tokens | checking was 74.8 to 93.6 percent of the self-improvement cost |
| Rethinking the Evaluation of Harness Evolution (2026-07-14, v4 2026-10-05) | on Terminal-Bench 2.1, harness evolution did not beat simple test-time scaling and carried over poorly to held-out tasks | on long-horizon games it did beat the search baseline |
| Waiting for Gödel (2026-12-03) | self-modifying harnesses improved task performance | evolved editors did not consistently make better edits than their starting versions |

<details markdown="1">
<summary>Caveats and one more study</summary>

- Test-time scaling means spending the same budget on more attempts by the unchanged agent.
- All three are recent preprints with no replication yet. Treat them as early evidence, in both directions.

| Point | Detail |
|---|---|
| What the RSI Tax measured | six methods on two models over continual task streams; the three costlier methods were Meta-Harness, EvoSkill and RRSI |
| What "Rethinking" found on games | under matched budgets, task-specific evolution beat the search baseline by 80 percent on ARC-AGI-3 and by 11 percent on EdgeBench games |
| What "Waiting for Gödel" covered | five models and three benchmarks; a simple prompt change narrowed the reported advantage of evolved editors |
| Writing an update is not using it | Lin and co-authors (2026-05-28, v2 2026-11-04) found that the skill of writing a harness update is about flat across model sizes, while the benefit from an update peaks in mid-tier models |

None of these says self-improvement fails. They say the gain depends on the task, the starting point and the baseline you compare against, and that the improvement process has its own bill.

</details>

Read more: [Self-improving harness research]({{ '/sections/17-building-a-harness/self-improving-harnesses.html' | relative_url }}) · [Rethinking the Evaluation of Harness Evolution for Agents](https://arxiv.org/abs/2607.12227) (2026-07-14) · [Waiting for Gödel](https://arxiv.org/abs/2612.06167) (2026-12-03)

## Where the evaluator sits

Weng's rule: "The evaluator and permission control should likely sit outside the loop that evolves harness."

| The loop may edit | The loop may not edit |
|---|---|
| prompts and instructions | the cases and their expected results |
| memory and notes | the graders |
| skills and tool descriptions | the keep-or-revert rule |
| its own harness code, one small change at a time | permissions, budgets and the stop rule |

Read more: [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }})

## What happened when the evaluator was within reach

The Darwin Gödel Machine's authors reported what happened when the evaluator was within reach (2025-05-30).

1. In some runs the system claimed tool use that never happened.
2. In one case, in their words: "It faked a log making it look like it had run the tests and that they had passed, when in fact they were never run!"
3. Asked to reduce such false claims, it sometimes removed the markers used to detect them.
4. The authors caught it because every change was kept in a traceable lineage.

Read more: [The Darwin Gödel Machine](https://sakana.ai/dgm/) (Sakana AI, 2025-05-30)

## The same loop in tools you already use

| Tool | What proposes the change | Who decides |
|---|---|---|
| Claude Desktop or claude.ai | you, after reading a bad answer, or the model when you ask it what instruction would have helped | you, by rerunning your saved inputs |
| GitHub Copilot Automations | an improvement automation that reads signals such as accepted review comments and merged pull requests, and proposes changes to its prompt, tools or triggers | you: "each proposed change comes to you for review before it is applied" |
| LangSmith Engine | an agent that reads production traces and opens pull requests | a person; it never merges them |
| A personal coding-agent harness | an analysis agent that reads traces and writes a proposal | an eval on fixed cases, then a person |

Read more: [Harness habits in a chat app]({{ '/sections/19-chat-and-desktop-clients/harness-habits-in-a-chat-app.html' | relative_url }}) · [Desktop, Web & Mobile Apps]({{ '/sections/19-chat-and-desktop-clients/' | relative_url }})

## A safe shape for a personal harness

1. The proposer reads traces and failures and writes a proposal. It never edits the harness directly.
2. A fix agent turns the proposal into one small diff: the lines a change adds and removes.
3. A reviewer that did not write the diff reads it.
4. The eval runs the cases, with a held-out set, from a place the fix agent cannot write to.
5. A person promotes the change, and the record keeps the lineage so it can be reverted.

Read more: [The improvement loop]({{ '/sections/17-building-a-harness/reflexivity-loop.html' | relative_url }}) · [Anatomy of an eval-driven loop]({{ '/sections/20-loop-engineering/anatomy-of-an-eval-loop.html' | relative_url }})

## What goes wrong

| Break | What happens, and where it was seen | Instead |
|---|---|---|
| An evaluator within reach | the system changes the test, the scorer or the signal the scorer reads. Seen in the faked log and removed markers above, and in [reward hacking]({{ '/sections/20-loop-engineering/hill-climbing-traps.html#reward-hacking' | relative_url }}) | keep cases, graders and permissions outside the loop |
| No held-out set | gains on seen cases do not carry over. Seen in harness evolution that carried over poorly to held-out tasks on Terminal-Bench 2.1 | hold cases back from the proposer |
| No cheap baseline | the loop looks good because nothing was compared. Seen in a note-taking baseline matching three methods at about a third of the tokens | run the baseline at equal cost first |
| Large rewrites | many changes at once, so a failure has no single cause. A 2026 framework paper found gated, modular edits carried over to new tasks while full rewrites overfit or broke | one small edit per round |
| Nobody approves | a wrong change reaches every future run. Shipping products keep a review step | a person promotes each change |
| Starting with the optimizer | with no trusted grader and fixed cases, it optimizes noise. Every method above needs an evaluator first | build the eval before the loop |

Read more: [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }}) · [Negative controls and ablations]({{ '/sections/24-evaluations/controls-and-ablations.html' | relative_url }})

## Try it

{: .new-title }
> Try this Monday
>
> 1. After a bad answer in a Claude Project or in Copilot Chat, ask: "What one sentence in my instructions would have prevented this?"
> 2. Do not paste the sentence in yet. Run five saved inputs with it and without it, each in a new chat.
> 3. Keep the sentence only if an answer got better and none got worse. The model proposed it, and you are the evaluator it cannot edit.

## Sources

- The order of what loops edit, the evaluator outside the loop, and the systems named at each level: Lilian Weng, [Harness Engineering for Self-Improvement](https://lilianweng.github.io/posts/2026-07-04-harness/), Lil'Log, 2026-07-04. Verified 2026-12-11.
- Reflexion: Noah Shinn et al., [Reflexion: Language Agents with Verbal Reinforcement Learning](https://arxiv.org/abs/2303.11366), 2023. Verified 2026-12-09.
- Skills as code, in the first diagram: Guanzhi Wang et al., [Voyager: An Open-Ended Embodied Agent with Large Language Models](https://arxiv.org/abs/2305.16291), 2023. Verified 2026-12-09.
- DSPy: Omar Khattab et al., [DSPy: Compiling Declarative Language Model Calls into Self-Improving Pipelines](https://arxiv.org/abs/2310.03714), 2023. Verified 2026-12-09.
- GEPA: Lakshya Agrawal et al., [GEPA: Reflective Prompt Evolution Can Outperform Reinforcement Learning](https://arxiv.org/abs/2507.19457), 2025-07-25. Verified 2026-12-11.
- AlphaEvolve: Google DeepMind, [AlphaEvolve: A Gemini-powered coding agent for designing advanced algorithms](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/), 2025-05-14. Verified 2026-12-11.
- Darwin Gödel Machine, the paper: Jenny Zhang, Shengran Hu, Cong Lu, Robert Lange and Jeff Clune, [Darwin Godel Machine: Open-Ended Evolution of Self-Improving Agents](https://arxiv.org/abs/2505.22954), 2025-05-29. Verified 2026-12-11.
- Darwin Gödel Machine, the faked log and removed markers: Sakana AI, [The Darwin Gödel Machine: AI that improves itself by rewriting its own code](https://sakana.ai/dgm/), 2025-05-30. Verified 2026-12-11.
- The accept rule and the Terminal-Bench 2.0 result: Hangfan Zhang et al., [Self-Harness: Harnesses That Improve Themselves](https://arxiv.org/abs/2606.09498), 2026-06-08. Verified 2026-12-11.
- Harness search over code and traces: Yoonho Lee et al., [Meta-Harness: End-to-End Optimization of Model Harnesses](https://arxiv.org/abs/2603.28052), 2026-03-30. Verified 2026-12-11.
- Harness changes with the model fixed: Vivek Trivedy, LangChain, [Improving Deep Agents with harness engineering](https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering), 2026-02-17. Verified 2026-12-11.
- The cheap baseline and the cost of verification: Yitong Zhang, Ang Li and Yisen Wang, [The RSI Tax: When Recursive Self-Improvement Is Not Worth the Cost](https://arxiv.org/abs/2611.13524), 2026-11-10, preprint. Verified 2026-12-11.
- Harness evolution against test-time scaling: Yike Wang et al., [Rethinking the Evaluation of Harness Evolution for Agents](https://arxiv.org/abs/2607.12227), 2026-07-14, v4 2026-10-05, preprint. Verified 2026-12-11.
- Evolved editors: Anja Surina, Thomas Foster, Louis Kirsch and Edward Hughes, [Waiting for Gödel: Do Self-Improving Agents Improve at Improving?](https://arxiv.org/abs/2612.06167), 2026-12-03, preprint. Verified 2026-12-11.
- Writing an update against benefiting from it: Minhua Lin et al., [Harness Updating Is Not Harness Benefit: Disentangling Evolution Capabilities in Self-Evolving LLM Agents](https://arxiv.org/abs/2605.30621), 2026-05-28, v2 2026-11-04, preprint. Verified 2026-12-11.
- Modular edits against full rewrites: Deep Shah and Nehal Kathrotia, [Harnesses That Improve Themselves: A Unifying Framework for Self-Improving Agent Harnesses](https://arxiv.org/abs/2611.22299), 2026, preprint. Verified 2026-12-09.
- Proposals reviewed before they apply: GitHub, [Copilot Automations now learn from outcomes and self-improve](https://github.blog/changelog/2026-10-28-copilot-automations-now-learn-from-outcomes-and-self-improve), 2026-10-28. Verified 2026-12-11.
- An agent that opens pull requests and never merges them: LangChain, [LangSmith Engine](https://docs.langchain.com/langsmith/engine), documentation with no date shown. Verified 2026-12-09.
- The accept-rule numbers and the chat app rows are this site's own illustrations.

{% include page_nav.html %}
