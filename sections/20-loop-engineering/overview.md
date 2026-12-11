---
title: "Loop Engineering"
permalink: /sections/20-loop-engineering/
nav_order: 30
has_children: true
has_toc: false
last_updated: "2026-12-11"
---

{% include page_nav.html %}

# Loop Engineering

Loop engineering is the design of the loops that run around a model: what starts a run, what checks the result, and which changes are kept.

**Key points**

- An agent is a model that calls tools in a loop until a task is done.
- Loop engineering adds loops outside that one: check the work, start runs, improve the setup.
- In an eval-driven loop a measured score decides what is kept, not an impression.
- Every loop has a point where a person looks.

![Four nested rounded rectangles. The innermost is the agent loop: the model calls a tool, reads the result and decides the next call. Around it is the verification loop, where a grader checks the output and sends a failure back with feedback. Around that is the event-driven loop, where a schedule, a webhook or a message starts runs. The outermost is the hill-climbing loop, where traces and scores from many runs lead to a proposed change to the harness, which an eval gate keeps or reverts. A person sits on the right edge with an arrow into each loop, labeled approve, judge, release and promote.]({{ '/assets/images/20-loop-engineering/four-loops.svg' | relative_url }}){: style="width:100%;max-width:71rem"}

*Four stacked loops, after the frame in LangChain's "The Art of Loop Engineering". Each loop has its own trigger, its own check and its own human checkpoint. Diagram drawn for this page.*

## Words on this page

| Word | Meaning |
|---|---|
| Grader | a check that turns an output into pass or fail |
| Rubric | the written list of what a good output must have |
| Eval | a repeatable test that scores an output |
| Harness | everything around the model: instructions, tools, checks and settings |
| Trace | the recorded steps of one run |
| Webhook | a message one app sends another when something happens |
| Hill-climbing | one small change at a time, keeping what scores better |
| Case set | the saved inputs a change is tested on, kept fixed |

Read more: [Agentic AI fundamentals]({{ '/sections/01-agentic-ai-fundamentals/' | relative_url }}), [What is a harness?]({{ '/sections/02-what-is-a-harness/' | relative_url }}), [Evaluations]({{ '/sections/24-evaluations/' | relative_url }}).

## Why it matters: small errors compound

A task with many steps is right only when every step is right, and the table shows that chance when each step succeeds independently.

| Chance each step is right | 5 steps | 10 steps | 20 steps |
|---|---|---|---|
| 99 percent | 95 percent | 90 percent | 82 percent |
| 95 percent | 77 percent | 60 percent | 36 percent |
| 90 percent | 59 percent | 35 percent | 12 percent |

- An agent that is right 95 percent of the time per step finishes a 20-step task correctly about once in three tries.
- The agent's own "done" does not tell you which try that was.
- A check outside the agent does, and a loop sends the failures back.

<details markdown="1">
<summary>Derivation: where the numbers come from</summary>

The chance that n independent steps all succeed is the per-step chance raised to the power n.

| Per step | Calculation | Result |
|---|---|---|
| 0.95 | 0.95 to the power 10 | 0.599, or 60 percent |
| 0.95 | 0.95 to the power 20 | 0.358, or 36 percent |
| 0.90 | 0.90 to the power 20 | 0.122, or 12 percent |

Caveats:

- Real steps are not independent. An agent that reads a test failure can repair an earlier mistake, so real results are often better than this table.
- Some mistakes are silent and nothing inside the run exposes them. Those are the ones a grader has to catch.
- The numbers were computed for this page. They are arithmetic, not a measurement of any model.

</details>

Read more: [Repeated runs: pass@k and pass^k]({{ '/sections/24-evaluations/repeated-runs.html' | relative_url }}), [Testing agent-written code]({{ '/sections/12-testing/' | relative_url }}).

## The four loops, one row each

Each outer loop treats the loop inside it as one step, so read the table from the inside out.

| Loop | Started by | Checked by | Sends back |
|---|---|---|---|
| 1. Agent | a prompt | the model reading each tool result | the next tool call |
| 2. Verification | the agent's finished output | a grader against a rubric | the failure, with feedback, for another attempt |
| 3. Event-driven | a schedule, a webhook or a message | whatever the run's own loops check | a new run |
| 4. Hill-climbing | traces and scores from many runs | an analysis of what failed, then an eval | a proposed change to prompts, tools or the harness |

<details markdown="1">
<summary>Worked example: one documentation agent, four loops</summary>

A team runs an agent that answers questions about its product documentation.

| Loop | What happens |
|---|---|
| 1. Agent | The agent searches the docs, reads two pages and writes an answer. |
| 2. Verification | A script checks that every link resolves and each quoted command appears in the docs. A broken link sends the answer back with the failing address. |
| 3. Event-driven | A new question in the support channel starts a run, so nobody starts the agent by hand. |
| 4. Hill-climbing | Each week an analysis job reads the traces of failed answers. It finds that twelve failures came from one outdated page and proposes a change to the search index. |

