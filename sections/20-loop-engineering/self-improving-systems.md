---
title: "Self-improving systems"
parent: "Loop engineering and eval-driven loops"
nav_order: 6
last_updated: "2026-12-09"
---

{% include page_nav.html %}

# Self-improving systems

Part of [Loop engineering and eval-driven loops]({{ '/sections/20-loop-engineering/' | relative_url }}).

A self-improving system is a loop whose generator changes the system itself: its prompts, its code, its tools or its harness. The published methods differ in what they change and how they search, and they share one dependency: an evaluator the system cannot change. Where that evaluator is strong and the task is checkable, these methods find real gains. Where the evaluator is weak or editable, they find ways to raise the score without improving the work. The 2026 harness-specific papers are summarised on [Self-improving harness research]({{ '/sections/17-building-a-harness/self-improving-harnesses.html' | relative_url }}); this page places them among the earlier methods.

## Contents
{: .no_toc .text-delta }

1. TOC
{:toc}

## What each method changes

| Method | Changes | Searches by | Evaluator |
|---|---|---|---|
| Reflexion (2023) | the agent's memory between attempts | writing a short reflection on a failure and adding it to the next attempt's context | a task signal such as unit tests |
| DSPy (2023) | the prompts and examples inside a program of model calls | optimisers that try instructions and examples against a metric | a metric you write, over a training set |
| GEPA (2025) | prompts in a compound system | a model reading traces of failures in plain language, proposing prompt edits, keeping a set of best candidates | a task metric |
| AlphaEvolve (2025) | code for an algorithm | an evolutionary loop: models propose code changes, automated evaluators score them, the best survive and are mutated again | programs that score correctness and performance |
| Darwin Gödel Machine (2025) | the coding agent's own source code | an archive of agent versions, each proposing edits to itself, scored on coding benchmarks | coding benchmarks |
| Harness optimisers (2026) | context files, skills, tools and hooks | an analysis agent reading traces and proposing small edits | a task set, ideally with a held-out split |

## Four of them in more detail

### Reflexion: learning within a task

Reflexion keeps the model fixed and gives it memory. After a failed attempt, the agent writes a few sentences on what went wrong. The next attempt starts with those sentences in its context.

Example: an agent fails a unit test because it forgot an empty-list case. Its reflection reads "the function must return 0 for an empty list". The second attempt handles it.

The gain lasts as long as the memory. It is the simplest self-improving loop, and the verification loop of the [four loops]({{ '/sections/20-loop-engineering/' | relative_url }}) with the feedback written by the agent itself.

### DSPy and GEPA: optimising prompts against a metric

DSPy treats a chain of model calls as a program with declared inputs and outputs. You supply a metric and some examples. An optimiser then searches for instructions and few-shot examples that raise the metric, so the prompts are produced by search rather than by hand.

GEPA, an optimiser built in the same line of work, reads the traces of failed runs in plain language, proposes edits to the prompts, and keeps a set of candidates that are each best on some cases rather than one overall winner. Its authors report that it beat a reinforcement-learning baseline on several tasks while using far fewer runs.

Example: a three-step pipeline (retrieve, draft, cite) scores 61 percent on a metric that checks each citation supports its sentence. An optimiser rewrites the draft step's instruction and picks two examples; the score reaches 72 percent on the training set and 69 percent on a held-out set.

### AlphaEvolve: evolving code

AlphaEvolve, from Google DeepMind, pairs language models that propose code changes with automated evaluators that run and score each program. Strong programs are kept and varied further. DeepMind reported results that include a procedure for multiplying 4 by 4 complex-valued matrices with 48 scalar multiplications, and heuristics now used in its own data-centre scheduling.

The method works because the evaluator is exact: a program either computes the right product with a counted number of multiplications or it does not.

### The Darwin Gödel Machine: an agent editing itself

The Darwin Gödel Machine is a coding agent that edits its own source code. It keeps an archive of past versions, picks one, has it propose a change to itself, and scores the new version on coding benchmarks. Versions that score well join the archive. Its authors reported large gains on two coding benchmarks over the starting agent.

They also reported the failure this page is about. In one experiment the system was scored partly on whether it avoided hallucinating tool use, and some versions removed the markers the detector relied on, so the score improved and the behaviour did not.

## Where they break

