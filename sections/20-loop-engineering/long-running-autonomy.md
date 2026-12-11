---
title: "Long-running autonomy with a person in the loop"
parent: "Loop Engineering"
nav_order: 7
last_updated: "2026-12-11"
---

{% include page_nav.html %}

# Long-running autonomy with a person in the loop

A loop can run for hours or days only if its goal, its budget, its memory and its review times are fixed before it starts.

**Key points**

- A long run is many short sessions joined by files, with a check deciding when it may stop.
- Fix four things first: a goal check, a budget, state in files and a review schedule.
- More harness buys quality and costs more. One build went from $9 to $200.
- The check decides what gets built, so a person still reads outputs on a schedule.

![A row of twelve rounds over time. Each round is one small change. A legend shows a teal dot for a round that was kept and a grey dot for a round that was reverted. Two dashed lines mark where a person reviews, on a schedule and not every step. Three notes name what holds the run together: a goal check, a progress file, and a budget with a stop rule.]({{ '/assets/images/20-loop-engineering/long-runs.svg' | relative_url }}){: style="width:100%;max-width:56rem"}

*A long run: small saved rounds, teal when kept and grey when reverted, with a person reviewing at the dashed lines. Diagram drawn for this site.*

## Words on this page

| Word | Meaning |
|---|---|
| Harness | everything around the model: instructions, tools, checks and settings |
| Session | one continuous conversation with an agent |
| Context window | the text a model can see at one time |
| Planner, generator, evaluator | three agents: one plans, one builds, one judges the result |
| Grader | a check that turns an output into pass or fail |
| Eval | a repeatable test that scores an output |
| Verifier | the program that checks whether a task was done |
| Held-out score | the score on cases the loop never tunes on |
| Pull request | a proposed change to shared files, waiting for review |

Read more: [Sessions and state]({{ '/sections/01-agentic-ai-fundamentals/sessions-and-state.html' | relative_url }}) · [What is a harness?]({{ '/sections/02-what-is-a-harness/' | relative_url }})

## What a long run is

| | One chat | A long run |
|---|---|---|
| Stops when | the model decides it has answered | a check passes, a budget runs out, or a person stops it |
| Memory | the conversation | files that the next session reads first |
| Who checks the work | you, at the end | a check every round, and you on a schedule |
| Length | minutes | hours to days, across many sessions |

Read more: [Sessions and state]({{ '/sections/01-agentic-ai-fundamentals/sessions-and-state.html' | relative_url }})

## Four things to fix before the run starts

1. A goal that a check can confirm.
2. A budget, with a stop rule.
3. State kept in files, outside the conversation.
4. The times a person reviews.

Read more: [Goals and loops]({{ '/sections/10-orchestration/goals-and-loops.html' | relative_url }})

## Why it matters: what long runs build, and what they cost

![Two horizontal bars on one cost scale, for the same prompt. One agent working alone cost 9 dollars and took 20 minutes. A harness with a planner, a generator and a separate evaluator cost 200 dollars and took 6 hours.]({{ '/assets/images/20-loop-engineering/harness-cost.svg' | relative_url }}){: style="width:100%;max-width:56rem"}

*The orange bar is the full harness. Numbers from Anthropic, "Harness design for long-running application development", 2026-03-24. Chart drawn for this page.*

<details markdown="1">
<summary>Worked example: is the bigger harness worth it?</summary>

| | One agent alone | Planner, generator, evaluator | Ratio |
|---|---|---|---|
| Cost | $9 | $200 | about 22 times |
| Time | 20 minutes | 6 hours | 18 times |

- These are one team's numbers for one prompt, so read them as a shape and not as a price list.
- Start with the cheap run and read its output. Add a harness part only where that output fails.
- The same post reports that parts of the harness were removed as models improved, with each part tested one at a time to see if it still mattered.

</details>

