---
title: "Harness habits in a chat app"
parent: "Desktop, Web & Mobile Apps"
nav_order: 1
redirect_from:
  - /sections/19-chat-and-desktop-clients/detail.html
  - /sections/19-chat-and-desktop-clients/advanced.html
last_updated: "2026-12-11"
---

{% include page_nav.html %}

# Harness habits in a chat app

Five habits from a terminal harness, and how each one works in a chat app where you are the only enforcement.

**Key points**

- A chat app has standing instructions, files and your own review. Nothing else checks the model.
- Five habits carry over: notes, the original ask, a checklist, an approval rule, one task per chat.
- In a terminal harness a program enforces each habit. In a chat app you do.
- A model tends to rate its own writing favourably. Check in a fresh chat.

![Two rows. In a terminal harness the model's output goes to hooks, tests and gates, which check it every time before you review what passed. In a chat app the model's output goes straight to you, and you save the notes, restate the ask, run a checklist and approve before the result is used.]({{ '/assets/images/19-chat-and-desktop-clients/who-enforces.svg' | relative_url }}){: style="width:100%;max-width:72rem"}

*Who enforces a habit. The emphasised box is you. Diagram drawn for this page.*

## Words on this page

| Word | Meaning |
|---|---|
| Harness | the instructions, tools and checks set up around a model |
| Hook | a program the harness runs by itself at a set moment |
| Gate | a stop where a person approves before work continues |
| Project | a chat app workspace with standing instructions and files |
| Context | everything the model can see in one conversation |
| Sub-agent | a second model session given one task of its own |
| Brief | the written task handed to a sub-agent |
| Memory file | a notes file an agent reads at the start of each session |

Read more: [Desktop, Web & Mobile Apps]({{ '/sections/19-chat-and-desktop-clients/' | relative_url }}), [Start here: loops without a custom harness]({{ '/sections/20-loop-engineering/beginner-on-ramp.html' | relative_url }}).

## What a chat app gives you

A chat app has no hooks, scripts or tests between the model and you, and it has three things.

- A place for standing instructions.
- A place for files.
- Your own review.

Read more: [What are projects?](https://support.claude.com/en/articles/9517075-what-are-projects) (Claude help), [Platforms](https://code.claude.com/docs/en/platforms.md) (Claude Code docs).

## The five habits, side by side

| Habit | In a terminal harness | In a chat app |
|---|---|---|
| Durable notes | The agent writes notes to a file; a hook can check they exist | The model writes a notes block; you save it to the project |
| Keep the original ask | A template carries the request verbatim into every brief | You paste the request at the top of each new chat |
| Check before relying | Tests and gates check the result | You check the result against a written checklist |
| Decide what needs approval | Permission rules ask before an action | The model cannot act; you decide what to do with its output |
| One task per session | Each task gets its own session or sub-agent with its own context | You start a new chat for each task |

Read more: [Evaluating a harness change]({{ '/sections/16-logging-and-evaluation/evaluating-changes.html' | relative_url }}), [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }}).

## Habit 1: durable notes

A chat ends, or grows too long, and the next one starts from nothing, so notes carry what was decided, what is still open and what comes next.

| Question | Terminal harness | Chat app |
|---|---|---|
| Where the notes live | Memory files | A notes file in the project |
| Who writes them | The agent, often prompted by a workflow step | The model, prompted by the project instruction |
| Who saves them | The agent | You |

<details markdown="1">
<summary>Worked example: a notes block, and what you lose without a hook</summary>

The project instruction:

```text
End every reply with a "Notes" block in this format:
Decided: ...
Open: ...
Next: ...
```

A reply ends like this:

```text
Notes
Decided: use the quarterly figures, not the monthly ones;
  drop the appendix.
Open: whether the second chart needs the 2025 baseline.
Next: draft section 3 from the outline in the notes file.
```

- You paste the block into a `notes.md` file in the project.
- The next chat starts with "Continue from the notes file," and the model picks up at "Next".
- Nothing checks that the notes were written or saved. If a reply has no notes block, ask for one before you move on.

</details>

Read more: [The context window]({{ '/sections/11-context-window/' | relative_url }}), [Memory files]({{ '/sections/11-context-window/memory-files.html' | relative_url }}).

## Durable notes across two chats

