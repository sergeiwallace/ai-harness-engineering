---
title: "From prompts to context to loops"
parent: "Loop Engineering"
nav_order: 2
last_updated: "2026-12-11"
---

{% include page_nav.html %}

# From prompts to context to loops

The effort moved outward in three steps: the wording of a prompt, what the model sees, and the loops that check its work.

**Key points**

- Prompt engineering tunes one message.
- Context engineering tunes what the model sees at each step.
- Loop engineering tunes what runs around the agent: what checks it and how it improves.
- These are layers, not replacements. A loop still needs a good prompt and the right context.

![Three nested rounded rectangles. Inside is prompt engineering, which tunes one message. Around it is context engineering, which tunes what the model sees at each step: instructions, retrieved files, memory and tool results. Outside is loop engineering, which tunes what runs around the agent: graders, triggers, budgets and the improvement loop.]({{ '/assets/images/20-loop-engineering/prompt-context-loop.svg' | relative_url }}){: style="width:100%;max-width:71rem"}

*Prompt, context and loop engineering as layers. Diagram drawn for this site.*

<details markdown="1">
<summary>On this page</summary>

1. TOC
{:toc}

</details>

## Words on this page

| Word | Meaning |
|---|---|
| Harness | everything around the model: instructions, tools, checks and settings |
| Grader | a check that turns an output into pass or fail |
| Trigger | what starts a run: a schedule, an event or a person |
| Budget | a limit on rounds, time or money, set before the run |
| Keep-or-revert rule | keep a change if the score rose; otherwise undo it |
| Hill-climbing | improving in small steps, keeping only changes that raise a score |
| Context window | the text a model can see at one time |
| Eval suite | a set of repeatable tests that score a change |
| Ratchet | a keep rule that never lets the score go down |
| Hook | a program the harness runs by itself at a set moment |

Read more: [What is a harness?]({{ '/sections/02-what-is-a-harness/' | relative_url }}), [Evaluations]({{ '/sections/24-evaluations/' | relative_url }}), [Hill-climbing and quality ratchets]({{ '/sections/10-orchestration/hill-climbing.html' | relative_url }}).

## Three shifts in where the effort goes

| Phase | The question people asked | Where the effort went | The failure it addressed |
|---|---|---|---|
| Prompt | how do I word the instruction? | examples, role, format, step-by-step requests | the model misunderstood one request |
| Context | what should the model see at each step? | which files, tool results, memories and instructions enter a limited context window | the model had the wrong information, or too much of it |
| Loop | what checks the work, and what changes between runs? | graders, triggers, keep-or-revert rules, budgets, human checkpoints | the model finished confidently with wrong work, and nothing caught it |

<details markdown="1">
<summary>Worked example: one problem at each of the three stages</summary>

A team's agent writes release notes that miss breaking changes.

| Stage | What the team does | What happens |
|---|---|---|
| Prompt | adds "List breaking changes first." | it helps on the next release and is forgotten in a long session |
| Context | gives the agent the list of merged changes with their labels | misses fall, and the agent still sometimes drops one |
| Loop | a script compares the notes against every change labeled breaking, and fails the notes if one is missing | the agent gets the missing items and revises until the script passes |

The team also keeps the twenty past releases as a case set. Any later change to the prompt or the context is scored against all twenty before it ships. The example is illustrative.

</details>

Read more: [Context window and memory]({{ '/sections/11-context-window/' | relative_url }}), [Context files]({{ '/sections/04-context-files/' | relative_url }}), [Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents).

## Each phase keeps the one before it

- Each phase includes the one before it.
- A loop adds a way to measure whether the prompt and the context are good, and to change them on evidence.
- Lilian Weng's survey of self-improving harnesses orders what a loop can tune the same way, from prompts outward to harness code.

Read more: [The self-improving harness]({{ '/sections/20-loop-engineering/self-improving-harness.html' | relative_url }}).

## Why it matters: same model, better harness

