---
title: "Self-improving harness research"
parent: "The improvement loop"
grand_parent: "Building your own harness"
nav_order: 1
last_updated: "2026-12-11"
---

{% include page_nav.html %}

# Self-improving harness research

What the research on self-improving harnesses means for a personal harness, and which of its rules to copy.

**Key points**

- The research automates the improvement loop: a system reads its own traces and rewrites its prompts, skills or tools.
- Every design keeps the evaluator and the approval outside what the loop may edit.
- Checks hold better than instructions, and instructions hold worse as they multiply.
- One person's task set is small. At 50 tasks, a score can be off by about 11 points.
- One study found automatic harness changes did no better than running the model more.

![Three ranges around a measured pass rate of 80 percent. With 20 tasks the true rate could be about 17 points either way, with 50 tasks about 11 points, and with 100 tasks about 8 points. A 3-point gain is inside every range.]({{ '/assets/images/17-building-a-harness/small-sample-noise.svg' | relative_url }}){: style="width:100%;max-width:72rem"}

*Why a personal harness cannot trust a small gain. Computed for this page with the normal approximation. Diagram drawn for this page.*

## Words on this page

| Word | Meaning |
|---|---|
| Harness | the instructions, tools, hooks and checks around a model |
| Hook | a program the harness runs by itself at a set moment |
| Skill | a saved set of instructions an agent loads for one kind of task |
| Trace | the record of what an agent did in one run |
| Evaluator | the tasks and checks that score a change |
| Regression | something that worked before and fails now |
| Held-out tasks | tasks kept away from whatever proposes the changes |
| Lineage | the record of which version came from which |
| Out-of-distribution | tasks unlike the ones a system was tuned on |
| Pull request | a proposed change to shared files, waiting for review |

Read more: [The improvement loop]({{ '/sections/17-building-a-harness/reflexivity-loop.html' | relative_url }}), [Building your own harness]({{ '/sections/17-building-a-harness/' | relative_url }}).

## Why it matters

A loop that improves your own harness can mislead you in three ways.

| On your own harness | Why it matters | The fix on this page |
|---|---|---|
| The evaluator | If the agent can change the evaluator, it can make any change look good. | [Protect the evaluator](#for-a-personal-harness-protect-the-evaluator) |
| The sample | With one person's work the task set is small and scores are noisy, so a change that moves the score by 3 points is inside the noise. | [Your sample is small](#your-sample-is-small) |
| The approval | The reports agree that the system should not approve its own change. | [Keep the person on promotion](#for-a-personal-harness-keep-the-person-on-promotion), the step that makes a change the new default |

Read more: [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }}), [Self-improving systems]({{ '/sections/20-loop-engineering/self-improving-systems.html' | relative_url }}).

## What this page covers

The improvement loop is a manual practice that agents gradually take over, and through 2026 researchers and vendors tried to automate it end to end.

1. What that work found.
2. The evidence it adds for putting fixes into checks and workflows.
3. What it means for a personal harness.

The systems themselves, with their measured results, are on the talk page linked below.

