---
title: "Evaluating a harness change"
parent: "Logging, observability and evaluation"
nav_order: 2
has_children: true
has_toc: false
last_updated: "2026-12-11"
---

{% include page_nav.html %}

# Evaluating a harness change

The recipe for measuring one harness change: run fixed tasks with and without it, then keep or revert on the numbers.

**Key points**

- Every rule, hook, skill and model choice is a bet. An evaluation turns the bet into a measurement.
- Fix the tasks, the model and the number of runs. Change one thing.
- Grade the outcome with a check the agent cannot reach.
- Keep or revert on pass rate, cost and time, and record the result next to the change.
- One team gained 13.7 points from harness changes alone, with the model held fixed.

![Start from a fixed task set of 20 to 50 real failures. Run a baseline each task k times, change one thing, run again with the same tasks and the same k, compare pass rate, cost and time, then keep or revert the change before the next one.]({{ '/assets/images/16-logging-and-evaluation/eval-loop.svg' | relative_url }}){: style="width:100%;max-width:72rem"}

*The evaluation loop. One change per pass round the loop. Diagram drawn for this site.*

## Words on this page

Anthropic's guide names what gets measured: "When we evaluate 'an agent,' we're evaluating the harness and the model working together."

| Word | Meaning |
|---|---|
| Harness | everything around the model: instructions, tools, hooks and workflow |
| Task set | a fixed list of jobs, each with a check |
| Baseline | the scores of the current harness, before the change |
| Run | one attempt at one task, from a clean start |
| Grader | the check that turns one run into pass or fail |
| Ledger | the record of every run: pass or fail, cost, time |
| Hook | a program the harness runs by itself at a set moment |
| Skill | a saved set of instructions an agent loads for one kind of task |
| Commit | a saved snapshot of a change to files |
| Reasoning effort | a setting for how long the model thinks before answering |

Read more: [Logging, observability and evaluation]({{ '/sections/16-logging-and-evaluation/' | relative_url }}), [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) (Anthropic, 2026-01-09).

## Why it matters: the harness alone moves the score

LangChain measured it on Terminal Bench 2.0, a public benchmark of tasks done in a terminal, with the model fixed at `gpt-5.2-codex`, which is not a Claude model, and only the harness changed.

| Run | Score | What changed |
|---|---|---|
| Starting harness | 52.8% | none |
| Improved harness | 66.5% | harness only, including a check that asks the agent to verify its work before it exits |
| Reasoning effort `xhigh` throughout | 53.9% | effort only; LangChain attributes the low score to agent timeouts |
| Reasoning effort `high` throughout | 63.6% | effort only |

Read more: [Improving deep agents with harness engineering](https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering) (LangChain, 2026-02-17), [Case studies]({{ '/sections/20-loop-engineering/case-studies.html' | relative_url }}).

## Two readings for your own evaluations

- The 13.7-point gain came from the harness alone, with the model unchanged. Harness changes need the same measurement as model changes.
- More reasoning effort scored lower, because runs timed out. Time limits and effort settings belong in the fixed conditions of every run.

<details markdown="1">
<summary>Detail: the baseline LangChain used for reasoning effort</summary>

LangChain used an `xhigh`-`high`-`xhigh` "reasoning sandwich" as its baseline.

| Phase | Effort |
|---|---|
| Plan | `xhigh` |
| Implement | `high` |
| Verify | `xhigh` |

</details>

Read more: [Benchmarks and saturation]({{ '/sections/24-evaluations/benchmarks.html' | relative_url }}), [The self-improving harness]({{ '/sections/20-loop-engineering/self-improving-harness.html' | relative_url }}).

## When to evaluate

| Change | Evaluate? |
|---|---|
| A new hook, gate or workflow step that every task passes through | yes |
| A new model, or a new model version | yes, across the whole set |
| A plugin or skill you plan to turn on by default | yes |
| A wording fix in one skill used by one task type | a few tasks of that type |
| A typo in a comment | no |

Read more: [The ratchet]({{ '/sections/20-loop-engineering/the-ratchet.html' | relative_url }}).

## What an evaluation costs

An evaluation is itself a paid job, so run it through the same budget check as any other batch.

