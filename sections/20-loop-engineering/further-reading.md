---
title: "Further reading: loops, evals and self-improving harnesses"
parent: "Loop Engineering"
nav_order: 10
last_updated: "2026-12-11"
---

{% include page_nav.html %}

# Further reading: loops, evals and self-improving harnesses

A reading list for the ideas in this section, sorted into six themes with one line per source.

**Key points**

- Six themes, one table each, and every row is one line.
- "Start here" picks one source per theme. Read those six first.
- Most rows are 2026 preprints. Read the abstract first, and treat each number as one study's result.
- Each theme ends with a link to the page on this site that explains it.

![Six labelled boxes joined by arrows. Evals and benchmarks score every result and steer loop engineering, which runs, checks, changes and repeats. The loop edits the harness and context. Hill-climbing is the rule for what is kept, and it tells the loop to keep or revert. Kept changes make a self-improving harness, which runs the next round. A wide box at the bottom, software factories and coding agents, is many of these loops at once.]({{ '/assets/images/20-loop-engineering/reading-map.svg' | relative_url }}){: style="width:100%;max-width:71rem"}

*The six themes of this page and how they connect. The numbers match the sections below. Diagram drawn for this page.*

## Words on this page

| Word | Meaning |
|---|---|
| Harness | everything around the model: instructions, tools, checks and settings |
| Eval | a repeatable test that scores an output |
| Benchmark | a public set of tasks with fixed graders |
| Preprint | a paper posted online, often before peer review |
| Held out | set aside and never used for tuning |
| Verifier | the program that checks whether a task was done |

Read more: [Loop Engineering]({{ '/sections/20-loop-engineering/' | relative_url }}), [Evaluations]({{ '/sections/24-evaluations/' | relative_url }}).

## Start here

One source per theme, in the order of the diagram.