The change in row 4 ships only after the case set scores at least as well as last week's. The example is illustrative, adapted from the article's own documentation agent.

</details>

Read more: [From prompts to context to loops]({{ '/sections/20-loop-engineering/from-prompts-to-loops.html' | relative_url }}), [The agent loop]({{ '/sections/01-agentic-ai-fundamentals/the-agent-loop.html' | relative_url }}), [The Art of Loop Engineering](https://www.langchain.com/blog/the-art-of-loop-engineering).

## Where a person looks in each loop

| Loop | What the person does |
|---|---|
| 1. Agent | approves a sensitive tool call |
| 2. Verification | grades work where the stakes are high |
| 3. Event-driven | approves output before it reaches users |
| 4. Hill-climbing | approves the change before it is deployed |

Read more: [Human gates, decisions and alignment]({{ '/sections/14-human-gates/' | relative_url }}), [Long-running autonomy with a person in the loop]({{ '/sections/20-loop-engineering/long-running-autonomy.html' | relative_url }}).

## What each loop adds to a chat

Most people start with one prompt and one answer, and each row adds one loop to that.

| You have | What runs | Who checks the result | What you still do by hand |
|---|---|---|---|
| One prompt in a chat | the model answers once | you, by reading it | everything else |
| An agent, such as Claude Code, Codex or Cowork | loop 1: tool calls until it decides it is done | the agent, by reading its own tool results | check the finished work, start the next run |
| An agent with a grader | loops 1 and 2: failed work goes back with the reason | a script, a test suite or a second model | start the next run, improve the setup |
| An agent with a grader and a trigger | loops 1 to 3: runs start on a schedule or an event | the same grader, on every run | improve the setup |
| All four loops | changes to the setup are proposed from traces and scored | an eval on a fixed set of cases | approve what is promoted |

The next page runs the last row by hand in a chat app, with you as the grader.

Read more: [Start here: loops without a custom harness]({{ '/sections/20-loop-engineering/beginner-on-ramp.html' | relative_url }}), [Harness habits in a chat app]({{ '/sections/19-chat-and-desktop-clients/harness-habits-in-a-chat-app.html' | relative_url }}).

## How an eval-driven loop decides

![A chart with rounds of change along the bottom and the score up the side. A shaded hill shows the score each setup would get. A stepped line, the best version so far, climbs it. Each kept change is a step up marked with a dot. Each reverted change is a dashed arrow that went down and was undone. Every step is scored before it is kept.]({{ '/assets/images/20-loop-engineering/hill-climb.svg' | relative_url }}){: style="width:100%;max-width:71rem"}

*Hill-climbing with evals: kept changes step up, reverted changes are undone. Illustrative diagram drawn for this site.*

1. Propose one change to a prompt, a tool or a setting.
2. Run the same fixed cases as last time.
3. Score every case with the graders.
4. Keep the change only if the score rose and nothing reliable broke. Otherwise revert.
5. Repeat until a target, a budget or a no-progress rule stops the loop.

<details markdown="1">
<summary>What the four-loops article leaves to you</summary>

The article names the loops and the human checkpoints. It does not say how to decide whether a change found by the hill-climbing loop is better than what it replaces. That decision needs three things:

| Needed | Why | Covered on |
|---|---|---|
| A fixed set of cases, run before and after the change | a score change then has one cause | [Anatomy of an eval-driven loop]({{ '/sections/20-loop-engineering/anatomy-of-an-eval-loop.html' | relative_url }}) |
| A grader whose own accuracy has been measured | a wrong grader keeps wrong changes | [Graders: deterministic first]({{ '/sections/24-evaluations/graders.html' | relative_url }}) |
| A keep-or-revert rule that refuses a change when a reliable case got worse | an average can hide a broken case | [The ratchet]({{ '/sections/20-loop-engineering/the-ratchet.html' | relative_url }}) |

Without them, the person approving a change sees a diff (the lines changed) and an argument, and no number.

</details>

Read more: [Anatomy of an eval-driven loop]({{ '/sections/20-loop-engineering/anatomy-of-an-eval-loop.html' | relative_url }}), [The ratchet]({{ '/sections/20-loop-engineering/the-ratchet.html' | relative_url }}), [Graders: deterministic first]({{ '/sections/24-evaluations/graders.html' | relative_url }}).

## What goes wrong

| Pitfall | What happens | Instead |
|---|---|---|
| A loop with no grader | the agent retries until it says it is done, which is not the same as done | add a check that can fail, even a script that counts broken links |
| A hill-climbing loop with no fixed case set | each round is measured on different examples, so a score change has no single cause | freeze the cases and change only the harness |
| An analysis agent that merges its own changes | one bad diagnosis reaches every future run | it proposes; an eval and a person decide |
| A loop with no budget or stop rule | cost and time grow without a matching gain | set a round cap, a spend cap and a no-progress rule before the first round |
| A score that rises while the work gets worse | the loop learns the check, not the task | read [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }}) |