![Sequence diagram of carrying the durable-notes habit into a chat project. In session 1 you add an instruction to end each chat with a notes block, work on the task, and get an answer plus a notes block; between sessions you paste the notes into the project's notes file; in session 2 you ask the model to continue from the notes, it reads the file and picks up at the right step, and you check the answer against the original ask.]({{ '/assets/images/19-chat-and-desktop-clients/chat-project-notes-sequence.svg' | relative_url }}){: style="width:100%;max-width:46rem"}

*The durable-notes habit across two chat sessions, with you doing the step a hook would do in a terminal harness. Diagram made with archify.*

Read more: [Compaction]({{ '/sections/11-context-window/compaction.html' | relative_url }}).

## Habit 2: keep the original ask

Over a long conversation each answer reshapes the next question, and the final result can move away from what you first asked for.

| Step | Terminal harness | Chat app |
|---|---|---|
| Carry the request word for word | A template copies it into every brief for a sub-agent | You paste the request at the top of each new chat |
| Compare the result with it | A final check compares them before "done" | You compare the final answer with it yourself |

<details markdown="1">
<summary>Worked example: a request that travels with the task</summary>

```text
Original request (verbatim, do not rephrase):
"A one-page summary of the Q3 survey for the leadership meeting:
three findings, one chart, and the decision we need from them."

Before you answer, list which parts of the original request
your draft covers and which it does not.
```

- Paste the first block at the top of each new chat about the task.
- The second line makes the model check its own coverage, and you check the list.

</details>

Read more: [Alignment and drift]({{ '/sections/14-human-gates/alignment-and-drift.html' | relative_url }}), [Delegation and briefs]({{ '/sections/21-agent-management-science/delegation-and-briefs.html' | relative_url }}).

## Habit 3: check before relying

A chat model's answer sounds equally confident when it is right and when it is wrong.

| Question | Terminal harness | Chat app |
|---|---|---|
| What checks the result | Tests, validators (programs that check a file's format) and review | A written checklist |
| Who runs the check | A program or a reviewer agent | You |
| When it runs | Before the result lands, every time | When you remember to |

A model tends to rate its own writing above equal work by others, so its check of its own answer is lenient. For anything that matters, check in a fresh chat, with a different model, or by reading it yourself.

<details markdown="1">
<summary>Worked example: a checklist for a factual summary</summary>

1. Every number in the summary appears in the source file. Find each one.
2. Every claim names where it came from.
3. Nothing in the summary contradicts the source's own conclusion.
4. The summary answers the original request, item by item.

You can ask the model to run the checklist on its own answer, which catches some problems.

</details>

Read more: [Testing agent-written code]({{ '/sections/12-testing/' | relative_url }}), [Model judges]({{ '/sections/24-evaluations/model-judges.html' | relative_url }}), [Cross-family review]({{ '/sections/13-code-review/cross-family-review.html' | relative_url }}).

## Habit 3, worked: one checklist run with counts

You run the four-item checklist on one draft of the survey summary, and count what passes.

| Checklist item | Things to check | Pass | Fail |
|---|---|---|---|
| 1. Every number appears in the source | 12 numbers | 10 | 2 |
| 2. Every claim names where it came from | 8 claims | 7 | 1 |
| 3. Nothing contradicts the source's conclusion | 1 conclusion | 1 | 0 |
| 4. The summary answers the request, item by item | 5 items: three findings, one chart, one decision | 4 | 1 |
| Total | 26 | 22 | 4 |

- 22 of 26 checks pass, which is 85 percent. The draft read as finished, and 4 things in it were wrong.
- Fix the 4, then run the whole checklist again. A fix can break something that passed.
- The counts are illustrative, drawn up for this page.

Read more: [Graders: deterministic first]({{ '/sections/24-evaluations/graders.html' | relative_url }}), [Verification, trust and incentives]({{ '/sections/21-agent-management-science/verification-and-trust.html' | relative_url }}).

## Habit 4: decide what needs your approval

In a terminal harness, human gates stop the agent before outward or destructive actions; a chat model cannot act for you, so the gate sits between its output and what you do with it.

| Output | Use directly? |
|---|---|
| A first draft for your own editing | Yes |
| A message to a colleague | Read it first |
| Numbers that go into a decision | Check each one against the source |
| Anything published | Read it and check the facts |

Decide in advance which outputs you will send, publish or act on without a second look, and which you will always check.

Read more: [Human gates, decisions and alignment]({{ '/sections/14-human-gates/' | relative_url }}).

## Habit 5: one task per chat

A model follows each instruction less often as instructions stack up and as a session runs on, so one long chat that holds every task works against you.

| Situation | What to do |
|---|---|
| A new, unrelated task | Start a new chat in the same project, so the project instructions still load |
| The same task, but the chat has grown long | Ask for a notes block, start a new chat, and continue from the notes |
| A side question in the middle of a task | Ask it in a separate chat, and bring back only the answer |

A coding harness avoids this by design: each task gets its own session or sub-agent. In a chat app, the design choice is yours.

<details markdown="1">
<summary>The numbers behind this: two 2026 studies</summary>

| Study | What it measured | Result |
|---|---|---|
| Instruction Stacking Collapse | follow rate as the number of instructions grows | about 0.96 at one instruction; 0.604, 0.433 and 0.201 at twenty, by model |
| Instruction adherence in configuration files | 1,650 Claude Code sessions | about 5.6% lower odds of compliance per step |

- Both studied coding agents. A chat app has the same model behind it, and no study here measured a chat app.
- The figures are the ones on [Self-improving harness research]({{ '/sections/17-building-a-harness/self-improving-harnesses.html' | relative_url }}#evidence-for-enforcing-over-instructing), taken from my research survey and not re-read for this page.

</details>

<details markdown="1">
<summary>Worked example: handing a task from one chat to the next</summary>

```text
Chat 1 (drafting the survey summary), after many turns:
> Before we stop: write the Notes block.

Chat 2 (new chat, same project):
> Continue the survey summary from the notes file. Original request:
> "A one-page summary of the Q3 survey for the leadership meeting:
> three findings, one chart, and the decision we need from them."
```

The second chat starts with the project instructions, the notes and the original request, and none of the earlier back-and-forth.

</details>

Read more: [The context window]({{ '/sections/11-context-window/' | relative_url }}), [Delegation]({{ '/sections/08-delegation/' | relative_url }}).

## Examples from my own harness

My harness runs in the terminal clients, where each habit is built into the system.

| Habit | How the terminal harness enforces it |
|---|---|
| Durable notes | Memory files, written as a workflow step |
| The original request | Carried verbatim in every brief by a template |
| Check before relying | Checks that run before any claim of done |
| Approval | Approval rules for outward actions |
| One task per session | A separate session or sub-agent for each task, each with its own brief |

The chat versions on this page are the same habits with you doing the enforcement.

Read more: [What is a harness]({{ '/sections/02-ai-harnesses/' | relative_url }}), [Building your own harness]({{ '/sections/17-building-a-harness/' | relative_url }}).

## What goes wrong

| What goes wrong | How it shows up | Do this instead |
|---|---|---|
| A reply has no notes block | the next chat starts from nothing | ask for the block before you move on |
| The request is not carried along | the final answer drifts from the ask | paste the original request at the top of each new chat |
| The model checks its own answer | it rates its own writing favourably and passes it | check in a fresh chat, with a different model, or by reading |
| The check runs only when you remember | an unchecked number goes into a decision | decide in advance which outputs you always check |
| One long chat holds every task | instructions are followed less often as the chat runs on | one task per chat, continued from the notes |

Read more: [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }}), [Case study: green checks, broken page]({{ '/sections/24-evaluations/case-study-green-checks-broken-page.html' | relative_url }}).

## Try it

{: .new-title }
> Try this Monday
>
> 1. Add the notes-block instruction to one chat project in Claude Desktop or claude.ai. In Copilot Chat, paste it at the start of the chat.
> 2. Keep a notes file for one task. Paste each notes block into it.
> 3. Start the next chat with "Continue from the notes file" and the original request, word for word.

## Next

- [Start here: loops without a custom harness]({{ '/sections/20-loop-engineering/beginner-on-ramp.html' | relative_url }}): the same habits turned into a loop you run by hand.
- [How to start on Monday]({{ '/sections/20-loop-engineering/start-monday.html' | relative_url }}): a first case set and a first check, in a chat app.
- [Evaluating a harness change]({{ '/sections/16-logging-and-evaluation/evaluating-changes.html' | relative_url }}): measuring whether one change to your instructions helped.

## Sources

- Surfaces and what they share: [Claude Code docs: Platforms](https://code.claude.com/docs/en/platforms.md), verified 2026-12-02.
- Project instructions and files as the chat app's context: [Claude help: What are projects?](https://support.claude.com/en/articles/9517075-what-are-projects), read 2026-12-02.
- A model rating its own writing above equal work by others: Arjun Panickssery, Samuel R. Bowman and Shi Feng, [LLM Evaluators Recognize and Favor Their Own Generations](https://arxiv.org/abs/2404.13076), 2024. Verified 2026-12-11 for [Model judges]({{ '/sections/24-evaluations/model-judges.html' | relative_url }}).
- A judge going easy on work it should fail, and separating the worker from the judge: Prithvi Rajasekaran, Anthropic, [Harness design for long-running application development](https://www.anthropic.com/research/harness-design-long-running-apps), 2026-03-24. Verified 2026-12-09.
- Follow rate falling as instructions stack up: [Instruction Stacking Collapse](https://arxiv.org/html/2608.02639), from my research survey, not yet verified against the primary source.
- Compliance decaying within a session: [Instruction Adherence in Coding Agent Configuration Files](https://arxiv.org/abs/2605.10039), from my research survey, not yet verified against the primary source.
- The worked examples, the checklist counts and the table of what goes wrong are this site's own.

{% include page_nav.html %}
