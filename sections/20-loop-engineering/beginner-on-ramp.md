---
title: "Start here: loops without a custom harness"
parent: "Loop engineering and eval-driven loops"
nav_order: 1
last_updated: "2026-12-09"
---

{% include page_nav.html %}

# Start here: loops without a custom harness

Part of [Loop engineering and eval-driven loops]({{ '/sections/20-loop-engineering/' | relative_url }}).

You can run an eval-driven loop today in Claude Desktop or in the Claude Code CLI as installed, with no hooks, plugins or scripts of your own. Before you start, write down a set of examples with known good answers and a check you can apply to each answer. Also write the rule for which version to keep. This page builds one by hand, then shows what the CLI adds.

## Contents
{: .no_toc .text-delta }

1. TOC
{:toc}

## Terms used on this page

| Term | Meaning | Example |
|---|---|---|
| Prompt | the instruction you give the model | "Summarise this support ticket in two sentences" |
| Case | one input with a known good outcome | a ticket and the two facts a good summary must contain |
| Check, or grader | a test applied to each output that returns pass or fail | "the summary names the product and the error code" |
| Score | how many cases passed | 8 of 10 |
| Baseline | the score of the version you start from | prompt A scores 6 of 10 |
| Keep rule | when a new version replaces the old one | keep prompt B only if it scores higher and loses no case A passed |

## A loop by hand, in a chat app

This example improves a prompt that summarises support tickets.

1. Collect ten real tickets. For each, write the two facts a good summary must contain. Keep them in a document; this is your case set.
2. Run the current prompt on all ten in a fresh chat each time, so earlier answers do not leak into later ones.
3. Mark each summary pass or fail against its two facts. Write the score down: 6 of 10.
4. Look at the four failures. Suppose three of them dropped the error code.
5. Change one thing in the prompt: "Always include the error code if the ticket has one."
6. Run all ten again, in fresh chats. Score: 9 of 10, and every ticket that passed before still passes.
7. Keep the new prompt. Write down the date, the change and both scores.

Steps 2 to 7 are one round. Each round changes one thing, so the score change has one cause.

### What made it a loop and not a guess

| Without the loop | With the loop |
|---|---|
| "The new prompt feels better" | 6 of 10 became 9 of 10 on the same tickets |
| Testing on whichever ticket is open | the same ten tickets every round |
| Changing three things at once | one change per round |
| No record | a dated list of changes and scores |

## Move the check out of your head

In the chat-app loop you are the grader. That works for ten cases and gets tiring at fifty. The next step is a check that runs without you.

| Kind of check | Example | Who or what runs it |
|---|---|---|
| Exact | the output is valid JSON | a script, or a spreadsheet formula |
| Contains | the summary contains the ticket's error code | a script |
| Model judge | "does this summary state the customer's actual problem?" | a second model, with your judgement checked against it on a sample |

Prefer the first two. A model judge is useful for questions a script cannot answer, and [Graders and judges]({{ '/sections/20-loop-engineering/graders-and-judges.html' | relative_url }}) explains how to check that it agrees with you before you rely on it.

## The same loop in the Claude Code CLI

The CLI can run the whole round in one session, because it can read files, run commands and keep going.

1. Put the cases in a folder, one file per ticket, with the expected facts in a matching file.
2. Write a small script that runs the prompt on each case and prints a score. You can ask Claude Code to write it.
3. Ask for a bounded climb:

```text
Run score.py and record the baseline. Then, one change per round, edit
prompt.txt, rerun score.py, and keep the change only if the score rises and
no case that passed before now fails. Revert otherwise. Stop after 5 rounds
or 2 rounds in a row with no gain, and print a table of rounds and scores.
Edit only prompt.txt. Never edit score.py or the cases folder.
```

4. Read the table, not only the final message. The agent's summary of its own work is not evidence; the scores the script printed are. Run `git diff --stat` to confirm that only `prompt.txt` changed. An agent that edits the scorer can raise the score without improving the prompt.

To keep a session working toward a target over many turns, Claude Code has a `/goal` command; [Goals and loops]({{ '/sections/10-orchestration/goals-and-loops.html' | relative_url }}) explains it.

## Where to go next

| You want to | Read |
|---|---|
| Understand the loops a production system runs | [From prompts to context to loops]({{ '/sections/20-loop-engineering/from-prompts-to-loops.html' | relative_url }}) |
| Add the missing parts: a budget, a stop rule, a ratchet | [Anatomy of an eval-driven loop]({{ '/sections/20-loop-engineering/anatomy-of-an-eval-loop.html' | relative_url }}) |
| Know when a rising score is lying | [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }}) |
| Use skills, projects and connectors in a chat app | [Desktop, Web & Mobile Apps]({{ '/sections/19-chat-and-desktop-clients/' | relative_url }}) |

## Pitfalls

- Reusing one chat for every case lets the model see earlier answers. Start each case fresh.
- Ten cases chosen because they are easy will score well and teach nothing. Take them from real failures.
- Judging by the overall score alone hides a case that broke. Compare case by case.
- Rewriting the cases when the score is low turns the measurement into the thing you are changing. Freeze the cases for the whole climb.

## Sources

- Starting a case set from 20 to 50 real failures, and comparing per case: Anthropic, [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents), 2026-01-09. Verified 2026-12-09.
- Binary pass or fail labels over rating scales: Hamel Husain, with contributions from Shreya Shankar, [AI Evals: Everything You Need to Know](https://hamel.dev/blog/posts/evals-faq/), 2026. Verified 2026-12-09.
- The ticket example and prompt are illustrative.

{% include page_nav.html %}