Read more: [The self-improving harness]({{ '/sections/20-loop-engineering/self-improving-harness.html' | relative_url }}), [Harness Engineering for Self-Improvement](https://lilianweng.github.io/posts/2026-07-04-harness/) (Lilian Weng, 2026).

## The common shape

Across the papers and production reports, the recurring architecture is an outer loop that keeps evidence at every step.

![Sequence diagram of one round of a self-improving harness loop. A proposer agent mines one weakness from traces and makes one small edit to a candidate harness; a protected evaluator runs the tasks and regressions, discards a candidate that regresses, and passes a clean one with its score and diff to a person, who approves it and records the lineage, which becomes the new baseline.]({{ '/assets/images/17-building-a-harness/optimizer-round-sequence.svg' | relative_url }}){: style="width:100%;max-width:44rem"}

*One round of the common outer loop, with the evaluator and the approval outside what the proposer may edit. A diff is the list of lines a change adds and removes. Diagram made with archify.*

Read more: [Self-improving systems]({{ '/sections/20-loop-engineering/self-improving-systems.html' | relative_url }}).

## What each step protects against

| Step | What it protects against |
|---|---|
| Capture traces | Fixing from memory instead of from what happened |
| Mine one bounded weakness | Large rewrites that change many things at once |
| Small candidate edit | Changes too big to review or attribute |
| Protected task set | The loop "improving" by changing the test |
| Independent authority | The system approving its own change |
| Lineage and rollback | Being unable to undo a change that looked good |

Read more: [Anatomy of an eval-driven loop]({{ '/sections/20-loop-engineering/anatomy-of-an-eval-loop.html' | relative_url }}), [The ratchet]({{ '/sections/20-loop-engineering/the-ratchet.html' | relative_url }}).

## Representative work

| Work | What it does |
|---|---|
| Karpathy's autoresearch | a small design pattern for one optimisation task, with a protected evaluator |
| Self-Harness | mines failures from traces, proposes edits to the harness, and validates each edit against regressions before keeping it |
| HarnessOpt-Bench | measures how well models do at harness optimisation itself, with a trusted, held-out evaluation that the optimiser never sees |
| OpenAI, self-improving agents with Codex | a production domain where reviewer feedback becomes documentation, then tooling |

Self-Harness and HarnessOpt-Bench both put the evaluation protocol at the centre of the method.

<details markdown="1">
<summary>autoresearch: the five rules, and what carries over</summary>

| Part | Rule |
|---|---|
| What the agent may edit | One file |
| The evaluator | Protected; the agent cannot change it |
| Budget and metric | Fixed before the run |
| Keep or discard | Decided from repeated trials |
| Setup | Confirmed by a person before the loop starts |

The separation between what the agent may edit and what judges it carries over directly to a personal harness: the agent edits the hook or the skill, and the task set and its checks stay out of its reach.

</details>

<details markdown="1">
<summary>OpenAI's progression, mapped onto the layers of a harness</summary>

OpenAI described building self-improving agents with Codex for a production domain. The progression it reports maps onto the [layers of a harness]({{ '/sections/17-building-a-harness/' | relative_url }}#11-the-four-layers):

1. Feedback from reviewers becomes documentation the agent reads (layer 1).
2. Rules that need enforcement become tooling (layers 2 to 4).
3. Agents carry out both steps, with people reviewing the result.

</details>

Read more: [The self-improving harness]({{ '/sections/20-loop-engineering/self-improving-harness.html' | relative_url }}), [Case studies]({{ '/sections/20-loop-engineering/case-studies.html' | relative_url }}).

## The counter-result: compare with running the model more

One study found that automatic harness changes did no better than simply running the model more, so compare an automatic loop against that baseline before trusting it.

| Arm | Model | Harness | Budget |
|---|---|---|---|
| Automatic loop | Same | Changed by the loop | Fixed |
| Baseline | Same | Unchanged | Same budget, spent on more runs |

If the two arms score the same, keep the simpler baseline.

Read more: [Rethinking the Evaluation of Harness Evolution for Agents](https://arxiv.org/abs/2607.12227), [The self-improving harness: honest limits]({{ '/sections/20-loop-engineering/self-improving-harness.html' | relative_url }}).

## Evidence for enforcing over instructing

Three 2026 studies measured what the four layers assume: instructions alone hold less well than checks, and hold worse as they multiply and as a session goes on.

| Study | What was compared | Headline number |
|---|---|---|
| TRACE | corrections kept in memory, against corrections turned into checks | with memory alone, more than half of the preference checks still failed |
| Instruction Stacking Collapse | one instruction, against twenty | at twenty, the best of three models followed about 6 in 10 |
| Instruction adherence in configuration files | early steps of a session, against later ones | the odds of compliance fell about 5.6% with each step |

<details markdown="1">
<summary>The figures behind each line</summary>

| Study | What it found | One number |
|---|---|---|
| TRACE | corrections compiled into runtime checks held; corrections kept in memory did not | 57.5% of checks still violated with memory alone |
| Instruction Stacking Collapse | each instruction is followed less often as instructions multiply | follow rate about 0.96 at one instruction, 0.201 to 0.604 at twenty |
| Instruction adherence in configuration files | compliance decays as a session goes on | about 5.6% lower odds of compliance per step |

</details>

<details markdown="1">
<summary>The wording of each finding, in the papers' own words</summary>

| Study | What it measured | Finding |
|---|---|---|
| TRACE (compiling user corrections into runtime enforcement) | Corrections kept in memory, against corrections compiled into runtime checks | Memory alone: "Mem0 memory still leaves 57.5% of applicable preference checks violated." Compiled checks: "TRACE reduces held-out preference violation from 100.0% to 37.6% on in-distribution tasks and from 100.0% to 2.0% on out-of-distribution tasks." |
| Instruction Stacking Collapse | Follow rate as the number of instructions grows | "Follow rate falls from ∼0.96 at one instruction to 0.604 (Sonnet), 0.433 (Gemini), and 0.201 (GPT-5-mini) at twenty." |
| Instruction adherence in coding agent configuration files | 1,650 Claude Code sessions, varying file size, structure and conflicts | No detectable effect of file structure, but compliance decays within a session: "approximately 5.6% lower odds of compliance per step" |
| Evaluating AGENTS.md | Task success with and without repository context files | Context files "do not generally improve task success rates, while increasing inference cost by over 20% on average" |
| Probe-and-refine tuning of repository guidance | How the context file is produced | A file tuned against real probes reached "33.0% mean resolve rate vs. 28.3% for the static knowledge base used to initialize it and 25.5% for an unguided baseline" |

</details>

<details markdown="1">
<summary>Caveats</summary>

- TRACE used a simulated user and 19 hand-curated held-out tasks.
- The configuration-file study found no effect of file size itself; its decay finding is about steps within a session.
- The follow-rate figures come from a benchmark of stacked instructions and vary widely by model.
- I took these figures from my own research survey (sources accessed 2026-09-08) and have not re-read the papers for this page.

</details>

Read more: [Building your own harness: the four layers]({{ '/sections/17-building-a-harness/' | relative_url }}#11-the-four-layers), [Complexity creep]({{ '/sections/17-building-a-harness/complexity-creep.html' | relative_url }}).

## Evidence on context files

Two more 2026 studies measured the files of standing instructions that a coding agent reads.

| Study | What it found | One number |
|---|---|---|
| Evaluating AGENTS.md | context files gave no general gain in task success | over 20% more inference cost, the cost of running the model, on average |
| Probe-and-refine tuning | a context file tuned against real probes beat a static one | 33.0% mean resolve rate against 28.3% |

The full wording, with the unguided baseline at 25.5%, is in the block under [Evidence for enforcing over instructing](#evidence-for-enforcing-over-instructing).

Read more: [Context files]({{ '/sections/04-context-files/' | relative_url }}), [Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?](https://arxiv.org/abs/2602.11988).

## What the evidence supports

1. Turn corrections into checks where a program can detect the failure. TRACE's out-of-distribution result is the strongest case, with its caveats.
2. Keep the number of standing instructions small. The follow-rate drop is per instruction, so every added rule lowers the odds for the others.
3. Expect instructions to fade over a long session. A check runs at the same strength at step 200 as at step 1.
4. Write context files from evidence. The probe-and-refine result favours lines tested against real tasks over a static list.

Read more: [Hooks, scripts and linters]({{ '/sections/06-hooks-scripts-and-linters/' | relative_url }}), [Context files]({{ '/sections/04-context-files/' | relative_url }}).

## For a personal harness: protect the evaluator

- Keep the task set and the scoring script outside what the loop may edit. In a repository, a separate directory with its own review rule works.
- Review changes to the evaluator separately from changes to the harness.
- Watch for a loop that improves the score by narrowing what the checks look at.

Read more: [Test tampering and oracle integrity]({{ '/sections/12-testing/oracle-integrity.html' | relative_url }}), [Negative controls and ablations]({{ '/sections/24-evaluations/controls-and-ablations.html' | relative_url }}).

## For a personal harness: your sample is small {#your-sample-is-small}

| Tasks in the set | How far off the score can be, 95 times in 100, at an 80% pass rate |
|---|---|
| 20 | about 17 points |
| 50 | about 11 points |
| 100 | about 8 points |

Promote changes on deterministic checks, which give the same answer every time, and on budgets (did the hook block the bad action, did the run stay under its time limit), and keep a person for questions of taste.

<details markdown="1">
<summary>How the table was computed</summary>

The 95% half-width is how far the true rate could sit either side of the measured one, 95 times in 100. For a pass rate p over n tasks, the normal approximation gives 1.96 times the square root of p(1 - p)/n.

- For p = 0.8: n = 20 gives 0.175, n = 50 gives 0.111, n = 100 gives 0.078.
- At 100 tasks with a pass rate near 80 percent, the 95 percent confidence interval is roughly plus or minus 8 percentage points.
- A Wilson interval, another standard formula for the range around a measured rate, gives similar values at these sizes.

</details>

Read more: [pass@k and pass^k]({{ '/sections/16-logging-and-evaluation/pass-at-k.html' | relative_url }}), [Repeated runs]({{ '/sections/24-evaluations/repeated-runs.html' | relative_url }}).

## For a personal harness: keep the person on promotion

1. An agent drafts the fix.
2. The same or another agent writes the test for it.
3. An agent opens the pull request with the test output.
4. You review and merge it.

Read more: [Human gates, decisions and alignment]({{ '/sections/14-human-gates/' | relative_url }}), [Code review]({{ '/sections/13-code-review/' | relative_url }}).

## In a chat app and in a coding agent

The same rules apply when the "harness" is only the project instructions in a chat app.

| Rule from the research | In Claude Desktop, claude.ai or Copilot Chat | In a coding agent |
|---|---|---|
| Fix from what happened | keep the chat where it went wrong, and edit the instructions from it | mine the fix from the run's trace |
| One small edit | change one line of the project instructions | one hook, rule or skill per change |
| Protected evaluator | keep your test prompts and checklist where the model cannot read them | a task set and scoring script the loop cannot edit |
| Independent authority | you decide whether the edit stays | you review and merge the pull request |
| Rollback | keep the previous instructions in a dated note | revert the commit, the saved snapshot of the change |

Read more: [Harness habits in a chat app]({{ '/sections/19-chat-and-desktop-clients/harness-habits-in-a-chat-app.html' | relative_url }}), [Start here: loops without a custom harness]({{ '/sections/20-loop-engineering/beginner-on-ramp.html' | relative_url }}).

## What goes wrong

| What goes wrong | How it shows up | Do this instead |
|---|---|---|
| The loop can edit its evaluator | the score rises because the checks look at less | keep the task set and scoring script out of its reach |
| A large rewrite | nobody can tell which part helped | one bounded weakness, one small edit |
| The system approves its own change | a change that looked good cannot be questioned | a person reviews and merges |
| A 3-point gain is kept | the gain is inside the noise of a small set | promote on deterministic checks and budgets |
| Corrections pile up as instructions | follow rate falls as they multiply | turn corrections into checks |
| An automatic loop is trusted unmeasured | it may do no better than running the model more | compare it with the same budget spent on more runs |

Read more: [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }}), [The self-improving harness]({{ '/sections/20-loop-engineering/self-improving-harness.html' | relative_url }}).

## Try it

{: .new-title }
> Try this Monday
>
> 1. Pick one correction you have typed more than once in Claude Desktop, claude.ai or Copilot Chat.
> 2. Add it as one line of your project or custom instructions, and write one yes-or-no check for it.
> 3. Run five of your usual prompts before and after. Keep the line only if the check passes more often and nothing else got worse.

## Next

- [The self-improving harness]({{ '/sections/20-loop-engineering/self-improving-harness.html' | relative_url }}): the systems, their measured gains and their limits.
- [The improvement loop]({{ '/sections/17-building-a-harness/reflexivity-loop.html' | relative_url }}): the manual practice this research automates.
- [Evaluating a harness change]({{ '/sections/16-logging-and-evaluation/evaluating-changes.html' | relative_url }}): how to measure one change.

## Sources

These were gathered by my own research survey in 2026-09 and are not yet verified against the primary sources for this page, except where marked.

- [Karpathy, autoresearch](https://github.com/karpathy/autoresearch), not yet verified against the primary source.
- [Self-Harness: Harnesses That Improve Themselves](https://arxiv.org/abs/2606.09498), not yet verified against the primary source.
- [HarnessOpt-Bench: Evaluating LLMs at Harness Optimization](https://arxiv.org/abs/2608.06301), not yet verified against the primary source.
- [OpenAI, Building self-improving tax agents with Codex](https://openai.com/index/building-self-improving-tax-agents-with-codex/), not yet verified against the primary source.
- Automatic harness changes doing no better than running the model more: [Rethinking the Evaluation of Harness Evolution for Agents](https://arxiv.org/abs/2607.12227), verified 2026-11-09.
- TRACE, [Getting Better at Working With You: Compiling User Corrections into Runtime Enforcement for Coding Agents](https://arxiv.org/abs/2606.13174), not yet verified against the primary source.
- [Instruction Stacking Collapse](https://arxiv.org/html/2608.02639), not yet verified against the primary source.
- [Instruction Adherence in Coding Agent Configuration Files](https://arxiv.org/abs/2605.10039), not yet verified against the primary source.
- [Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?](https://arxiv.org/abs/2602.11988), not yet verified against the primary source.
- [Probe-and-Refine Tuning of Repository Guidance for Coding Agents](https://arxiv.org/abs/2606.20512), not yet verified against the primary source.
- Lilian Weng, [Harness Engineering for Self-Improvement](https://lilianweng.github.io/posts/2026-07-04-harness/), Lil'Log, 2026-07-04, linked as further reading.
- The chat-app comparison, the table of what goes wrong and the sample-size chart are this site's own.

{% include page_nav.html %}
