---
title: "Long-running autonomy with a person in the loop"
parent: "Loop engineering and eval-driven loops"
nav_order: 7
last_updated: "2026-12-09"
---

{% include page_nav.html %}

# Long-running autonomy with a person in the loop

Part of [Loop engineering and eval-driven loops]({{ '/sections/20-loop-engineering/' | relative_url }}).

A loop that runs for days needs four things fixed before it starts: a goal condition that a check can confirm, a budget, the state it keeps outside the model's context, and a review cadence for the person. With those in place the agent can keep working between reviews, and the person's time goes to the decisions only a person can make: whether the measure still tracks the goal, and whether a kept version is good enough to use.

## Contents
{: .no_toc .text-delta }

1. TOC
{:toc}

## Keeping a session working

A chat session stops when the model decides it has answered. A long-running loop has to keep going across many such stops. Claude Code offers three mechanisms, described on [Goals and loops]({{ '/sections/10-orchestration/goals-and-loops.html' | relative_url }}):

| Mechanism | Keeps working until | Good for |
|---|---|---|
| `/goal` | a separate evaluator judges the stated condition met, or a turn limit | a climb toward a target, such as "38 of 40 cases pass" |
| A Stop hook | a script you wrote says the work is acceptable | an enforced rule, such as "the tests pass" |
| `/loop` or a scheduled task | the schedule ends | a recurring run, such as a nightly eval |

Write the goal as a condition a check can confirm. "Improve the docs" never ends; "every page passes the link check and the judge question, or 12 rounds have run" does.

### Example: a goal for a climb

```text
/goal The eval in evals/run.sh reports at least 38 of 40 development cases
passing, with no previously reliable case failing, and the round table in
evals/rounds.md is up to date; or stop after 12 rounds, or after 3 rounds in
a row with no kept change, and report the cases that still fail.
```

## State outside the context window

A context window fills and is compacted or reset. Anything the loop needs across that boundary goes into files, so the next session can resume from them.

| File | Holds | Written |
|---|---|---|
| Round record | each round's candidate, scores and verdict | append-only, every round |
| Progress note | what was tried, what is next, open questions | at the end of each round |
| Best version pointer | the commit or file of the current best | on every keep |
| Case set | the frozen cases | once, before the climb |

Anthropic's post on harnesses for long-running agents describes the same pattern for coding work: an initial session writes a feature list and a progress file, and every later session reads them first and leaves the code in a state the next one can pick up.

## Budgets that hold for days

A budget for a long run has three parts.

| Part | Example | Checked |
|---|---|---|
| Per round | the estimated cost of one round, refused if over the cap | before the round |
| Per day | a daily cap across all rounds | before each round |
| Total | the cap for the whole climb | before each round; reaching it is a stop |

A loop that resumes after a restart must not repeat paid work. Record each completed run before moving on, and skip runs the record already holds.

## The review cadence

The person reviews at fixed times and at events.

| When | The person reads | And decides |
|---|---|---|
| Before the first round | the case set, the graders and the stop rule | whether they measure what matters |
| On a schedule, for example daily | the new best version and a sample of its outputs | whether the score still tracks quality |
| When the loop stops | the remaining failures and the record | whether to promote, adjust the cases, or end |
| On an alert | a budget warning, a grader error, a held-out score that fell | what to fix before the loop continues |

A daily review can be short. What matters is that it happens: a loop that runs for a week without a person reading outputs is a week of Goodhart risk, described on [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }}).

### Make the review easy to do

Present the new version where the person already looks: a link in a message, the page open in a browser tab, a short diff with the scores beside it. A review that takes thirty seconds to start gets done; one that needs a setup step gets postponed.

## The ironies of automation

Lisanne Bainbridge's 1983 paper "Ironies of automation" observed that automating a process leaves the operator with the hardest parts: monitoring a system that rarely fails, and taking over when it does, with skills that fade from lack of use. Long-running agent loops inherit both.

| Irony | In an agent loop | Response |
|---|---|---|
| Monitoring is hard when failures are rare | after weeks of good rounds, reviews become a glance | sample outputs at each review, and include a known-bad control the person should catch |
| Skills fade | the person stops reading the code or prose the loop produces | read a few outputs in full at each review, not only the scores |
| Take-over comes at the worst time | the loop stops on a failure nobody has context for | the progress note and record give the context |

[Verification and trust calibration]({{ '/sections/21-agent-management-science/verification-and-trust.html' | relative_url }}) covers how much to rely on an agent's work, from the human-automation literature.

## Pitfalls

| Pitfall | What happens | Instead |
|---|---|---|
| A goal with no check | the session runs until it says it is done | a condition a script or evaluator confirms |
| State kept only in the conversation | compaction loses the round history | files written every round |
| A total budget only | a bad day spends the whole budget | per-round and per-day caps as well |
| Reviews only when the loop stops | Goodhart drift goes unnoticed for days | a fixed review cadence |
| A restart that repeats paid runs | the budget pays twice | record each run, and skip completed ones on resume |

## Sources

- Initializer and progress files for multi-session agents: Justin Young, Anthropic, [Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents), 2025-11-26. Checked accessible 2026-11-24 in an earlier research pass; not re-fetched for this page.
- `/goal`, Stop hooks and `/loop`: the Claude Code docs, cited on [Goals and loops]({{ '/sections/10-orchestration/goals-and-loops.html#sources' | relative_url }}).
- Lisanne Bainbridge, "Ironies of automation", Automatica 19(6), 1983, pages 775 to 779, [doi:10.1016/0005-1098(83)90046-8](https://doi.org/10.1016/0005-1098%2883%2990046-8). Not fetched for this page.
- The goal text and tables are illustrative.

{% include page_nav.html %}