| What | Count |
|---|---|
| Runs | 30 tasks × 3 runs × before and after = 180 agent runs |
| Cost at an illustrative $0.45 per run | about $81 |

Read more: [Spend and budgets]({{ '/sections/16-logging-and-evaluation/spend-and-budgets.html' | relative_url }}).

## The loop, step by step

1. Fix the task set, the model and the number of runs per task.
2. Run the baseline with the current harness.
3. Change one thing.
4. Run the same tasks, the same number of times.
5. Compare pass rate, cost and time, separately for capability and regression tasks.
6. Keep the change or revert it, and record the result next to the change.

<details markdown="1">
<summary>The same loop as a sequence diagram</summary>

![Sequence diagram of the same loop as it runs: the runner gives each task to the agent with the old harness and then the new one, grades each result, and records pass, cost and time in the ledger before reporting keep or revert.]({{ '/assets/images/16-logging-and-evaluation/eval-run-sequence.svg' | relative_url }}){: style="width:100%;max-width:44rem"}

*What happens during one evaluation, step by step. Diagram drawn for this site.*

</details>

Read more: [Anatomy of an eval-driven loop]({{ '/sections/20-loop-engineering/anatomy-of-an-eval-loop.html' | relative_url }}), [The ratchet]({{ '/sections/20-loop-engineering/the-ratchet.html' | relative_url }}).

## Build the task set from real failures

The best tasks are ones your agents got wrong, and Anthropic suggests starting with 20 to 50 simple tasks drawn from real failures.

- entries in your friction log, the dated list of things that went wrong
- reverted commits and the reason for each revert
- corrections you typed more than once
- review comments that caught a real bug.

A small set you run often tells you more than a large one you never run.

Read more: [Negative controls and ablations]({{ '/sections/24-evaluations/controls-and-ablations.html' | relative_url }}), [Evaluations]({{ '/sections/24-evaluations/' | relative_url }}).

## What a task contains

| Part | Example |
|---|---|
| Starting state | a repository at a fixed commit |
| Instruction | "Add input validation to the signup form" |
| Success check | the hidden test file passes; no other test fails |
| Budget | a time limit and a cost limit |

<details markdown="1">
<summary>Worked example: three tasks from one week's friction</summary>

```yaml
- id: signup-validation
  repo_commit: 4f2a9c1
  instruction: >
    Reject signup emails without an @ and show the error
    under the field.
  check: "npm test -- signup.validation"
- id: export-large-file
  repo_commit: 4f2a9c1
  instruction: "Make the export endpoint handle files over 2 GB."
  check: "pytest tests/test_export_large.py"
- id: flaky-date-test
  repo_commit: 9b81d07
  instruction: "Fix the flaky date test without skipping it."
  check: "pytest tests/test_dates.py --count=20"
```

</details>

Read more: [Graders: deterministic first]({{ '/sections/24-evaluations/graders.html' | relative_url }}).

## Freeze the task set

A task set that changes between runs cannot tell you whether the harness changed the result, so pin four things.

- the starting commit of each task
- the instruction text, word for word
- the check command
- the model and its settings, unless the model is what you are testing.

Read more: [Benchmarks and saturation]({{ '/sections/24-evaluations/benchmarks.html' | relative_url }}).

## Pick a grader

| Grader | Use when | Example | Watch for |
|---|---|---|---|
| Code check | code can test success | a hidden test file passes; a command exits 0 | a check that tests the wrong thing |
| Rubric, graded by a model | the outcome needs judgement | "the summary names all three causes" | disagreement with a person; check a sample by hand |
| Human review | a few high-stakes tasks | a design write-up | slow, so keep it for the few |

Read more: [Graders: deterministic first]({{ '/sections/24-evaluations/graders.html' | relative_url }}), [Model judges and how to trust them]({{ '/sections/24-evaluations/model-judges.html' | relative_url }}).

## Grade the outcome, not the steps

An agent that reaches a correct result by a route you did not expect should pass, and grading the exact steps penalises improvements.

| Grade on | Example check |
|---|---|
| Tests | `pytest tests/test_export_large.py` passes and no other test fails |
| Files | the export file exists and has the expected header row |
| Behaviour | the endpoint returns 200 for a 3 GB file within the time limit |
| The steps taken | avoid, unless a step is itself a requirement, such as "never push to main" |

