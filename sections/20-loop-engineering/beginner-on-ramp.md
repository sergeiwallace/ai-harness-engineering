---
title: "Start here: loops without a custom harness"
parent: "Loop Engineering"
nav_order: 1
last_updated: "2026-12-11"
---

{% include page_nav.html %}

# Start here: loops without a custom harness

You can run an eval-driven loop today in a chat app, with ten examples, a check and a rule for what to keep.

**Key points**

- An agent is a model that calls tools in a loop.
- The harness is everything around the model. Its checks turn "the agent says it is done" into a measurement.
- A loop by hand: ten tickets, you as the grader, and you keep a change only if it scores higher.

![The agent loop. You give a task. The model reads its context and picks the next step, usually a tool call. The tool result goes back into the context and the model decides again, until it answers.]({{ '/assets/images/20-loop-engineering/agent-loop.svg' | relative_url }}){: style="width:100%;max-width:71rem"}

*The agent loop, the ReAct pattern of Yao et al., 2022. Diagram drawn for this site.*

<details markdown="1">
<summary>On this page</summary>

1. TOC
{:toc}

</details>

## Words on this page

| Word | Meaning |
|---|---|
| Model | the language model that writes the text |
| Tool | an action the model can request: search, read files, run code |
| Context | everything the model can see at this step |
| Agent | a model calling tools in a loop, stopping when it chooses |
| Case set | the fixed list of real inputs you test on |
| Grader | a check that turns an output into pass or fail |
| Eval | a repeatable test that scores an output |

Read more: [Agentic AI fundamentals]({{ '/sections/01-agentic-ai-fundamentals/' | relative_url }}), [Evaluations]({{ '/sections/24-evaluations/' | relative_url }}).

## The agent loop in four steps

1. You give a task.
2. The model reads its context and asks for a tool call, such as "search the docs" or "run the tests".
3. The app runs the tool and puts the result back into the context.
4. The model reads again. It asks for another tool, or it answers and the loop ends.

A chat app runs this same loop when it searches or reads a file before it answers. The model decides when to stop, and nothing in the loop checks that it was right.

Read more: [The agent loop]({{ '/sections/01-agentic-ai-fundamentals/the-agent-loop.html' | relative_url }}), [Tools and tool calling]({{ '/sections/01-agentic-ai-fundamentals/tools.html' | relative_url }}).

## The harness: everything around the model

A harness is the set of parts around the model that shape what it does: you pick the model, and you can configure and improve the harness.

| Part of a harness | What it does | In a coding agent | In a chat app |
|---|---|---|---|
| Standing instructions | tell the model how to work every time | a context file such as `CLAUDE.md` or `AGENTS.md` | project instructions |
| Tools | let the model act and look things up | file edits, commands, MCP servers (links to other apps) | connectors, file uploads, search |
| Repeated procedures | package a task you do often | skills: saved instructions for one task | skills, or a saved prompt |
| Checks in code | block or flag a bad action | hooks: scripts that run on each action | none: you are the check |
| Tests | decide whether the work is done | a test suite the agent must pass | a checklist you read against |

Read more: [What is a harness?]({{ '/sections/02-what-is-a-harness/' | relative_url }}), [Desktop, Web & Mobile Apps]({{ '/sections/19-chat-and-desktop-clients/' | relative_url }}).

## From chat to an eval-driven loop

Each row moves some checking from your eyes into something that runs every time.

| Stage | What you do | Who checks the work |
|---|---|---|
| 1. Chat or desktop app | paste the input, copy the answer back | you, by reading |
| 2. Coding agent with defaults | the agent edits files and runs commands | you, plus whatever tests exist |
| 3. Customized harness | rules, hooks, tests and review set up once | code checks first, then you |
| 4. Eval-driven loop | a case set and graders score every change | graders every round, you at checkpoints |

- Most people stop at row 1 or 2.
- Row 4 does not need rows 2 and 3 first. The next section runs it in a chat app, with you as the grader.

Read more: [From prompts to context to loops]({{ '/sections/20-loop-engineering/from-prompts-to-loops.html' | relative_url }}), [A first-week harness]({{ '/sections/17-building-a-harness/first-week.html' | relative_url }}).

## A loop by hand, in a chat app

![One round of a loop run by hand. Collect ten cases once. Then four steps repeat in a circle: run the same prompt on all ten cases, mark each answer pass or fail, keep the new prompt only if the score rose and no pass turned to fail, and change one line of the prompt before the next run. The keep-or-undo step is highlighted.]({{ '/assets/images/20-loop-engineering/manual-loop.svg' | relative_url }}){: style="width:100%;max-width:60rem"}

*One round of a hand-run loop. The highlighted step, keep or undo, is what makes it a loop and not a guess. Diagram drawn for this page.*