A LangChain team raised a coding agent's score on the Terminal Bench 2.0 benchmark by changing only the harness, with the model unchanged.

| Run | Score on Terminal Bench 2.0 |
|---|---|
| Before the harness changes | 52.8 percent |
| After the harness changes | 66.5 percent |
| Gain with the model unchanged | 13.7 points |

Read more: [Improving Deep Agents with harness engineering](https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering), [Benchmarks and saturation]({{ '/sections/24-evaluations/benchmarks.html' | relative_url }}).

## The four changes behind that gain

| The change they made | The layer it belongs to |
|---|---|
| a build-and-verify prompt | prompt |
| a context map | context |
| a checklist that blocks the agent from stopping before it has verified | loop |
| loop detection | loop |

The layer labels are this site's reading of the changes, not the authors' own.

<details markdown="1">
<summary>Caveats, and two reasons loops became practical</summary>

| Point | Detail |
|---|---|
| One benchmark, one team | the numbers are the authors' own report on one benchmark, not a general law |
| Overfitting | the author warns against changes that fit single tasks instead of the whole set |
| Agents run for hours | a person cannot watch every step, so checks must run without them; Anthropic's posts describe a progress file and a fixed feature list across sessions |
| A grader can be any program | coding agents run commands, so a test suite, a link checker or a schema validator can grade; OpenAI's account describes giving the agent its own logs, metrics and traces to query |

</details>

Read more: [Self-improving harness research]({{ '/sections/17-building-a-harness/self-improving-harnesses.html' | relative_url }}), [Self-improving systems]({{ '/sections/20-loop-engineering/self-improving-systems.html' | relative_url }}).

## The inner loop: one task

The inner loop runs inside a single task, and the model decides when it is finished.

1. The model reads its context: the instructions, the conversation so far and every tool result.
2. It answers, or it asks for a tool call such as "run the tests".
3. The harness runs the tool and adds the result to the context.
4. The model reads again and decides the next step.

Read more: [The agent loop]({{ '/sections/01-agentic-ai-fundamentals/the-agent-loop.html' | relative_url }}).

## When the inner loop ends

| The loop ends when | Who decided |
|---|---|
| the model stops asking for tools | the model |
| a turn limit or a token limit (a cap on how much text the model may use) is reached | the harness |
| a person interrupts | you |

<details markdown="1">
<summary>Worked example: five steps to fix one failing test</summary>

| Step | The model asks for | Result |
|---|---|---|
| 1 | read `test_export.py` | the test expects a header row |
| 2 | read `export.py` | the header is written only when a flag is set |
| 3 | edit `export.py` | the file changes |
| 4 | run the test | it passes |
| 5 | no tool; it writes a summary | the task ends |

- The model decided when to stop, after one passing test.
- Nothing outside the loop checked that the other tests still pass, or that the summary is true.
- That gap is what the outer loops close.

</details>

Read more: [How an agent run ends]({{ '/sections/01-agentic-ai-fundamentals/how-a-run-ends.html' | relative_url }}).

## The outer loops: what they add

![A trigger starts one agent run, which is the inner loop. The finished work goes to a grader. The grader sends failures back to the agent and passes accepted work on. Run records feed an improvement step, which changes the setup the agent runs with. The grader is highlighted.]({{ '/assets/images/20-loop-engineering/inner-outer-loops.svg' | relative_url }}){: style="width:100%;max-width:60rem"}

*One agent run inside its outer loops. The highlighted part, the grader, is what turns "the agent stopped" into "the work passed". Diagram drawn for this page.*

An outer loop treats a whole agent run as one step.

Read more: [Loop Engineering]({{ '/sections/20-loop-engineering/' | relative_url }}).

## Three outer loops on the same test fix

Each outer loop adds something to the test fix above.

| Outer loop | What it adds to the test fix |
|---|---|
| Verification | a grader runs the full test suite; two other tests now fail, so the agent gets the failures and tries again |
| Event-driven | a failing build on the main branch starts the agent, with nobody typing a prompt |
| Hill-climbing | after a month, an analysis finds that a third of the retries came from not running the full suite, and proposes an instruction that makes the agent run it before stopping |