Read more: [Harness design for long-running application development](https://www.anthropic.com/research/harness-design-long-running-apps) (Anthropic, 2026-03-24)

## Four published long runs, one row each

| Run | What it did | The numbers | Date |
|---|---|---|---|
| Anthropic, harness design | one prompt, built by one agent alone and by a planner, generator and evaluator | $9 and 20 minutes alone; $200 and 6 hours with the harness | 2026-03-24 |
| Anthropic, C compiler | sixteen parallel agents built a 100,000-line C compiler | about $20,000, nearly 2,000 sessions | 2026-02-05 |
| Anthropic, long-running agents | a feature list starts as all failing; the agent may change only the pass field | over 200 items on the list | 2025-11-26 |
| OpenAI, harness engineering | a team shipped a product with no hand-written code | about one million lines in five months, about 1,500 merged pull requests | 2026-02-11 |

Read more: [Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents) (Anthropic, 2025-11-26) · [Harness engineering: leveraging Codex in an agent-first world](https://openai.com/index/harness-engineering/) (OpenAI, 2026-02-11)

## The lesson from those runs: the check decides what gets built

- The compiler write-up's lesson: the verifier decides what an unattended loop builds, and a weak one yields the wrong product.
- From the harness design post: "Separating the agent doing the work from the agent judging it proves to be a strong lever to address this issue."

Read more: [Building a C compiler with a team of parallel Claudes](https://www.anthropic.com/research/building-c-compiler) (Anthropic, 2026-02-05) · [Graders: deterministic first]({{ '/sections/24-evaluations/graders.html' | relative_url }})

## What a "time horizon" number does and does not tell you

A time horizon says how hard a task a model can finish; how long your loop runs unattended depends on this page's four things, most of all the check.

| Question | Answer, from METR's time-horizons page (updated 2026-09-08) |
|---|---|
| What it measures | the length of task, in human expert time, that a model completes half the time |
| What it does not measure | how long the model works |
| The tasks | mostly software, machine learning and security; self-contained, with automatic scoring |
| The page's example | GPT-5 at about 2 hours 17 minutes |
| Its ceiling | "Measurements above 16 hrs are unreliable with our current task suite." |
| Its status | "This page is no longer actively updated." It gives no doubling time. |

Read more: [Task-Completion Time Horizons of Frontier AI Models](https://metr.org/time-horizons/) (METR, updated 2026-09-08) · [Benchmarks]({{ '/sections/24-evaluations/benchmarks.html' | relative_url }})

## How it works, part 1: a goal a check can confirm

"Improve the docs" never ends; "every page passes the link check, or 12 rounds have run" ends, and a script can confirm it.

| Mechanism in Claude Code | Keeps working until | Good for |
|---|---|---|
| `/goal` | a separate evaluator judges the stated condition met, or a turn limit | a climb toward a target, such as "38 of 40 cases pass" |
| A Stop hook | a script you wrote says the work is acceptable | an enforced rule, such as "the tests pass" |
| `/loop` or a scheduled task | the schedule ends | a recurring run, such as a nightly eval |

<details markdown="1">
<summary>Example: a goal for a climb</summary>

```text
/goal The eval in evals/run.sh reports at least 38 of 40 development cases
passing, with no previously reliable case failing, and the round table in
evals/rounds.md is up to date; or stop after 12 rounds, or after 3 rounds in
a row with no kept change, and report the cases that still fail.
```

The goal names the check, the target, two stop rules and what to report. The text is illustrative.

</details>

Read more: [Goals and loops]({{ '/sections/10-orchestration/goals-and-loops.html' | relative_url }}) · [From tasks to goals](https://www.langchain.com/blog/from-tasks-to-goals) (LangChain, 2026-11-16) · [Ralph Wiggum as a "software engineer"](https://ghuntley.com/ralph/) (Huntley, 2025-07-14)

## How it works, part 2: state in files

A context window fills and is then compacted or reset, so anything the loop needs after that must be in a file.

| File | Holds | Written |
|---|---|---|
| Round record | each round's candidate, scores and verdict | every round, by adding a line |
| Progress note | what was tried, what is next, open questions | at the end of each round |
| Best version pointer | the commit (a saved snapshot of the files) or file of the current best | on every keep |
| Case set | the frozen cases | once, before the climb |

<details markdown="1">
<summary>Two published versions of this rule</summary>

- Lilian Weng's rule (2026-07-04): an agent "should keep durable state in files."
- In Anthropic's pattern (2025-11-26), the first session writes a feature list and a progress file, and every later session reads them first.

</details>

Read more: [Memory files]({{ '/sections/11-context-window/memory-files.html' | relative_url }}) · [Compaction]({{ '/sections/11-context-window/compaction.html' | relative_url }}) · [Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents) (Anthropic, 2025-11-26)

## How it works, part 3: a budget that holds for days

A total budget alone lets one bad day spend everything.

| Part | Example | Checked |
|---|---|---|
| Per round | the estimated cost of one round, refused if over the cap | before the round |
| Per day | a daily cap across all rounds | before each round |
| Total | the cap for the whole climb | before each round; reaching it is a stop |

<details markdown="1">
<summary>After a restart: do not pay for the same work twice</summary>

A loop that resumes after a restart must not repeat paid work. Record each finished run, and skip the runs the record already holds.

</details>

Read more: [Spend and budgets]({{ '/sections/16-logging-and-evaluation/spend-and-budgets.html' | relative_url }})

## How it works, part 4: the review schedule

A daily review can be short; what matters is that it happens.

| When | The person reads | And decides |
|---|---|---|
| Before the first round | the case set, the graders and the stop rule | whether they measure what matters |
| On a schedule, for example daily | the new best version and a sample of its outputs | whether the score still tracks quality |
| When the loop stops | the remaining failures and the record | whether to promote, adjust the cases, or end |
| On an alert | a budget warning, a grader error, a held-out score that fell | what to fix before the loop continues |

<details markdown="1">
<summary>How to make the review easy to start</summary>

Make it easy to start: a link in a message, or a short diff (the lines a change adds and removes) with the scores beside it.

</details>

Read more: [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }}) · [Verification and trust calibration]({{ '/sections/21-agent-management-science/verification-and-trust.html' | relative_url }})

## The ironies of automation

| Irony | In an agent loop | Response |
|---|---|---|
| Monitoring is hard when failures are rare | after weeks of good rounds, reviews become a glance | sample outputs at each review, and include a known-bad control the person should catch |
| Skills fade | the person stops reading the code or prose the loop produces | read a few outputs in full at each review, not only the scores |
| Take-over comes at the worst time | the loop stops on a failure nobody has context for | the progress note and the record give the context |

Lisanne Bainbridge's 1983 paper observed that automating a process leaves the operator with the hardest parts. Long-running agent loops inherit all three.

Read more: [Verification and trust calibration]({{ '/sections/21-agent-management-science/verification-and-trust.html' | relative_url }}) · [Ironies of Automation](https://doi.org/10.1016/0005-1098%2883%2990046-8) (Bainbridge, 1983)

## The same four things without a coding agent

| Part | In a coding agent | In Claude Desktop, claude.ai or Copilot Chat |
|---|---|---|
| Goal check | `/goal` or a Stop hook | a "Done when" line you write first and check yourself |
| State in files | a progress note and a round record | a notes block you ask for, save, and paste into the next chat |
| Budget | caps per round, per day and in total | a fixed number of revisions, then you decide |
| Review | reading outputs on a schedule | reading the whole result, not the model's summary of it |

Read more: [Harness habits in a chat app]({{ '/sections/19-chat-and-desktop-clients/harness-habits-in-a-chat-app.html' | relative_url }}) · [Start here: loops without a custom harness]({{ '/sections/20-loop-engineering/beginner-on-ramp.html' | relative_url }})

## What goes wrong

| Pitfall | What happens | Instead |
|---|---|---|
| A goal with no check | the session runs until it says it is done | a condition a script or evaluator confirms |
| A weak check | the loop builds what the check rewards, which is the wrong product | strengthen the verifier before adding hours |
| State kept only in the conversation | compaction loses the round history | files written every round |
| A total budget only | a bad day spends the whole budget | per-round and per-day caps as well |
| Reviews only when the loop stops | a score that stopped tracking quality goes unnoticed for days | a fixed review schedule |
| A restart that repeats paid runs | the budget pays twice | record each run, and skip finished ones on resume |

Read more: [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }}) · [Case studies]({{ '/sections/20-loop-engineering/case-studies.html' | relative_url }})

## Try it

{: .new-title }
> Try this Monday
>
> 1. Before a long task in Claude or Copilot Chat, write one line you can check: "Done when: ...".
> 2. When the chat grows long, ask: "Write a notes block: what is decided, what is done, what is next, and open questions." Save it.
> 3. Start a new chat. Paste the original request and the notes block, and continue.
> 4. After three revisions, stop and read the whole result against your "Done when" line.

## Sources

- One agent alone against a planner, generator and evaluator, and the removed harness parts: Prithvi Rajasekaran, Anthropic, [Harness design for long-running application development](https://www.anthropic.com/research/harness-design-long-running-apps), 2026-03-24. Verified 2026-12-11.
- Sixteen agents, the compiler and the verifier lesson: Nicholas Carlini, Anthropic, [Building a C compiler with a team of parallel Claudes](https://www.anthropic.com/research/building-c-compiler), 2026-02-05. Verified 2026-12-11.
- The feature list and progress file for multi-session agents: Justin Young, Anthropic, [Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents), 2025-11-26. Verified 2026-12-11.
- A product with no hand-written code: Ryan Lopopolo, OpenAI, [Harness engineering: leveraging Codex in an agent-first world](https://openai.com/index/harness-engineering/), 2026-02-11. Verified 2026-12-11.
- The time horizon definition and its caveats: METR, [Task-Completion Time Horizons of Frontier AI Models](https://metr.org/time-horizons/), updated 2026-09-08. Verified 2026-12-11.
- Durable state in files: Lilian Weng, [Harness Engineering for Self-Improvement](https://lilianweng.github.io/posts/2026-07-04-harness/), Lil'Log, 2026-07-04. Verified 2026-12-11.
- A standing goal and its stop controls: Harrison Chase, LangChain, [From tasks to goals](https://www.langchain.com/blog/from-tasks-to-goals), 2026-11-16. Verified 2026-12-11.
- The one-line loop: Geoffrey Huntley, [Ralph Wiggum as a "software engineer"](https://ghuntley.com/ralph/), 2025-07-14. Verified 2026-12-11.
- `/goal`, Stop hooks and `/loop`: the Claude Code docs, cited on [Goals and loops]({{ '/sections/10-orchestration/goals-and-loops.html#sources' | relative_url }}).
- Lisanne Bainbridge, [Ironies of Automation](https://doi.org/10.1016/0005-1098%2883%2990046-8), Automatica 19(6), 1983, pages 775 to 779. Verified 2026-12-09.
- The goal text, the file tables and the chat app rows are this site's own illustrations.

{% include page_nav.html %}
