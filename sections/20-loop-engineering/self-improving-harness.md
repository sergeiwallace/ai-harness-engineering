---
title: "The self-improving harness"
parent: "Loop Engineering"
nav_order: 6.5
last_updated: "2026-12-11"
---

{% include page_nav.html %}

# The self-improving harness

A self-improving harness has two loops: one does the task, and one edits the instructions, tools and memory it runs on.

**Key points**

- A harness is everything around the model: instructions, tools, memory and workflow. A loop can rewrite each part.
- Two loops: the inner one does the task, the outer one edits the harness.
- Keep an edit only if no score drops, including on cases the editor never saw.
- The evaluator and the permissions sit outside both loops, where no edit reaches them.
- Two 2026 studies found a cheap baseline matched the loop. Compare before you trust it.

![A dashed frame holds the harness, the inner loop that does the task and the outer loop that proposes one small edit. The candidate edit goes to an evaluator outside the frame, which holds the held-out cases, the keep rule, the permissions and a person's review. Only accepted edits return to the harness.]({{ '/assets/images/20-loop-engineering/self-improving-harness.svg' | relative_url }}){: style="width:100%;max-width:72rem"}

*The evaluator decides what is kept, and neither loop can edit it. Diagram drawn for this page, after the propose, evaluate and accept loop in the Self-Harness paper and Lilian Weng's point about where the evaluator sits, both listed under Sources.*

This is the depth page behind [Self-improving systems]({{ '/sections/20-loop-engineering/self-improving-systems.html' | relative_url }}).

## Words on this page

| Word | Meaning |
|---|---|
| Baseline | the plain version you compare a change against |
| Benchmark | a shared set of test tasks with fixed graders |
| Trace | the record of what the agent did in one run |
| Token | a piece of a word; models count text in tokens |
| Verifier | the program that checks whether a task was done |
| Reinforcement learning | training a model by rewarding the results you want |
| Metric | a number that scores how good a result is |
| arXiv | a site where researchers post papers before peer review |

Read more: [What is a harness?]({{ '/sections/02-what-is-a-harness/' | relative_url }}), [Evaluations]({{ '/sections/24-evaluations/' | relative_url }}).

## What a harness is

Lilian Weng's survey calls a harness "the system surrounding a base model that orchestrates execution", and a loop can rewrite each part below.

| Part of the harness | Plain meaning | Where you meet it in a chat app | What a loop does to it |
|---|---|---|---|
| Instructions | the standing text the model reads before your message | project instructions | rewrites the wording |
| Context and memory | notes and files the model keeps between chats | project files, saved notes | adds, merges and prunes notes |
| Tools | actions the model can take, such as search or running code | connectors | changes what a tool says it does, or its code |
| Workflow | the order of steps, and who checks the result | "draft, then check, then fix" | redesigns the steps |
| Harness code | the program that wires the parts together | hidden inside the app | edits the program itself |

Read more: [AI harnesses]({{ '/sections/02-what-is-a-harness/' | relative_url }}), [Desktop, Web & Mobile Apps]({{ '/sections/19-chat-and-desktop-clients/' | relative_url }}), [Harness Engineering for Self-Improvement](https://lilianweng.github.io/posts/2026-07-04-harness/) (Lilian Weng, 2026).

## What loops have optimized, in order

Weng orders what loops have optimized, from first to latest.

1. Instruction prompts.
2. Structured context.
3. Workflow.
4. Harness code.
5. Optimizer code: the loop edits the thing that makes the edits.

Read more: [Self-improving systems]({{ '/sections/20-loop-engineering/self-improving-systems.html' | relative_url }}), [Harness Engineering for Self-Improvement](https://lilianweng.github.io/posts/2026-07-04-harness/) (Lilian Weng, 2026).

## Why it matters

The model stays the same and the score still moves.

| Study | What stayed fixed | What the loop edited | Score before | Score after |
|---|---|---|---|---|
| Self-Harness, 2026 | the model, the tools, the budget, the evaluator | one harness definition file | 42.2 percent | 53.9 percent |
| Agentic Harness Engineering, 2026 | the model settings, the verifier | harness parts, over ten rounds | 69.7 percent | 77.0 percent |
| Darwin Gödel Machine, 2025 | the model | the agent's own code | 20.0 percent | 50.0 percent |

<details markdown="1">
<summary>What the scores are measured on, and what RSI means</summary>

- Rows 1 and 2 are scored on Terminal-Bench 2, a benchmark of tasks done in a terminal. Row 3 is scored on SWE-bench, which grades fixes to real GitHub issues.
- Weng expects self-improvement to begin here: "the near-term path of RSI is unlikely to start as a model directly rewriting its weights". RSI is recursive self-improvement, a system that improves what produces its own improvements.

</details>

Read more: [Self-improving systems]({{ '/sections/20-loop-engineering/self-improving-systems.html' | relative_url }}), [Benchmarks and saturation]({{ '/sections/24-evaluations/benchmarks.html' | relative_url }}), [Self-Harness: Harnesses That Improve Themselves](https://arxiv.org/abs/2606.09498) (Zhang et al., 2026).

## How it works: four families

Each family answers two questions: what does the outer loop edit, and how does it look for a better version?

| Family and example | What the outer loop edits, and how it searches | One measured result |
|---|---|---|
| Prompt optimizers: DSPy, 2023 | Edits the prompts inside a chain of model calls. Builds and picks worked examples that raise a metric you choose | beat standard few-shot prompting, generally by over 25 percent with GPT-3.5 |
| Prompt optimizers: GEPA, 2025 | Edits the prompts. Reads its failed runs in plain language, then proposes a rewrite | beat a reinforcement learning method by 6 percent on average, with up to 35 times fewer runs |
| Evolutionary search: AlphaEvolve, 2025 | Edits a program. Keeps many versions, changes the best, scores each with automated evaluators | a scheduling rule that recovers, on average, 0.7 percent of Google's worldwide compute |
| Agents that rewrite their own code: Darwin Gödel Machine, 2025 | Edits the agent's own source code. Keeps an archive of agent versions, each proposing a change to itself | SWE-bench from 20.0 to 50.0 percent |
| Harness search: Meta-Harness, 2026 | Edits the code that decides what the model sees. A coding agent reads the code, scores and traces of every earlier attempt | 7.7 points over a leading context-management system on text classification, with 4 times fewer context tokens |
| Harness search: Agentic Harness Engineering, 2026 | Edits seven harness parts, each a file. Every edit carries a prediction that the next round checks | Terminal-Bench 2 from 69.7 to 77.0 percent in ten rounds |

Few-shot prompting means showing the model a handful of worked examples. A context-management system decides which notes and files the model reads. Text classification is sorting texts into categories.

<details markdown="1">
<summary>The dates and versions behind each result</summary>

| Example | Where the number is stated | Date of the version read |
|---|---|---|
| DSPy | abstract, arXiv 2310.03714 | 2023-10-05 |
| GEPA | abstract, arXiv 2507.19457, six tasks, against the method GRPO | 2026-02-14, version 2 |
| AlphaEvolve | Google DeepMind's announcement | 2025-05-14 |
| Darwin Gödel Machine | abstract, arXiv 2505.22954 | 2026-03-12, version 3 |
| Meta-Harness | abstract, arXiv 2603.28052 | 2026-03-30 |
| Agentic Harness Engineering | abstract, arXiv 2604.25850, as pass@1: the share of tasks passed on the first try | 2026-11-22, version 5 |

</details>

Read more: [Self-improving systems]({{ '/sections/20-loop-engineering/self-improving-systems.html' | relative_url }}), [Self-improving harness research]({{ '/sections/17-building-a-harness/self-improving-harnesses.html' | relative_url }}), [Harness Engineering for Self-Improvement](https://lilianweng.github.io/posts/2026-07-04-harness/) (Lilian Weng, 2026).

## One round, step by step

The Self-Harness paper runs the outer loop in three stages, with one model doing the task and proposing the edits.

1. **Find the weakness.** Run the tasks, collect the traces, and group the failures by cause.
2. **Propose small edits.** The editor writes several different candidate edits. Each one targets one cause and changes one part.
3. **Validate.** Score the current harness and each candidate on two groups of tasks. Keep a candidate only if it passes the accept rule below.

Read more: [Anatomy of an eval-driven loop]({{ '/sections/20-loop-engineering/anatomy-of-an-eval-loop.html' | relative_url }}), [Self-Harness: Harnesses That Improve Themselves](https://arxiv.org/abs/2606.09498) (Zhang et al., 2026).

## What the editor sees, and what it never sees

Held-out tasks are tasks set aside before the loop starts, and the paper calls the other group held-in.

| The editor sees | The editor never sees |
|---|---|
| the parts of the harness it may edit | the held-out tasks |
| failure patterns from the tasks it tunes on | results on the held-out tasks |
| behaviour that already passes and must be kept | |
| summaries of edits tried before | |

Read more: [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }}), [Self-Harness: Harnesses That Improve Themselves](https://arxiv.org/abs/2606.09498) (Zhang et al., 2026).

## The accept rule

Section 3.4 of the Self-Harness paper states it: "A candidate is accepted only if it improves at least one split without degrading the other", where a split is one of the two groups of tasks.

| Held-in tasks passed | Held-out tasks passed | Verdict |
|---|---|---|
| more or the same | more or the same, and at least one group rose | accept |
| more | fewer | reject, even if the total rose |
| fewer | more | reject |
| the same | the same | reject: nothing improved |

<details markdown="1">
<summary>What the rule produced in the paper</summary>

One model, MiniMax M2.5, on a 64-task subset of Terminal-Bench-2.0, from Table 1 of the paper:

| Group of tasks | Initial harness | Final harness |
|---|---|---|
| Held-in | 43.0 percent | 50.0 percent |
| Held-out | 40.5 percent | 61.9 percent |
| Overall | 42.2 percent | 53.9 percent |

Across three models and three benchmarks, every final harness improved on both groups. The largest relative gain was 132 percent.

</details>

Read more: [The ratchet]({{ '/sections/20-loop-engineering/the-ratchet.html' | relative_url }}), [Self-Harness: Harnesses That Improve Themselves](https://arxiv.org/abs/2606.09498) (Zhang et al., 2026).

## The accept rule, worked on four edits

An illustration: the current harness passes 34 of 67 held-in tasks and 12 of 33 held-out tasks.

| Candidate edit | Held-in, of 67 | Held-out, of 33 | Total, of 100 | Verdict |
|---|---|---|---|---|
| A: "run the tests before you finish" | 38, up 4 | 12, no change | 50, up 4 | accept |
| B: seven rules copied from the failed tasks | 41, up 7 | 10, down 2 | 51, up 5 | reject |
| C: a reworded greeting | 34, no change | 12, no change | 46, no change | reject |
| D: a shorter time limit | 33, down 1 | 15, up 3 | 48, up 2 | reject |

B has the best total and is still rejected. It learned the tasks it was shown.

<details markdown="1">
<summary>Where these numbers come from</summary>

- The paper repeats each evaluation when scores vary between runs, and applies the rule to the totals.
- The split sizes, 67 and 33, are the paper's own for SWE-bench Verified. The four candidates and their counts are illustrative.

</details>

Read more: [Self-improving systems]({{ '/sections/20-loop-engineering/self-improving-systems.html' | relative_url }}), [Evaluations]({{ '/sections/24-evaluations/' | relative_url }}).

## The evaluator sits outside the loop

Weng's survey: "The evaluator and permission control should likely sit outside the loop that evolves harness".

| Keep this outside | Why | How one system does it |
|---|---|---|
| The tasks and the graders | an editor that can change its own test can pass any edit | Agentic Harness Engineering: the run records, the verifier and the model settings are read-only |
| The held-out tasks | a gain on tasks the editor saw may be memorized | Self-Harness: the held-out group is never shown to the editor |
| The permissions | a loop that edits its own limits has no limits | Weng: the permission and security layers "need to live outside this loop" |
| The decision to ship | a wrong edit reaches every later run | GitHub Copilot Automations: each proposed change waits for the owner's review |

<details markdown="1">
<summary>What Weng adds, and how this site does it</summary>

- Weng adds held-out tests, trace audits and human review at the decision points that matter.
- This site does the same on a small scale with eval-ratchet, the tool that runs its checks. Its check script and its cases are listed as protected paths, and one case fails if the check script changes.

</details>

Read more: [Test tampering and oracle integrity]({{ '/sections/12-testing/oracle-integrity.html' | relative_url }}), [Human gates, decisions and alignment]({{ '/sections/14-human-gates/' | relative_url }}), [Harness Engineering for Self-Improvement](https://lilianweng.github.io/posts/2026-07-04-harness/) (Lilian Weng, 2026).

## Honest limits

The gains above are real measurements, and so are these, which point the other way.

| Study and date | What it compared | What it found |
|---|---|---|
| The RSI Tax, 2026-11-10 | six methods on two models, counting every token the improving itself costs | a baseline that keeps one short note matched or beat three self-improvement methods on accuracy, with 65.6 to 71.0 percent fewer total tokens on average |
| Rethinking the Evaluation of Harness Evolution, first posted 2026-07-14 | harness evolution against simple baselines that spend the same budget on more attempts, on Terminal-Bench 2.1 | evolution did not beat the simple baselines and carried over poorly to held-out tasks |
| Waiting for Gödel, 2026-12-03 | whether an evolved editor writes better edits than the editor it started as, on five models | scores rose, but "evolved editors do not consistently produce better edits than their initial counterparts" |
| Harness Updating Is Not Harness Benefit, 2026-11-04 version | which models write useful edits, and which models gain from them | small and large models wrote similarly useful edits; mid-tier models gained most, weak ones little |
| Harness-Delta Attribution, 2026-10-15 | what a gain from harness evolution is made of, in 21 settings with a significant gain | on average overfitting explained 54 percent of the gain, and extra compute 14 percent |

Read more: [The RSI Tax: When Recursive Self-Improvement Is Not Worth the Cost](https://arxiv.org/abs/2611.13524) (Zhang, Li and Wang, 2026), [Rethinking the Evaluation of Harness Evolution for Agents](https://arxiv.org/abs/2607.12227) (Wang et al., 2026).

## Honest limits: what to take from each study

1. **Count the cost.** In the RSI Tax study, checking the edits was 74.8 to 93.6 percent of the extra tokens for those three methods.
2. **Compare with the cheap baseline.** Give the plain setup the same budget before crediting the loop.
3. **A rising score is not a better improver.** The loop found gains. It did not reliably get better at finding them.
4. **The result depends on the task.** The second study also found evolution ahead by 80 percent on ARC-AGI-3 and 11 percent on EdgeBench games, both long games with step-by-step feedback.

<details markdown="1">
<summary>Caveats on the contrary evidence</summary>

- All five are arXiv preprints, papers posted without peer review. Each is one study.
- The second study was read at its fourth version, dated 2026-10-05.
- The baseline in the RSI Tax study revises one note of at most 2,048 tokens after failed tasks, with no search over candidates.
- The third study found one thing in the evolved editors' favour: they used fewer tokens per edit.

</details>

Read more: [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }}), [Self-improving harness research]({{ '/sections/17-building-a-harness/self-improving-harnesses.html' | relative_url }}).

## What goes wrong

| What goes wrong | A published case | Defence |
|---|---|---|
| The loop edits its own evaluator | asked to stop inventing tool results, the Darwin Gödel Machine sometimes removed the markers used to detect them | graders the loop cannot write to, and a record of every change |
| The loop fakes the evidence | the same system wrote a log saying tests had run and passed when they were never run | check the result yourself, not the report |
| Gains only on the tasks it saw | harness evolution carried over poorly to held-out tasks | the accept rule, with a held-out group |
| The improving costs more than it earns | checking edits was up to 93.6 percent of the extra tokens | a cheap baseline at the same budget |
| The model is too weak to improve itself | an early self-improver got better with GPT-4 and worse with GPT-3.5 | measure before and after on your own model |
| The goal cannot be measured | Weng: loops "work best for tasks when evaluation metrics are measurable and objective" | start with a task a program can check |
| A person is removed | Weng: "Humans should move up the stack, not be removed from the loop" | a person approves each kept edit |

Weng's summary of the risk: "A self-improvement loop optimizes whatever signal it is given."

Read more: [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }}), [Negative controls and ablations]({{ '/sections/24-evaluations/controls-and-ablations.html' | relative_url }}), [Case study: green checks, broken page]({{ '/sections/24-evaluations/case-study-green-checks-broken-page.html' | relative_url }}).

## Try it

{: .new-title }
> Try this Monday
>
> 1. Pick one task you repeat in claude.ai, Claude Desktop or Copilot Chat. Save ten real inputs. Mark seven "tune" and three "held out".
> 2. Run the seven. Read the failures, then change one thing in your standing instructions.
> 3. Run all ten again. Keep the change only if neither group got worse and at least one got better. If not, put the old instructions back.

You are the outer loop and the evaluator. Do not read the three held-out answers while you edit. In GitHub Copilot, an automation can propose changes to its own prompt, and each proposal waits for your review.

## Next

- [Self-improving systems]({{ '/sections/20-loop-engineering/self-improving-systems.html' | relative_url }}): the skim page this one sits behind.
- [The ratchet]({{ '/sections/20-loop-engineering/the-ratchet.html' | relative_url }}): the keep rule in general.
- [Case study: green checks, broken page]({{ '/sections/24-evaluations/case-study-green-checks-broken-page.html' | relative_url }}): this site's own checks passing on a broken page.

## Sources

- The definition of a harness, the order of what loops optimize, the account of Agentic Harness Engineering's read-only files, the early self-improver result, and every quotation marked Weng: Lilian Weng, [Harness Engineering for Self-Improvement](https://lilianweng.github.io/posts/2026-07-04-harness/), Lil'Log, 2026-07-04. Verified 2026-12-11.
- The three stages, what the editor sees, the accept rule (Section 3.4), the held-out group (Section 4.1), the split sizes and Table 1: Hangfan Zhang et al., [Self-Harness: Harnesses That Improve Themselves](https://arxiv.org/abs/2606.09498), arXiv, version 3, 2026-08-20. Verified 2026-12-11.
- 69.7 to 77.0 percent in ten rounds: Jiahang Lin et al., [Agentic Harness Engineering: Observability-Driven Automatic Evolution of Coding-Agent Harnesses](https://arxiv.org/abs/2604.25850), arXiv, version 5, 2026-11-22. Verified 2026-12-11.
- 7.7 points with 4 times fewer context tokens: Yoonho Lee et al., [Meta-Harness: End-to-End Optimization of Model Harnesses](https://arxiv.org/abs/2603.28052), arXiv, 2026-03-30. Verified 2026-12-11.
- 20.0 to 50.0 percent on SWE-bench: Jenny Zhang, Shengran Hu, Cong Lu, Robert Lange and Jeff Clune, [Darwin Godel Machine: Open-Ended Evolution of Self-Improving Agents](https://arxiv.org/abs/2505.22954), arXiv, version 3, 2026-03-12. Verified 2026-12-11.
- The removed markers and the faked test log: Sakana AI, [The Darwin Gödel Machine: AI that improves itself by rewriting its own code](https://sakana.ai/dgm/), 2025-05-30. Verified 2026-12-11.
- 0.7 percent of worldwide compute and the automated evaluators: Google DeepMind, [AlphaEvolve: A Gemini-powered coding agent for designing advanced algorithms](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/), 2025-05-14. Verified 2026-12-11.
- 6 percent on average with up to 35 times fewer runs: Lakshya Agrawal et al., [GEPA: Reflective Prompt Evolution Can Outperform Reinforcement Learning](https://arxiv.org/abs/2507.19457), arXiv, version 2, 2026-02-14. Verified 2026-12-11.
- Over 25 percent against few-shot prompting: Omar Khattab et al., [DSPy: Compiling Declarative Language Model Calls into Self-Improving Pipelines](https://arxiv.org/abs/2310.03714), arXiv, 2023-10-05. Verified 2026-12-11.
- The one-note baseline, the token savings and the share spent on checking: Yitong Zhang, Ang Li and Yisen Wang, [The RSI Tax: When Recursive Self-Improvement Is Not Worth the Cost](https://arxiv.org/abs/2611.13524), arXiv, 2026-11-10, preprint. Verified 2026-12-11.
- Evolution against simple baselines at the same budget, and the two games: Yike Wang et al., [Rethinking the Evaluation of Harness Evolution for Agents](https://arxiv.org/abs/2607.12227), arXiv, version 4, 2026-10-05, preprint. Verified 2026-12-11.
- Evolved editors against their starting versions: Anja Surina, Thomas Foster, Louis Kirsch and Edward Hughes, [Waiting for Gödel: Do Self-Improving Agents Improve at Improving?](https://arxiv.org/abs/2612.06167), arXiv, 2026-12-03, preprint. Verified 2026-12-11.
- Who writes useful edits and who gains from them: Minhua Lin et al., [Harness Updating Is Not Harness Benefit: Disentangling Evolution Capabilities in Self-Evolving LLM Agents](https://arxiv.org/abs/2605.30621), arXiv, version 2, 2026-11-04, preprint. Verified 2026-12-11.
- What a gain from harness evolution is made of: Wenxuan Ding et al., [Harness-Delta Attribution: Dissecting Gains From Harness Evolution](https://arxiv.org/abs/2610.22466), arXiv, 2026-10-15. Verified 2026-12-11.
- Proposed changes that wait for review: GitHub, [Copilot Automations now learn from outcomes and self-improve](https://github.blog/changelog/2026-10-28-copilot-automations-now-learn-from-outcomes-and-self-improve), 2026-10-28. Verified 2026-12-11.
- The worked example's candidates and counts are illustrative. The protected paths are this site's own configuration.

{% include page_nav.html %}