Read more: [Harness habits in a chat app]({{ '/sections/19-chat-and-desktop-clients/harness-habits-in-a-chat-app.html' | relative_url }}), [How to start on Monday]({{ '/sections/20-loop-engineering/start-monday.html' | relative_url }}).

## The hand-run loop, step by step

The example improves a prompt that summarizes support tickets.

| Step | What you do | In the example |
|---|---|---|
| Once | collect ten real tickets and write the two facts a good summary must contain | the case set, kept in one document |
| 1. Run | run the prompt on all ten, each in a new chat | ten summaries |
| 2. Score | mark each summary pass or fail against its two facts | 6 of 10 |
| 3. Keep or undo | the first score is the baseline | prompt A, 6 of 10 |
| 4. Change one thing | three failures dropped the error code, so add one line | "Always include the error code if the ticket has one." |
| 1 to 3 again | run all ten again and compare ticket by ticket | 9 of 10, no pass turned to fail: keep prompt B |

<details markdown="1">
<summary>Worked example: the score sheet, ticket by ticket</summary>

Round 1 adds the error-code line. Round 2 tries "Use one sentence."

| Tickets | Prompt A (baseline) | Prompt B (round 1) | Prompt C (round 2) |
|---|---|---|---|
| 1, 2, 6, 7, 9 | pass | pass | pass |
| 4 | pass | pass | fail: the second fact was cut |
| 3, 5, 8 | fail: no error code | pass | pass |
| 10 | fail: wrong product named | fail | pass |
| Score | 6 of 10 | 9 of 10 | 9 of 10 |
| Verdict | baseline | keep | undo |

- Prompt B fixed three tickets and broke none, so it becomes the best version.
- Prompt C has the same score as B. It fixed ticket 10 and broke ticket 4, so it is undone and round 3 starts from prompt B again.
- The total alone would not show the difference between B and C. The ticket-by-ticket rows do.

The tickets, prompts and scores are illustrative.

</details>

<details markdown="1">
<summary>Caveats: how many cases, and why a new chat each time</summary>

| Question | Short answer |
|---|---|
| Is ten enough? | Enough to learn the motions. Anthropic's guide suggests starting a real case set from 20 to 50 real failures. |
| Why a new chat for each ticket? | In one long chat the model sees its earlier answers, so later answers are not independent tests. |
| Why pass or fail and not a 1 to 5 rating? | A 3 versus a 4 is hard to mark the same way twice. A pass count is easy to compare between rounds. |
| Why one change per round? | Then a score change has one cause. |
| What if I run a ticket twice and get different results? | That is normal for a model. [Repeated runs]({{ '/sections/24-evaluations/repeated-runs.html' | relative_url }}) covers how many runs to trust. |

</details>

Read more: [Repeated runs: pass@k and pass^k]({{ '/sections/24-evaluations/repeated-runs.html' | relative_url }}), [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents).

## What made it a loop and not a guess

| Without the loop | With the loop |
|---|---|
| "The new prompt feels better" | 6 of 10 became 9 of 10 on the same tickets |
| testing on whichever ticket is open | the same ten tickets every round |
| changing three things at once | one change per round |
| no record | a dated list of changes and scores |
| keeping the newest prompt | keeping the best prompt |

Read more: [The ratchet]({{ '/sections/20-loop-engineering/the-ratchet.html' | relative_url }}), [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }}).

## What you built, by its usual name

| What you built | Its name on the rest of this site |
|---|---|
| the ten tickets with their two facts | a case set |
| you, marking pass or fail | a grader |
| "higher score, and no pass turned to fail" | a keep rule, or ratchet |
| "stop after 5 rounds, or 2 with no gain" | a stop rule |

Read more: [Anatomy of an eval-driven loop]({{ '/sections/20-loop-engineering/anatomy-of-an-eval-loop.html' | relative_url }}), [Evaluations]({{ '/sections/24-evaluations/' | relative_url }}).

## Move the check out of your head

You are the grader in the hand-run loop, which works for ten cases and gets tiring at fifty, so the next step is a check that runs without you.

| Kind of check | Example | What runs it | Use when |
|---|---|---|---|
| Exact | the output is valid JSON | a script, or a spreadsheet formula | the answer has one right form |
| Contains | the summary contains the ticket's error code | a script | a required fact can be searched for |
| Model judge | "does this summary state the customer's actual problem?" | a second model, checked against your own marks on a sample | no script can answer the question |

Prefer the first two. Check that a judge agrees with your own marks before you rely on it.

Read more: [Graders: deterministic first]({{ '/sections/24-evaluations/graders.html' | relative_url }}), [Model judges and how to trust them]({{ '/sections/24-evaluations/model-judges.html' | relative_url }}).

