---
title: "From prompts to context to loops"
parent: "Loop engineering and eval-driven loops"
nav_order: 2
last_updated: "2026-12-09"
---

{% include page_nav.html %}

# From prompts to context to loops

Part of [Loop engineering and eval-driven loops]({{ '/sections/20-loop-engineering/' | relative_url }}).

An agent already runs one loop: the model calls a tool, reads the result and decides what to do next, until it decides it is finished. Loop engineering is about the loops you put around that one, which decide whether the finished work is good, when the agent runs again, and how the system changes between runs. The focus of practitioners moved in three steps, from the wording of one prompt, to everything in the model's context, to the loops around the agent.

## Contents
{: .no_toc .text-delta }

1. TOC
{:toc}

## The inner loop: what an agent does inside one task

The inner loop runs inside a single task. Each pass through it is one step.

1. The model reads its context: the instructions, the conversation so far and every tool result.
2. It either answers or asks for a tool call, for example "run the tests".
3. The harness runs the tool and appends the result to the context.
4. The model reads again and decides the next step.

The loop ends when the model stops asking for tools, when a turn or token limit is reached, or when a person interrupts.

### Example: fixing one failing test

| Step | Model asks for | Result |
|---|---|---|
| 1 | read `test_export.py` | the test expects a header row |
| 2 | read `export.py` | the header is written only when a flag is set |
| 3 | edit `export.py` | the file changes |
| 4 | run the test | it passes |
| 5 | no tool; writes a summary | the task ends |

The model decided when to stop. Nothing outside the loop checked that the other tests still pass, or that the summary is true. That gap is what outer loops close.

## The outer loops

An outer loop treats a whole inner-loop run as one step. The [section overview]({{ '/sections/20-loop-engineering/' | relative_url }}) lists the four in LangChain's frame. In terms of the example above:

| Outer loop | What it adds to the test fix |
|---|---|
| Verification | a grader runs the full test suite; two other tests now fail, so the agent gets the failures and tries again |
| Event-driven | a failing build on the main branch starts the agent, without anyone typing a prompt |
| Hill-climbing | after a month of runs, an analysis finds that a third of the agent's retries came from not running the full suite, and proposes an instruction or a hook that makes it run the suite before stopping |

The inner loop decides how to do one task. The outer loops decide whether the result is acceptable, when the next task starts, and how the agent's setup should change.

## Three shifts in where the effort goes

| Phase | The question people asked | Where the effort went | Typical failure it addressed |
|---|---|---|---|
| Prompt engineering | how do I word the instruction? | examples, role, format, step-by-step requests | the model misunderstood one request |
| Context engineering | what should the model see at each step? | which files, tool results, memories and instructions enter a limited context window, and which are left out | the model had the wrong information, or too much of it |
| Loop engineering | what checks the work, and what changes between runs? | graders, triggers, keep-or-revert rules, budgets, human checkpoints | the model finished confidently with work that was wrong, and nothing caught it |

Each phase includes the one before. A loop still needs good prompts and a well-chosen context; it adds a way to measure whether they are good and to change them on evidence.

### Example: the same problem at each stage

A team's agent writes release notes that miss breaking changes.

1. Prompt engineering: they add "List breaking changes first." It helps on the next release and is forgotten in a long session.
2. Context engineering: they give the agent the list of merged changes with their labels, so the breaking ones are in front of it. Misses fall, but the agent still sometimes drops one.
3. Loop engineering: a script compares the notes against every change labelled breaking and fails the notes if one is missing. The agent gets the missing items and revises. The team also keeps the twenty past releases as a case set, so any later change to the prompt or context is scored against them before it ships.

## Why this matters now

Two developments made the outer loops practical for small teams and individuals.

- Agents can now work for hours on one task, so a person cannot watch every step and needs checks that run without them. Anthropic's posts on harnesses for long-running agents describe splitting work across sessions with a progress file and a fixed feature list for this reason.
- Coding agents run commands, so a grader can be any program: a test suite, a link checker, a schema validator. OpenAI's account of harness engineering with Codex describes giving the agent its own logs, metrics and traces to query, which turns observability into part of the loop.

## Pitfalls

- Treating the inner loop's "done" as the outer loop's "accepted". The model's decision to stop is a guess about completion; a grader makes it a measurement.
- Adding an outer loop with no new information. A verification loop that asks the same model "are you sure?" mostly produces agreement. Give it something it did not have: a test result, a schema, a second model's reading.
- Skipping context engineering because a loop exists. A loop around an agent that cannot see the right files spends its rounds rediscovering them.

## Sources

- The four loops: Sydney Runkle, [The Art of Loop Engineering](https://www.langchain.com/blog/the-art-of-loop-engineering), LangChain blog, 2026-06-16. Checked accessible 2026-11-24 in an earlier research pass; not re-fetched for this page.
- Context engineering as the step after prompt engineering: Anthropic, [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents), 2025. Not fetched for this page.
- Progress files and a fixed feature list across sessions: Justin Young, Anthropic, [Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents), 2025-11-26. Checked accessible 2026-11-24; not re-fetched for this page.
- Logs, metrics and traces exposed to the agent: Ryan Lopopolo, OpenAI, [Harness engineering: leveraging Codex in an agent-first world](https://openai.com/index/harness-engineering/), 2026-02-11. Checked accessible 2026-11-24; not re-fetched for this page.
- The test-fix and release-notes examples are illustrative.

{% include page_nav.html %}