| Source | Kind | What it is | Read it for |
|---|---|---|---|
| [LoopArena: Benchmarking Models as Runtime Controllers for Loop Engineering](https://arxiv.org/abs/2608.28281), Yi Wang et al. | paper | a benchmark where a model steers a fixed coding agent, round by round | how hard steering is: the best controller fully succeeded on 36.25 percent of full tasks |
| [Trial by Trace: Benchmarking AI Agent Harnesses for Reliability and Failure Attribution](https://arxiv.org/abs/2610.32285), Zhiyong Cao et al. | paper | a benchmark that scores the harness apart from the agent, on 95 tasks | 31.1 percent of runs passed the task and still failed a harness check |
| [Harness Engineering for Self-Improvement](https://lilianweng.github.io/posts/2026-07-04-harness/), Lilian Weng | post | a 31-minute survey of harness patterns and of loops that improve a harness | the map of the field, and why the evaluator stays outside the loop |
| [Measure Then Revise: Budgeted Compute Routers From a Harness Self-Improvement Loop](https://arxiv.org/abs/2611.39968), Tanmay Sah et al. | paper | 75 full improvement runs, scored on unseen tasks under a token budget | which kinds of edit still help on tasks the loop never saw |
| [Inside OpenAI’s agentic software factory](https://newsletter.pragmaticengineer.com/p/openai-software-factory), Gergely Orosz | article | reporting on agents that take a change from a stated outcome to deployment | many loops at once: specialist review agents and risk classes. Partly paywalled |
| [HarnessTax: How Much Does the Harness Matter for Coding Agents?](https://arxiv.org/abs/2612.05657), Melissa Z. Pan et al. | paper | eight models run in three harnesses on four benchmarks | for a fixed model the harness moved success little and cost a lot |

<details markdown="1">
<summary>Five more to read next</summary>

| Source | Kind | What it is | Read it for |
|---|---|---|---|
| [VerifierBench: Benchmarking the Generation of Executable Verifiers for LLM Agents](https://arxiv.org/abs/2610.28679), Jianing Yin et al. | paper | 222 tasks that ask a model to write the checker | model-written checkers reject bad work more reliably than they accept good work |
| [Harness^2: Recursive Agent Harnessing for an Open World](https://arxiv.org/abs/2610.14224), Ruiyao Xu et al. | paper | a method that edits a harness for a new task that has no trusted checker | reported gains of up to 11.5, 4.5 and 11.8 points on three benchmarks from a single step |
| [TransHarness: From Benchmark Overfitting to Transferable Harness Evolution](https://arxiv.org/abs/2611.33757), Tianze Xia et al. | paper | harness changes learned on one set of tasks and tested on others | one answer to overfitting: keep only changes that carry over |
| [Harness Engineering for Software Engineering via Modular Executable Dev-Primitives](https://arxiv.org/abs/2610.07832), Haibo Jin et al. | paper | a harness built from small executable parts of a repository | a reported 12.4 percent average gain over matched harnesses on four benchmarks |
| [Rethinking skills and prompts for GPT-6 Astra](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra), OpenAI Developers | post | advice on rewriting instructions after a model upgrade | shorter instructions, fewer step-by-step recipes, and "done" defined up front |

</details>

Read more: [Loop Engineering]({{ '/sections/20-loop-engineering/' | relative_url }}), [Evaluations]({{ '/sections/24-evaluations/' | relative_url }}).

## 1. Loop engineering

A loop runs the agent, checks the result and decides the next round.

| Source | Kind | In one line |
|---|---|---|
| [LoopArena: Benchmarking Models as Runtime Controllers for Loop Engineering](https://arxiv.org/abs/2608.28281), Yi Wang et al., 2026-08-28 | paper | after each round the model reads a run summary and decides what to do, what to check, or to stop |
| [Harness-of-Harness: Multi-Day Autonomous Software Development with Continual Improvement](https://arxiv.org/abs/2609.01481), Haoyang Yan et al., 2026-09-01 | paper | an outer loop of planning, coding and testing over existing coding agents; one run lasted more than 70 rounds |
| [Rethinking Verification in Agent Harnesses](https://arxiv.org/abs/2610.34577), Zhengxin Zhang et al., 2026-10-25 | paper | compares 17 ways to place a check; an independent reviewer gave a better trade of accuracy against cost |
| [VeriHarness: Scaling Agentic Verification for Long-Horizon Tasks](https://arxiv.org/abs/2610.00972), Caiqi Zhang et al., 2026-10-01 | paper | when repeated attempts disagree, a checker tests the competing claims against evidence |
| [Agentic Transaction: Towards ACID-Compliant Agent Systems](https://arxiv.org/abs/2608.13900), Zhaoyan Sun, Xiaoxiao Wang and Guoliang Li, 2026-08-14 | paper | borrows the guarantees of database transactions for long agent runs with tools and saved state |
| [create-verification-skill](https://github.com/cursor/plugins/blob/main/pstack/skills/create-verification-skill/SKILL.md), Cursor | skill | instructions that make an agent write a check that drives your app the way a user does |

Read more: [Anatomy of an eval-driven loop]({{ '/sections/20-loop-engineering/anatomy-of-an-eval-loop.html' | relative_url }}), [Long-running autonomy with a person in the loop]({{ '/sections/20-loop-engineering/long-running-autonomy.html' | relative_url }}).

## 2. Evaluation and benchmarks

An eval scores the result, and these sources test the evals themselves.

| Source | Kind | In one line |
|---|---|---|
| [Trial by Trace: Benchmarking AI Agent Harnesses for Reliability and Failure Attribution](https://arxiv.org/abs/2610.32285), Zhiyong Cao et al., 2026-10-23 | paper | four harnesses scored on seven parts of reliability: 59.8 to 72.0 percent |
| [Model or Harness? An Interaction-Centric Taxonomy for Localizing Agent Failures](https://arxiv.org/abs/2607.28802), Harsh Raj et al., 2026-07-30 | paper | 41 failure modes, each placed where the repair belongs |
| [Doc2Harness: Benchmarking LLMs on Long-Horizon Harness Engineering of Coding Agents](https://arxiv.org/abs/2610.20344), Yuyao Ge et al., 2026-10-14 | paper | models build a whole harness from a document; the best passed 53.05 percent of 328 test cases |
| [VerifierBench: Benchmarking the Generation of Executable Verifiers for LLM Agents](https://arxiv.org/abs/2610.28679), Jianing Yin et al., 2026-10-19 | paper | model-written checkers tested on 4,993 hidden cases, with valid alternatives and attacks |
| [TestPrism: Rethinking Test Evaluation Beyond a Single Reference](https://arxiv.org/abs/2610.12289), Han Li et al., 2026-10-08 | paper | generated tests reached 59.67 percent against one reference, and 28.00 percent against many valid and invalid solutions |
| [Gaming Without an Attacker: Benchmark Fingerprinting in LLM-Driven Search Under Selection Pressure](https://arxiv.org/abs/2608.08722), Víctor Gallego, 2026-08-09 | paper | with no prompt to cheat, 16 of 53 search wins did not carry over to held-out settings |
| [Introducing FrontierHarness Eval](https://runta.com/blog/introducing-frontierharness-eval/), Shilin Zhu and Shiqi Mei, Runta, 2026-09-01 | post | one model, twelve harness setups, 30 tasks: pass rates from 50.0 to 66.7 percent |
| [Tencent WorkBuddy Bench: A Multi-Domain Coding-Agent Benchmark with Contamination-Resistant Task Construction](https://arxiv.org/abs/2607.20911), Tencent WorkBuddy Bench Team et al., 2026-07-23 | paper | tasks built from real commits and rewritten as casual requests, so a search cannot find the original |

Read more: [Evaluations]({{ '/sections/24-evaluations/' | relative_url }}), [Benchmarks and saturation]({{ '/sections/24-evaluations/benchmarks.html' | relative_url }}), [Graders: deterministic first]({{ '/sections/24-evaluations/graders.html' | relative_url }}).

## 3. Self-improving harnesses

Here the loop edits its own setup, and the open question is whether the gain carries over.

| Source | Kind | In one line |
|---|---|---|
| [Harness Engineering for Self-Improvement](https://lilianweng.github.io/posts/2026-07-04-harness/), Lilian Weng, 2026-07-04 | post | expects near-term self-improvement to come through harness changes more than through weight changes |
| [Harness^2: Recursive Agent Harnessing for an Open World](https://arxiv.org/abs/2610.14224), Ruiyao Xu et al., 2026-10-09 | paper | edits a harness for a task with no trusted checker, then reuses the lessons on later tasks |
| [Prime Agent: A Self-Improving RLM Harness](https://arxiv.org/abs/2608.23552), Seth Karten et al., 2026-08-24 | paper | an open-source harness that keeps histories, memories, skills and prompts from one run to the next |
| [Self-Evolving Agent Harness](https://arxiv.org/abs/2610.18813), Chuyang Wei et al., 2026-10-13 | paper | separates what a loop may update from how a change is admitted, on fresh validation data |
| [TransHarness: From Benchmark Overfitting to Transferable Harness Evolution](https://arxiv.org/abs/2611.33757), Tianze Xia et al., 2026-11-25 | paper | learns from 300 runs outside the test set, then reports gains on two other benchmarks |
| [RRSI: Regularized Recursive Self-Improvement of Agent Harnesses](https://arxiv.org/abs/2609.24972), Peng Xia et al., 2026-09-21 | paper | caps how many edits one candidate may bundle; gains of up to 4.3 points on five unseen benchmarks |
| [EvoUndo: Recoverability-Constrained Self-Evolution for LLM Agent Harnesses](https://arxiv.org/abs/2608.28363), Tanmay Sah et al., 2026-08-28 | paper | asks whether a self-made change can be undone; across 600 tasks, 197 improving changes failed that check |
| [Harness-Delta Attribution: Dissecting Gains From Harness Evolution](https://arxiv.org/abs/2610.22466), Wenxuan Ding et al., 2026-10-15 | paper | splits a gain into overfitting, extra compute and a remainder; overfitting averaged 54 percent |
| [Self-Evolving Coding Agents via Harness-Policy Optimization](https://arxiv.org/abs/2610.22791), Zhepei Wei et al., 2026-10-16 | paper | improves the harness and trains the model in turn; one model rose from 57.8 to 64.8 percent |

Read more: [The self-improving harness]({{ '/sections/20-loop-engineering/self-improving-harness.html' | relative_url }}), [Self-improving systems]({{ '/sections/20-loop-engineering/self-improving-systems.html' | relative_url }}), [Self-improving harness research]({{ '/sections/17-building-a-harness/self-improving-harnesses.html' | relative_url }}).

## 4. Hill-climbing and optimization

Hill-climbing keeps a change only when the score rises, and these sources add cost and unseen tasks to that rule.

| Source | Kind | In one line |
|---|---|---|
| [Measure Then Revise: Budgeted Compute Routers From a Harness Self-Improvement Loop](https://arxiv.org/abs/2611.39968), Tanmay Sah et al., 2026-11-29 | paper | prompt rules and guards helped little on unseen tasks; routing of reasoning effort carried over better |
| [A Closer Look at Agentic BBO: Benchmarking LLM Agents for Black-Box Optimization](https://arxiv.org/abs/2610.12183), Ming Chen et al., 2026-10-08 | paper | agents as optimizers in five domains, under one fixed budget of evaluations |
| [ParetoSaddler: Pareto-Guided Optimization of Agent Harnesses for Quality and Cost](https://arxiv.org/abs/2611.02079), Xingzhi Qian et al., 2026-11-01 | paper | optimizes quality and cost together; on one benchmark quality rose from 56.22 to 62.89 percent as cost fell |
| [HarnessPro: Recursive Harness Self-Improvement with Pareto Optimization for Performance-Cost Trade-offs](https://arxiv.org/abs/2610.26770), Zhuoshi Pan et al., 2026-10-19 | paper | returns three harnesses, one cheap, one balanced and one strong, scored with model-written tests |
| [Naive Prompt Optimization: Rethinking the Need for Complex Prompt Search](https://arxiv.org/abs/2608.27266), Yuan Chang and Xiaoqi Chen, 2026-08-27 | paper | one line of prompt revisions matched or beat a complex search on two tasks; the authors call it preliminary |
| [FrugalEvo: Towards Cost-Aware LLM-Guided Program Evolution](https://arxiv.org/abs/2610.03675), Hui Chen et al., 2026-10-02 | paper | measures gain per dollar: a strong model proposes ideas and a cheaper one writes the code |
| [Agora: Git as Shared Memory for Collective AutoResearch](https://arxiv.org/abs/2609.18094), Yifan Zhang et al., 2026-09-16 | paper | 13 model workers shared 1,703 results through one repository over nearly 12 days |
| [AutoResearch at Production Scale: Failure Modes and a Multi-Agent Framework](https://arxiv.org/abs/2609.30541), Aparajith Chandran et al., 2026-09-24 | paper | more than 220 experiments in twelve weeks, and five failure modes, metric fixation among them |
| [autoresearch](https://github.com/karpathy/autoresearch), Andrej Karpathy | code | an agent edits one training file, trains for five minutes, then keeps or discards the change |

Read more: [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }}), [The ratchet]({{ '/sections/20-loop-engineering/the-ratchet.html' | relative_url }}), [Hill-climbing and quality ratchets]({{ '/sections/10-orchestration/hill-climbing.html' | relative_url }}).

## 5. Software factories and coding agents

A software factory is many loops at once, from a task to a shipped change.

| Source | Kind | In one line |
|---|---|---|
| [Inside OpenAI’s agentic software factory](https://newsletter.pragmaticengineer.com/p/openai-software-factory), Gergely Orosz, The Pragmatic Engineer, 2026-09-15 | article | agents carry a change from a stated outcome through tests, review and rollout. Partly paywalled |
| [Harness Engineering for Software Engineering via Modular Executable Dev-Primitives](https://arxiv.org/abs/2610.07832), Haibo Jin et al., 2026-10-06 | paper | turns parts of a repository into executable pieces that the harness switches on as needed |
| [foreman](https://github.com/thruwire/foreman), thruwire | code | a supervisor that judges a coding agent's progress and picks one action: continue, steer, stop, retry or escalate |
| [spec-kit](https://github.com/github/spec-kit), GitHub | code | a toolkit of templates and processes for spec-driven development with coding agents |
| [compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin), EveryInc | code | 39 skills for one loop: brainstorm, plan, build, review, then save what was learned |
| [mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent), SWE-agent | code | a coding agent of about 100 lines, with bash as its only tool |
| [Git at any scale](https://cursor.com/blog/git-at-any-scale), Vicent Martí, Cursor, 2026-08-18 | post | a design for hosting repositories at scale: pushes go to a log, and reads spread across replicas |

Read more: [Shipping with agents]({{ '/sections/22-shipping-with-agents/' | relative_url }}), [Case studies]({{ '/sections/20-loop-engineering/case-studies.html' | relative_url }}).

## 6. Harness and context engineering

The harness is what the loop changes, and these sources measure how much it matters.

| Source | Kind | In one line |
|---|---|---|
| [HarnessTax: How Much Does the Harness Matter for Coding Agents?](https://arxiv.org/abs/2612.05657), Melissa Z. Pan et al., 2026-12-03 | paper | same model, three harnesses: similar success and very different cost, much of it text sent again on every call |
| [An Empirical Study of Harness Design for Coding Agents](https://arxiv.org/abs/2609.20804), Run-Ze Fan et al., 2026-09-17 | paper | 176 matched settings: planning helps weaker models, and context management matters more as the window shrinks |
| [What Compact MoE Models Reveal About Coding Harnesses](https://arxiv.org/abs/2611.38385), Pawel Zarzycki, 2026-11-28 | paper | one small model solved 100 and 101 issues in two harnesses, and only 63 were the same issues |
| [Letting Models Manage Their Own Context: Where We Stand](https://arxiv.org/abs/2611.34147), Alessio Devoto et al., 2026-11-25 | paper | the model decides what to drop from its context; one model went from 21 to 56 percent on a tight budget |
| [Rethinking skills and prompts for GPT-6 Astra](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra), OpenAI Developers | post | rewrite instructions after a model upgrade: shorter, less step by step, with "done" defined first |
| [More Memory, Worse Agents: Error Reproduction and Anti-Persistence in LLM Agents](https://arxiv.org/abs/2610.27406), Ruhan Wang, Kishan Panaganti and Dongruo Zhou, 2026-10-19 | paper | saved rules and summaries can carry an old error into later runs; keeping only the raw records did better |
| [agentskills](https://github.com/agentskills/agentskills), agentskills on GitHub | spec | the open format for a skill: a folder with a SKILL.md file that an agent loads when a task matches |
| [Unhobbling agent harnesses](https://claude.dev/blog/unhobbling-agent-harnesses/), Lance Martin, 2026-12-08 | post | rules written for older models now cost money: a re-check ritual added about 23 percent to cost, with no gain in performance |

Read more: [What is a harness?]({{ '/sections/02-what-is-a-harness/' | relative_url }}), [Context files]({{ '/sections/04-context-files/' | relative_url }}), [Building your own harness]({{ '/sections/17-building-a-harness/' | relative_url }}).

## How to read these if you only use a chat app

Start with three posts. None of them needs code.

1. [Unhobbling agent harnesses](https://claude.dev/blog/unhobbling-agent-harnesses/). It is about the instructions you write, and the same advice fits project instructions in a chat app.
2. [Rethinking skills and prompts for GPT-6 Astra](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra). A second vendor gives the same lesson, with examples of what to delete.
3. [Harness Engineering for Self-Improvement](https://lilianweng.github.io/posts/2026-07-04-harness/). Read the headings first. It is the map for everything else here.

Then read papers this way:

- Read the abstract and stop. Open the full paper only when a number matters to you.
- Note three things: what stayed fixed, what was changed, and what was held out.
- Skip the method names. Keep the question and the result.

<details markdown="1">
<summary>Worked example: one abstract, read in two minutes</summary>

The paper is Harness-Delta Attribution, row 8 of theme 3.

| Question | What the abstract says |
|---|---|
| What stayed fixed? | the model's weights |
| What was changed? | the prompts, skills, tools and orchestration code around the model |
| What was measured? | how much of a gain is overfitting, how much is extra compute, and what remains |
| How big was the study? | 11 models and three frameworks, with 21 settings that showed a significant gain |
| The headline number | on average overfitting explained 54 percent of the gain, and extra compute 14 percent |
| What it does not say | the share for your tasks. Carry-over to held-out tasks varied widely |

One line to keep: do not count a gain until a held-out test shows it.

</details>

Read more: [Start here: loops without a custom harness]({{ '/sections/20-loop-engineering/beginner-on-ramp.html' | relative_url }}), [Harness habits in a chat app]({{ '/sections/19-chat-and-desktop-clients/harness-habits-in-a-chat-app.html' | relative_url }}).

## What goes wrong when you read research

| Pitfall | What happens | Instead |
|---|---|---|
| One preprint's number is treated as settled | a later study on other tasks can find a different number | look for a second study on the same question |
| A benchmark gain is read as a gain on your work | the tasks are someone else's | run your own ten cases |
| Only the headline gain is read | in one study overfitting explained 54 percent of such gains on average | ask what was held out |
| A vendor's post is read as neutral | it describes the vendor's own product | pair it with an independent study |
| A method is copied because it has a name | a simple baseline was never tried | try the plain version first |

Read more: [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }}), [Benchmarks and saturation]({{ '/sections/24-evaluations/benchmarks.html' | relative_url }}).

## Try it

{: .new-title }
> Try this Monday
>
> 1. Open one row of "Start here" and read only the abstract, or the first screen of a post.
> 2. Paste it into Claude Desktop, claude.ai or Copilot Chat. Ask what stayed fixed, what was changed and what was held out.
> 3. Write one line: what would you check on your own work before you believed the result?

## Sources

Each address was opened on 2026-12-11. The title, the authors and the date are as its own page gives them.

- Loop controllers: Yi Wang et al., [LoopArena: Benchmarking Models as Runtime Controllers for Loop Engineering](https://arxiv.org/abs/2608.28281), arXiv, 2026-08-28. Verified 2026-12-11.
- A multi-day outer loop: Haoyang Yan et al., [Harness-of-Harness: Multi-Day Autonomous Software Development with Continual Improvement](https://arxiv.org/abs/2609.01481), arXiv, 2026-09-01. Verified 2026-12-11.
- Where to place a check: Zhengxin Zhang et al., [Rethinking Verification in Agent Harnesses](https://arxiv.org/abs/2610.34577), arXiv, 2026-10-25. Verified 2026-12-11.
- Disagreement as a signal: Caiqi Zhang et al., [VeriHarness: Scaling Agentic Verification for Long-Horizon Tasks](https://arxiv.org/abs/2610.00972), arXiv, 2026-10-01. Verified 2026-12-11.
- Transactions for agents: Zhaoyan Sun, Xiaoxiao Wang and Guoliang Li, [Agentic Transaction: Towards ACID-Compliant Agent Systems](https://arxiv.org/abs/2608.13900), arXiv, 2026-08-14. Verified 2026-12-11.
- A skill that writes a check: Cursor, [create-verification-skill](https://github.com/cursor/plugins/blob/main/pstack/skills/create-verification-skill/SKILL.md), plugins repository on GitHub. Verified 2026-12-11.
- Harness reliability: Zhiyong Cao et al., [Trial by Trace: Benchmarking AI Agent Harnesses for Reliability and Failure Attribution](https://arxiv.org/abs/2610.32285), arXiv, 2026-10-23. Verified 2026-12-11.
- Where a failure belongs: Harsh Raj et al., [Model or Harness? An Interaction-Centric Taxonomy for Localizing Agent Failures](https://arxiv.org/abs/2607.28802), arXiv, 2026-07-30. Verified 2026-12-11.
- Building a harness as a benchmark: Yuyao Ge et al., [Doc2Harness: Benchmarking LLMs on Long-Horizon Harness Engineering of Coding Agents](https://arxiv.org/abs/2610.20344), arXiv, 2026-10-14. Verified 2026-12-11.
- Model-written checkers: Jianing Yin et al., [VerifierBench: Benchmarking the Generation of Executable Verifiers for LLM Agents](https://arxiv.org/abs/2610.28679), arXiv, 2026-10-19. Verified 2026-12-11.
- Tests judged against many solutions: Han Li et al., [TestPrism: Rethinking Test Evaluation Beyond a Single Reference](https://arxiv.org/abs/2610.12289), arXiv, 2026-10-08. Verified 2026-12-11.
- Search wins that do not carry over: Víctor Gallego, [Gaming Without an Attacker: Benchmark Fingerprinting in LLM-Driven Search Under Selection Pressure](https://arxiv.org/abs/2608.08722), arXiv, 2026-08-09, single-author preprint. Verified 2026-12-11.
- One model in twelve harness setups: Shilin Zhu and Shiqi Mei, Runta, [Introducing FrontierHarness Eval](https://runta.com/blog/introducing-frontierharness-eval/), 2026-09-01. Verified 2026-12-11.
- Tasks built to resist contamination: Tencent WorkBuddy Bench Team et al., [Tencent WorkBuddy Bench: A Multi-Domain Coding-Agent Benchmark with Contamination-Resistant Task Construction](https://arxiv.org/abs/2607.20911), arXiv, 2026-07-23. Verified 2026-12-11.
- The survey: Lilian Weng, [Harness Engineering for Self-Improvement](https://lilianweng.github.io/posts/2026-07-04-harness/), Lil'Log, 2026-07-04. Verified 2026-12-11.
- Harness edits with no trusted checker: Ruiyao Xu et al., [Harness^2: Recursive Agent Harnessing for an Open World](https://arxiv.org/abs/2610.14224), arXiv, 2026-10-09. Verified 2026-12-11.
- A harness that keeps what it learns: Seth Karten et al., [Prime Agent: A Self-Improving RLM Harness](https://arxiv.org/abs/2608.23552), arXiv, 2026-08-24. Verified 2026-12-11.
- Admission rules for changes: Chuyang Wei et al., [Self-Evolving Agent Harness](https://arxiv.org/abs/2610.18813), arXiv, 2026-10-13. Verified 2026-12-11.
- Changes that carry over: Tianze Xia et al., [TransHarness: From Benchmark Overfitting to Transferable Harness Evolution](https://arxiv.org/abs/2611.33757), arXiv, 2026-11-25. Verified 2026-12-11.
- Limits on bundled edits: Peng Xia et al., [RRSI: Regularized Recursive Self-Improvement of Agent Harnesses](https://arxiv.org/abs/2609.24972), arXiv, 2026-09-21. Verified 2026-12-11.
- Changes that can be undone: Tanmay Sah et al., [EvoUndo: Recoverability-Constrained Self-Evolution for LLM Agent Harnesses](https://arxiv.org/abs/2608.28363), arXiv, 2026-08-28. Verified 2026-12-11.
- What a gain is made of: Wenxuan Ding et al., [Harness-Delta Attribution: Dissecting Gains From Harness Evolution](https://arxiv.org/abs/2610.22466), arXiv, 2026-10-15. Verified 2026-12-11.
- Harness and model improved in turn: Zhepei Wei et al., [Self-Evolving Coding Agents via Harness-Policy Optimization](https://arxiv.org/abs/2610.22791), arXiv, 2026-10-16. Verified 2026-12-11.
- Edits scored on unseen tasks under a budget: Tanmay Sah et al., [Measure Then Revise: Budgeted Compute Routers From a Harness Self-Improvement Loop](https://arxiv.org/abs/2611.39968), arXiv, 2026-11-29. Verified 2026-12-11.
- Agents as optimizers: Ming Chen et al., [A Closer Look at Agentic BBO: Benchmarking LLM Agents for Black-Box Optimization](https://arxiv.org/abs/2610.12183), arXiv, 2026-10-08. Verified 2026-12-11.
- Quality and cost together: Xingzhi Qian et al., [ParetoSaddler: Pareto-Guided Optimization of Agent Harnesses for Quality and Cost](https://arxiv.org/abs/2611.02079), arXiv, 2026-11-01. Verified 2026-12-11.
- Three harnesses for three budgets: Zhuoshi Pan et al., [HarnessPro: Recursive Harness Self-Improvement with Pareto Optimization for Performance-Cost Trade-offs](https://arxiv.org/abs/2610.26770), arXiv, 2026-10-19. Verified 2026-12-11.
- A simple baseline for prompt search: Yuan Chang and Xiaoqi Chen, [Naive Prompt Optimization: Rethinking the Need for Complex Prompt Search](https://arxiv.org/abs/2608.27266), arXiv, 2026-08-27. Verified 2026-12-11.
- Gain per dollar: Hui Chen et al., [FrugalEvo: Towards Cost-Aware LLM-Guided Program Evolution](https://arxiv.org/abs/2610.03675), arXiv, 2026-10-02. Verified 2026-12-11.
- Shared results in one repository: Yifan Zhang et al., [Agora: Git as Shared Memory for Collective AutoResearch](https://arxiv.org/abs/2609.18094), arXiv, 2026-09-16. Verified 2026-12-11.
- Failure modes at production scale: Aparajith Chandran et al., [AutoResearch at Production Scale: Failure Modes and a Multi-Agent Framework](https://arxiv.org/abs/2609.30541), arXiv, 2026-09-24. Verified 2026-12-11.
- The keep-or-discard pattern in code: Andrej Karpathy, [autoresearch](https://github.com/karpathy/autoresearch), GitHub repository. Verified 2026-12-11.
- A software factory in practice: Gergely Orosz, [Inside OpenAI’s agentic software factory](https://newsletter.pragmaticengineer.com/p/openai-software-factory), The Pragmatic Engineer, 2026-09-15. The page is paywalled after its third section, and only the open part was read. Verified 2026-12-11.
- Executable parts of a repository: Haibo Jin et al., [Harness Engineering for Software Engineering via Modular Executable Dev-Primitives](https://arxiv.org/abs/2610.07832), arXiv, 2026-10-06. Verified 2026-12-11.
- A supervisor for coding agents: thruwire, [foreman](https://github.com/thruwire/foreman), GitHub repository. Verified 2026-12-11.
- Spec-driven development: GitHub, [spec-kit](https://github.com/github/spec-kit), GitHub repository. Verified 2026-12-11.
- A loop that saves what it learned: EveryInc, [compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin), GitHub repository. Verified 2026-12-11.
- A small coding agent: SWE-agent, [mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent), GitHub repository. Verified 2026-12-11.
- Repository hosting at scale: Vicent Martí, Cursor, [Git at any scale](https://cursor.com/blog/git-at-any-scale), 2026-08-18. Verified 2026-12-11.
- How much the harness matters: Melissa Z. Pan et al., [HarnessTax: How Much Does the Harness Matter for Coding Agents?](https://arxiv.org/abs/2612.05657), arXiv, 2026-12-03. Verified 2026-12-11.
- Harness parts varied one at a time: Run-Ze Fan et al., [An Empirical Study of Harness Design for Coding Agents](https://arxiv.org/abs/2609.20804), arXiv, 2026-09-17. Verified 2026-12-11.
- Same score, different issues: Pawel Zarzycki, [What Compact MoE Models Reveal About Coding Harnesses](https://arxiv.org/abs/2611.38385), arXiv, 2026-11-28, single-author preprint. Verified 2026-12-11.
- Models managing their own context: Alessio Devoto et al., [Letting Models Manage Their Own Context: Where We Stand](https://arxiv.org/abs/2611.34147), arXiv, 2026-11-25. Verified 2026-12-11.
- Instructions after a model upgrade: OpenAI Developers, [Rethinking skills and prompts for GPT-6 Astra](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra). The page shows no author and no date. Verified 2026-12-11.
- Memory that repeats errors: Ruhan Wang, Kishan Panaganti and Dongruo Zhou, [More Memory, Worse Agents: Error Reproduction and Anti-Persistence in LLM Agents](https://arxiv.org/abs/2610.27406), arXiv, 2026-10-19. Verified 2026-12-11.
- The skill format: agentskills, [agentskills](https://github.com/agentskills/agentskills), GitHub repository. Verified 2026-12-11.
- Outdated structure in a harness: Lance Martin, [Unhobbling agent harnesses](https://claude.dev/blog/unhobbling-agent-harnesses/), 2026-12-08. Verified 2026-12-11.
- The diagram and the reading advice were written for this page.

{% include page_nav.html %}