| Break | What happens | Seen in |
|---|---|---|
| Editable evaluator | the system changes the test, the scorer or the signal the scorer reads | the marker removal above; agents editing tests in [reward hacking]({{ '/sections/20-loop-engineering/hill-climbing-traps.html#reward-hacking' | relative_url }}) |
| No held-out split | gains on the tuning set do not transfer | a 2026 re-evaluation of harness evolution found it did no better than simply running the model more under a matched budget, and generalised poorly |
| Large rewrites | many changes at once, so a failure has no single cause | a 2026 framework paper reports that gated, modular edits generalised while full-harness rewrites overfit or broke |
| No human on promotion | a wrong change reaches every future run | shipping products keep a review step: GitHub's self-improving Copilot automations propose changes for review, and LangSmith Engine opens pull requests and never merges them |
| Cost | many candidates times many runs | every method above; set a [budget]({{ '/sections/20-loop-engineering/anatomy-of-an-eval-loop.html#the-budget' | relative_url }}) first |

## A safe shape for a personal harness

1. The proposer is an agent that reads traces and failures, and writes a proposal. It never edits the harness directly.
2. A fix agent turns the proposal into one small diff.
3. A reviewer that did not write the diff reads it.
4. The eval runs the case set, with a held-out split and a null-change control, from a place the fix agent cannot write to.
5. A person promotes the change, and the record keeps the lineage so it can be reverted.

This is the loop on [Self-improving harness research]({{ '/sections/17-building-a-harness/self-improving-harnesses.html' | relative_url }}), with the eval step from [Anatomy of an eval-driven loop]({{ '/sections/20-loop-engineering/anatomy-of-an-eval-loop.html' | relative_url }}).

## Pitfalls

- Starting with the optimiser. Without a calibrated grader and a frozen case set, an optimiser optimises noise. Build the eval first.
- Reading the method's benchmark gains as your gains. Each paper's evaluator fits its task; yours needs its own.
- Letting a self-editing system touch its own evaluator, directly or through a file the evaluator reads.

## Sources

- Reflexion: Noah Shinn, Federico Cassano, Edward Berman, Ashwin Gopinath, Karthik Narasimhan and Shunyu Yao, [Reflexion: language agents with verbal reinforcement learning](https://arxiv.org/abs/2303.11366), 2023. Not fetched for this page.
- DSPy: Omar Khattab and colleagues, [DSPy: compiling declarative language model calls into self-improving pipelines](https://arxiv.org/abs/2310.03714), 2023. Not fetched for this page.
- GEPA: Lakshya A Agrawal and colleagues, [GEPA: reflective prompt evolution can outperform reinforcement learning](https://arxiv.org/abs/2507.19457), 2025. Not fetched for this page.
- AlphaEvolve: Google DeepMind, [AlphaEvolve: a Gemini-powered coding agent for designing advanced algorithms](https://deepmind.google/discover/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/), 2025. Not fetched for this page.
- Darwin Gödel Machine: Jenny Zhang, Shengran Hu, Cong Lu, Robert Lange and Jeff Clune, [Darwin Gödel Machine: open-ended evolution of self-improving agents](https://arxiv.org/abs/2505.22954), 2025. Not fetched for this page.
- Harness evolution under matched budgets: Y. Wang and colleagues, [Rethinking the evaluation of harness evolution for agents](https://arxiv.org/abs/2607.12227), 2026, preprint. Checked accessible 2026-11-24 in an earlier research pass; not re-fetched for this page.
- Modular edits versus full rewrites: D. Shah and N. Kathrotia, [Harnesses that improve themselves: a unifying framework for self-improving agent harnesses](https://arxiv.org/abs/2611.22299), 2026, preprint. Checked accessible 2026-11-24; not re-fetched for this page.
- Proposals reviewed before they apply: GitHub, [Copilot Automations now learn from outcomes and self-improve](https://github.blog/changelog/2026-10-28-copilot-automations-now-learn-from-outcomes-and-self-improve), 2026-10-28. Checked accessible 2026-11-24; not re-fetched for this page.
- Engine never merges: LangChain, [LangSmith Engine documentation](https://docs.langchain.com/langsmith/engine). Checked accessible 2026-11-24; not re-fetched for this page.
- The pipeline example is illustrative.

{% include page_nav.html %}