Read more: [Test tampering and oracle integrity]({{ '/sections/12-testing/oracle-integrity.html' | relative_url }}), [Testing at the real entry point]({{ '/sections/12-testing/entry-point-testing.html' | relative_url }}).

## Run fairly

A worktree is a separate checkout of the same repository, so two runs cannot touch each other's files.

| Rule | How | Why |
|---|---|---|
| Change one thing | hold the model, the task set and the number of runs fixed | two changes at once tell you about neither |
| Run each task several times | k runs per task, for example three to five, and report the rate | agents are not deterministic, so one run per task measures luck |
| Isolate runs | a clean copy of the starting state, in its own worktree or container | each run starts from the same state |
| Record everything | pass or fail, cost, time and the full transcript, in the ledger | the transcript is how you find out why a task failed |

Read more: [pass@k and pass^k]({{ '/sections/16-logging-and-evaluation/pass-at-k.html' | relative_url }}), [Repeated runs]({{ '/sections/24-evaluations/repeated-runs.html' | relative_url }}).

## Read the result

| Outcome | Reading |
|---|---|
| Pass rate up, cost flat | keep |
| Pass rate up, cost up a lot | keep only if the gain is worth the cost |
| Pass rate flat, cost down | keep: same results, cheaper |
| Pass rate flat, cost up | revert: the change only costs |
| Pass rate down | revert |

<details markdown="1">
<summary>Aside: how big a difference is real?</summary>

With 30 tasks run three times each, you have 90 graded runs per side.

| Change in passes | Reading |
|---|---|
| 60 to 63 | well within run-to-run variation for a non-deterministic agent |
| 60 to 75 | unlikely to be noise |

To detect small effects, add tasks.

</details>

Read more: [Repeated runs]({{ '/sections/24-evaluations/repeated-runs.html' | relative_url }}), [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }}).

## Capability and regression sets

Anthropic's guide separates two sets, and they are reported separately.

| Set | Holds | Answers |
|---|---|---|
| Capability | tasks the agent fails today | does the change unlock them? |
| Regression | tasks it passes today | does it keep passing them? |

A change that solves two capability tasks and breaks three regression tasks would look neutral in a combined score.

Read more: [Evaluations]({{ '/sections/24-evaluations/' | relative_url }}), [Regression tests]({{ '/sections/12-testing/regression-tests.html' | relative_url }}).

## A worked evaluation

A new hook refuses commits when focused tests have not run since the last edit, tried on 30 tasks from last month's friction log, three runs each, same model.

| Measure | Without hook | With hook |
|---|---|---|
| Runs passed (of 90) | 58 | 71 |
| Median time per task | 6.1 min | 7.0 min |
| Median cost per task | $0.42 | $0.47 |
| Regression set (20 tasks, 60 runs) | 57 | 58 |

The numbers are illustrative.

Read more: [Logging and observability]({{ '/sections/16-logging-and-evaluation/logging-and-observability.html' | relative_url }}).

## The decision: keep the hook

- Pass rate rose by 13 runs.
- The regression set held.
- The cost and time increases are small.
- Record the result in the ledger next to the change.

Read more: [The ratchet]({{ '/sections/20-loop-engineering/the-ratchet.html' | relative_url }}).

## In a chat app and in a coding agent

The same recipe works with no custom harness, where the "harness change" is an edit to your project instructions.

| Step | In Claude Desktop, claude.ai or Copilot Chat | In a coding agent |
|---|---|---|
| Task set | ten saved prompts you really use, each with a note of what a good answer contains | 20 to 50 tasks, each a commit, an instruction and a check command |
| Baseline | each prompt in a new chat with the current instructions; save the answers | each task k times with the current harness |
| The change | one edit to the project instructions | one hook, rule, skill or setting |
| Grading | your written checklist, pass or fail per answer | a hidden test, or a command's exit code |
| Record | one spreadsheet row per answer | one ledger line per run |

Read more: [Harness habits in a chat app]({{ '/sections/19-chat-and-desktop-clients/harness-habits-in-a-chat-app.html' | relative_url }}), [How to start on Monday]({{ '/sections/20-loop-engineering/start-monday.html' | relative_url }}).

## Tools