Read more: [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }}), [Spend tracking and budget checks]({{ '/sections/16-logging-and-evaluation/spend-and-budgets.html' | relative_url }}).

## Try it

{: .new-title }
> Try this Monday
>
> 1. Pick one prompt you reuse in Claude Desktop, claude.ai or Copilot Chat, and save five real inputs for it in a document.
> 2. For each input, write one line a good answer must contain. Run the prompt on each in a new chat and count the passes.
> 3. Change one line of the prompt, run all five again, and keep the change only if the count rose and nothing that passed now fails.

Read more: [How to start on Monday]({{ '/sections/20-loop-engineering/start-monday.html' | relative_url }}), [Start here: loops without a custom harness]({{ '/sections/20-loop-engineering/beginner-on-ramp.html' | relative_url }}).

## The pages in this section

| Step | Page | In one line |
|---|---|---|
| 1 | [Start here: loops without a custom harness]({{ '/sections/20-loop-engineering/beginner-on-ramp.html' | relative_url }}) | a loop run by hand in a chat app, then in a coding agent |
| 2 | [From prompts to context to loops]({{ '/sections/20-loop-engineering/from-prompts-to-loops.html' | relative_url }}) | the agent's tool loop, and the loops you build around it |
| 3 | [Anatomy of an eval-driven loop]({{ '/sections/20-loop-engineering/anatomy-of-an-eval-loop.html' | relative_url }}) | generator, cases, graders, ratchet, budget, stop rule, human checkpoints |
| 4 | [The ratchet]({{ '/sections/20-loop-engineering/the-ratchet.html' | relative_url }}) | keep a change only when nothing reliable got worse |
| 5 | [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }}) | a climbing score that stops tracking the quality you wanted |
| 6 | [Self-improving systems]({{ '/sections/20-loop-engineering/self-improving-systems.html' | relative_url }}) | systems that rewrite their own prompts, code or harness |
| 7 | [Long-running autonomy with a person in the loop]({{ '/sections/20-loop-engineering/long-running-autonomy.html' | relative_url }}) | long runs with goals, budgets and a review cadence |
| 8 | [Case studies]({{ '/sections/20-loop-engineering/case-studies.html' | relative_url }}) | document generation, this wiki, and an open-source eval engine |
| 9 | [How to start on Monday]({{ '/sections/20-loop-engineering/start-monday.html' | relative_url }}) | the whole loop as a six-step checklist |

<details markdown="1">
<summary>Related pages elsewhere on this site</summary>

| Page | Covers |
|---|---|
| [Evaluations]({{ '/sections/24-evaluations/' | relative_url }}) | case sets, graders, model judges, repeated runs and controls |
| [Hill-climbing and quality ratchets]({{ '/sections/10-orchestration/hill-climbing.html' | relative_url }}) | the basic climb, local maxima and a minimal ratchet script |
| [Goals and loops]({{ '/sections/10-orchestration/goals-and-loops.html' | relative_url }}) | `/goal`, Stop hooks and `/loop` in Claude Code |
| [Evaluating a harness change]({{ '/sections/16-logging-and-evaluation/evaluating-changes.html' | relative_url }}) | case sets, fair runs and reading a before-and-after result |
| [pass@k and pass^k]({{ '/sections/16-logging-and-evaluation/pass-at-k.html' | relative_url }}) | the arithmetic of repeated attempts |
| [The improvement loop]({{ '/sections/17-building-a-harness/reflexivity-loop.html' | relative_url }}) | turning friction into a harness change by hand |
| [Self-improving harness research]({{ '/sections/17-building-a-harness/self-improving-harnesses.html' | relative_url }}) | 2026 papers on automated harness changes |
| [Desktop, Web & Mobile Apps]({{ '/sections/19-chat-and-desktop-clients/' | relative_url }}) | which harness habits carry over to a chat app |
| [Agent management science]({{ '/sections/21-agent-management-science/' | relative_url }}) | delegation, verification and flow, borrowed from management science |

</details>

Read more: [Start here: loops without a custom harness]({{ '/sections/20-loop-engineering/beginner-on-ramp.html' | relative_url }}), [Evaluations]({{ '/sections/24-evaluations/' | relative_url }}), [Further reading: loops, evals and self-improving harnesses]({{ '/sections/20-loop-engineering/further-reading.html' | relative_url }}).

## Sources

- The four loops and their human checkpoints: Sydney Runkle, [The Art of Loop Engineering](https://www.langchain.com/blog/the-art-of-loop-engineering), LangChain blog, 2026-06-16. Verified 2026-12-09.
- An agent as a model using tools in a loop: Erik Schluntz and Barry Zhang, Anthropic, [Building effective agents](https://www.anthropic.com/research/building-effective-agents), 2024-12-19. Verified 2026-12-09.
- The documentation-agent example is illustrative, adapted from the article's own docs-agent example.
- The compounding table is arithmetic computed for this page.

{% include page_nav.html %}