## The same loop in a coding agent

A coding agent such as Claude Code or Codex can run the whole round in one session, because it reads files, runs commands and keeps going.

1. Put the cases in a folder, one file per ticket, with the expected facts in a matching file.
2. Ask the agent to write a small script, `score.py`, that runs the prompt on each case and prints a score.
3. Ask for a bounded climb: one change per round, keep or revert, a round limit.
4. Read the table of rounds the script printed, not only the agent's final message.
5. Run `git diff --stat`, a command that lists which files changed, to confirm that only `prompt.txt` changed.

<details markdown="1">
<summary>The prompt for a bounded climb</summary>

```text
Run score.py and record the baseline. Then, one change per round, edit
prompt.txt, rerun score.py, and keep the change only if the score rises and
no case that passed before now fails. Revert otherwise. Stop after 5 rounds
or 2 rounds in a row with no gain, and print a table of rounds and scores.
Edit only prompt.txt. Never edit score.py or the cases folder.
```

| Line in the prompt | The part of the loop it sets |
|---|---|
| "record the baseline" | the score every round is compared with |
| "one change per round" | one cause per score change |
| "keep only if the score rises and no case that passed before now fails" | the keep rule |
| "Stop after 5 rounds or 2 rounds in a row with no gain" | the budget and the stop rule |
| "Never edit score.py or the cases folder" | the agent may not change its own test |

To keep a session working toward a target over many turns, Claude Code has a `/goal` command. [Goals and loops]({{ '/sections/10-orchestration/goals-and-loops.html' | relative_url }}) explains it.

</details>

Read more: [Case studies]({{ '/sections/20-loop-engineering/case-studies.html' | relative_url }}), [Evaluating a harness change]({{ '/sections/16-logging-and-evaluation/evaluating-changes.html' | relative_url }}).

## What goes wrong

| Pitfall | What happens | Instead |
|---|---|---|
| One chat for every case | the model sees its earlier answers | start each case in a new chat |
| Ten easy cases | a high score that teaches nothing | take cases from real failures |
| Reading the total only | a case that broke hides behind two that improved | compare case by case |
| Rewriting the cases when the score is low | the measurement becomes the thing you change | freeze the cases for the whole climb |
| Trusting the agent's summary | "improved the prompt" with no numbers behind it | read the scores the script printed |
| Letting the agent edit the scorer | the score rises and the prompt is no better | forbid it in the prompt, then check the diff |

Read more: [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }}), [Repeated runs: pass@k and pass^k]({{ '/sections/24-evaluations/repeated-runs.html' | relative_url }}).

## Try it

{: .new-title }
> Try this Monday
>
> 1. In Claude Desktop or claude.ai, make a Project and add one file with ten real inputs and the two facts each answer must contain. In Copilot Chat, keep the same file open in your editor.
> 2. Run your prompt on each input in a new chat. Mark pass or fail in a spreadsheet, one row per input and one column per prompt version.
> 3. Change one line of the prompt and run all ten again. Keep the change only if the count rose and no pass turned to fail.

Read more: [How to start on Monday]({{ '/sections/20-loop-engineering/start-monday.html' | relative_url }}).

## Where to go next

| You want to | Read |
|---|---|
| See the loops a production system runs | [From prompts to context to loops]({{ '/sections/20-loop-engineering/from-prompts-to-loops.html' | relative_url }}) |
| Add the missing parts: a budget, a stop rule, a ratchet | [Anatomy of an eval-driven loop]({{ '/sections/20-loop-engineering/anatomy-of-an-eval-loop.html' | relative_url }}) |
| Know when a rising score is lying | [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }}) |
| Use skills, projects and connectors in a chat app | [Desktop, Web & Mobile Apps]({{ '/sections/19-chat-and-desktop-clients/' | relative_url }}) |
| Follow the whole loop as a checklist | [How to start on Monday]({{ '/sections/20-loop-engineering/start-monday.html' | relative_url }}) |

## Sources

- The agent loop of reasoning and tool calls: Shunyu Yao et al., [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629), 2022. Verified 2026-12-09.
- An agent as a model using tools in a loop: Erik Schluntz and Barry Zhang, Anthropic, [Building effective agents](https://www.anthropic.com/research/building-effective-agents), 2024-12-19. Verified 2026-12-09.
- Starting a case set from 20 to 50 real failures, and comparing per case: Anthropic, [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents), 2026-01-09. Verified 2026-12-09.
- Binary pass or fail labels over rating scales: Hamel Husain, with contributions from Shreya Shankar, [AI Evals: Everything You Need to Know](https://hamel.dev/blog/posts/evals-faq/), 2026. Verified 2026-12-09.
- The ticket example, the score sheet and the prompt are illustrative.

{% include page_nav.html %}