Read more: [Long-running autonomy with a person in the loop]({{ '/sections/20-loop-engineering/long-running-autonomy.html' | relative_url }}), [Human gates, decisions and alignment]({{ '/sections/14-human-gates/' | relative_url }}).

## Where each layer lives in your tools

| Layer | In a chat app such as Claude Desktop or claude.ai | In a coding agent such as Claude Code or Codex |
|---|---|---|
| Prompt | the message you type | the task you give |
| Context | project instructions and the files in a Project | a context file such as `CLAUDE.md` or `AGENTS.md`, plus the files the agent reads |
| Loop: checking | you, reading against a checklist | tests, scripts and hooks that can fail the work |
| Loop: starting runs | you, typing | a schedule or an event |
| Loop: improving | you, keeping a score sheet between prompt versions | an eval suite that scores each change, and a ratchet that keeps or reverts it |

The right column automates what the left column does by hand.

Read more: [Start here: loops without a custom harness]({{ '/sections/20-loop-engineering/beginner-on-ramp.html' | relative_url }}), [Desktop, Web & Mobile Apps]({{ '/sections/19-chat-and-desktop-clients/' | relative_url }}), [What is a harness?]({{ '/sections/02-what-is-a-harness/' | relative_url }}).

## What goes wrong

| Pitfall | What happens | Instead |
|---|---|---|
| Treating the model's "done" as "accepted" | the model's decision to stop is a guess about completion | add a grader, which makes it a measurement |
| An outer loop with no new information | asking the same model "are you sure?" mostly produces agreement | give the check something new: a test result, a schema, a second model's reading |
| Skipping context because a loop exists | the loop spends its rounds rediscovering the right files | fix what the agent can see first |
| Rewording the prompt for a context problem | the wording improves and the model still lacks the fact it needs | ask which layer failed before changing anything |

Read more: [Graders: deterministic first]({{ '/sections/24-evaluations/graders.html' | relative_url }}), [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }}).

## Try it

{: .new-title }
> Try this Monday
>
> 1. Take a prompt that keeps disappointing you in Claude Desktop, claude.ai or Copilot Chat, and write down its last bad answer.
> 2. Name the layer that failed: the wording (prompt), missing or excess information (context), or nothing checked the answer (loop).
> 3. Fix that layer only. Reword one line, or attach the missing file, or write a three-line checklist and read every answer against it.

Read more: [How to start on Monday]({{ '/sections/20-loop-engineering/start-monday.html' | relative_url }}), [Start here: loops without a custom harness]({{ '/sections/20-loop-engineering/beginner-on-ramp.html' | relative_url }}).

## Sources

- The four loops: Sydney Runkle, [The Art of Loop Engineering](https://www.langchain.com/blog/the-art-of-loop-engineering), LangChain blog, 2026-06-16. Verified 2026-12-09.
- Context engineering as the step after prompt engineering: Anthropic, [Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents), 2025. Verified 2026-12-09.
- What a loop can tune, ordered from prompts outward to harness code: Lilian Weng, [Harness Engineering for Self-Improvement](https://lilianweng.github.io/posts/2026-07-04-harness/), 2026-07-04. Verified 2026-12-11.
- The Terminal Bench 2.0 scores before and after harness changes, the four changes and the overfitting warning: Vivek Trivedy, LangChain, [Improving Deep Agents with harness engineering](https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering), 2026-02-17. Verified 2026-12-11.
- Progress files and a fixed feature list across sessions: Justin Young, Anthropic, [Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents), 2025. Verified 2026-12-09.
- Logs, metrics and traces exposed to the agent: Ryan Lopopolo, OpenAI, [Harness engineering: leveraging Codex in an agent-first world](https://openai.com/index/harness-engineering/), 2026. Verified 2026-12-09.
- The test-fix and release-notes examples are illustrative.

{% include page_nav.html %}