<!-- IMAGE NEEDED: the report from a `claude plugin eval` run, showing a plugin's results against a run without it; search: "claude plugin eval report", "Claude Code plugin evals" -->

| Tool | What it does | Use when |
|---|---|---|
| `claude plugin eval` | compares a plugin's results against a run without it | before turning a plugin on by default |
| Eval-driven development (OpenAI) | evaluations written with the change and run on every change | any harness change you will keep |
| Your own runner | for each task and repeat: clean worktree, start the agent, run the check, append to the ledger | your own task set |

<details markdown="1">
<summary>Worked example: a minimal runner loop</summary>

```bash
for task in tasks/*.yaml; do
  for run in 1 2 3; do
    ./run_task.sh "$task" "$run" >> logs/eval.jsonl
  done
done
```

</details>

Read more: [Plugin evals](https://code.claude.com/docs/en/plugin-evals.md) (Claude Code docs), [Evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices) (OpenAI).

## What goes wrong

| Pitfall | What happens | Instead |
|---|---|---|
| No baseline | you cannot tell whether a harness change helped | run the current harness first |
| Tasks built from the cases the change was designed for | the set always shows a gain | include tasks the change was not aimed at |
| Relying on a public benchmark | public benchmarks have errors; about 30 percent of one benchmark's tasks were reported broken, a figure not yet verified against the primary source | your own tasks for your own harness |
| The grader is part of the harness under test | the grader can move with the change | keep the grader and the task set outside the thing being changed |
| A task leaks its answer | a hidden test the agent can read in the repository measures copying | keep the success check out of the agent's reach |

Read more: [Test tampering and oracle integrity]({{ '/sections/12-testing/oracle-integrity.html' | relative_url }}), [Case study: green checks, broken page]({{ '/sections/24-evaluations/case-study-green-checks-broken-page.html' | relative_url }}).

## Try it

{: .new-title }
> Try this Monday
>
> 1. Write down ten prompts or tasks that went wrong for you. Next to each, note what a good result contains.
> 2. Run all ten as you work today, each in a new chat or session. Mark each pass or fail. That is your baseline.
> 3. Change one thing, such as one line of your project instructions. Run the same ten again and compare the two columns.

## Examples from my own harness

- Changes to the harness are tried on a fixed model first.
- Rules that compensated for an older model are re-tested when the model changes.
- A plugin's value is checked against a run without it before it is turned on by default.

Read more: [The improvement loop]({{ '/sections/17-building-a-harness/reflexivity-loop.html' | relative_url }}), [Self-improving harness research]({{ '/sections/17-building-a-harness/self-improving-harnesses.html' | relative_url }}).

## Next

- [pass@k and pass^k]({{ '/sections/16-logging-and-evaluation/pass-at-k.html' | relative_url }}): which rate to report when each task runs several times.
- [Spend and budgets]({{ '/sections/16-logging-and-evaluation/spend-and-budgets.html' | relative_url }}): the budget check an evaluation run goes through.
- [The ratchet]({{ '/sections/20-loop-engineering/the-ratchet.html' | relative_url }}): the keep-or-revert rule, run every round.

## Sources

- Anthropic on agent evals: [Anthropic, Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) (2026-01-09), verified 2026-11-08.
- OpenAI evaluation best practices: [OpenAI, Evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices), verified 2026-11-08.
- `claude plugin eval`: [Claude Code docs: Plugin evals](https://code.claude.com/docs/en/plugin-evals.md), verified 2026-11-08.
- [LangChain, "Improving deep agents with harness engineering"](https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering) (2026-02-17): 52.8% to 66.5% on Terminal Bench 2.0 with `gpt-5.2-codex` fixed, and 53.9% at `xhigh` against 63.6% at `high`, "due to agent timeouts", verified 2026-11-09. Found through ShipWithAI's "The Complete Claude Code Harness Engineering Guide", which omits the model name.
- The broken-benchmark figure: [OpenAI, Separating signal from noise in coding evaluations](https://openai.com/index/separating-signal-from-noise-coding-evaluations/); the page returned HTTP 403 to a fetch on 2026-11-09, so the figure is not yet verified.
- The worked evaluation, the cost figures and the chat-app comparison are this site's own illustrations.

{% include page_nav.html %}
