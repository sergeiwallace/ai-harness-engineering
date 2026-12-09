---
title: "Loop engineering and eval-driven loops"
permalink: /sections/20-loop-engineering/
nav_order: 30
has_children: true
has_toc: false
last_updated: "2026-12-09"
---

{% include page_nav.html %}

# Loop engineering and eval-driven loops

Loop engineering is the design of the loops that run around a model. It decides what starts a run, what checks the result, and what happens to a result that fails. It also decides which changes are kept and where a person looks. An eval-driven loop is a loop in which a measured score, not an impression, decides whether a change is kept.

A model on its own answers one prompt. An agent is a model that calls tools in a loop until a task is done. Loop engineering adds further loops outside that one, so that the system checks its own work, runs without being asked, and improves from what it observes.

![Four nested rounded rectangles. The innermost is the agent loop: the model calls a tool, reads the result and decides the next call. Around it is the verification loop, where a grader checks the output and sends a failure back with feedback. Around that is the event-driven loop, where a schedule, a webhook or a message starts runs. The outermost is the hill-climbing loop, where traces and scores from many runs lead to a proposed change to the harness, which an eval gate keeps or reverts. A person sits on the right edge with an arrow into each loop, labelled approve, judge, release and promote.]({{ '/assets/images/20-loop-engineering/four-loops.svg' | relative_url }}){: style="width:100%"}

*Four stacked loops, after the frame in LangChain's "The Art of Loop Engineering". Each loop has its own trigger, its own check and its own human checkpoint. Diagram drawn for this page.*

The [loop visualization]({{ '/loop-visualization/' | relative_url }}) animates one eval-driven loop round by round, with a caption for each step.

## At a glance

| Idea | In one line | Go deeper |
|---|---|---|
| Start here | What a loop is, using only Claude Desktop or the Claude Code CLI | [Start here: loops without a custom harness]({{ '/sections/20-loop-engineering/beginner-on-ramp.html' | relative_url }}) |
| Inner and outer loops | The agent's tool loop, and the loops you build around it | [From prompts to context to loops]({{ '/sections/20-loop-engineering/from-prompts-to-loops.html' | relative_url }}) |
| Anatomy | Generator, graders, a keep-best ratchet, a budget, a stop rule, human checkpoints | [Anatomy of an eval-driven loop]({{ '/sections/20-loop-engineering/anatomy-of-an-eval-loop.html' | relative_url }}) |
| Graders | Deterministic checks first; model judges advisory until calibrated | [Graders and judges]({{ '/sections/20-loop-engineering/graders-and-judges.html' | relative_url }}) |
| Traps | A climbing score that stops tracking the quality you wanted | [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }}) |
| Self-improvement | Systems that rewrite their own prompts, code or harness | [Self-improving systems]({{ '/sections/20-loop-engineering/self-improving-systems.html' | relative_url }}) |
| Autonomy | Long runs with goals, budgets and a review cadence | [Long-running autonomy with a person in the loop]({{ '/sections/20-loop-engineering/long-running-autonomy.html' | relative_url }}) |
| Case studies | Document generation, this wiki, and an open-source eval engine | [Case studies]({{ '/sections/20-loop-engineering/case-studies.html' | relative_url }}) |

### Pages in this section

1. This overview: the four loops and why they matter.
2. [Start here: loops without a custom harness]({{ '/sections/20-loop-engineering/beginner-on-ramp.html' | relative_url }}): for readers who use Claude Desktop or the Claude Code CLI as installed.
3. [From prompts to context to loops]({{ '/sections/20-loop-engineering/from-prompts-to-loops.html' | relative_url }}): the inner tool loop, the outer loops, and how the focus of the work moved.
4. [Anatomy of an eval-driven loop]({{ '/sections/20-loop-engineering/anatomy-of-an-eval-loop.html' | relative_url }}): the seven parts every eval-driven loop needs.
5. [Graders and judges]({{ '/sections/20-loop-engineering/graders-and-judges.html' | relative_url }}): what checks the output, and how far to trust it.
6. [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }}): Goodhart's law, reward hacking, overfitting, negative controls and ablations.
7. [Self-improving systems]({{ '/sections/20-loop-engineering/self-improving-systems.html' | relative_url }}): prompt optimisation, evolutionary search, self-modifying agents, and where they break.
8. [Long-running autonomy with a person in the loop]({{ '/sections/20-loop-engineering/long-running-autonomy.html' | relative_url }}): goals, budgets and review cadence.
9. [Case studies]({{ '/sections/20-loop-engineering/case-studies.html' | relative_url }}): three loops from my own work, described in general terms.

## The four loops

LangChain's article "The Art of Loop Engineering" (Sydney Runkle, 2026) describes an agent system as loops stacked inside each other. Each outer loop treats the loop inside it as one step.

| Loop | Started by | Checked by | Sends back | A person |
|---|---|---|---|---|
| Agent loop | a prompt | the model reading each tool result | the next tool call | approves a sensitive tool call |
| Verification loop | the agent's finished output | a grader against a rubric | the failure, with feedback, for another attempt | grades work where the stakes are high |
| Event-driven loop | a schedule, a webhook or a message | whatever the run's own loops check | a new run | approves output before it reaches users |
| Hill-climbing loop | traces and scores from many runs | an analysis of what failed, then an eval | a proposed change to prompts, tools or the harness | approves the change before it is deployed |

### Example: one documentation agent, four loops

A team runs an agent that answers questions about its product documentation.

1. Agent loop: the agent searches the docs, reads two pages and writes an answer.
2. Verification loop: a script checks that every link in the answer resolves and that each quoted command appears in the docs. A broken link sends the answer back with the failing URL.
3. Event-driven loop: a new question in the support channel starts a run, so nobody invokes the agent by hand.
4. Hill-climbing loop: every week an analysis job reads the traces of failed answers. It finds that twelve failures came from one outdated page, and opens a change to the search tool's index. The change ships only after the question set scores at least as well as last week's.

## What the article leaves to you

The article names the loops and the human checkpoints. It does not say how to decide whether a change found by the hill-climbing loop is better than what it replaces. That decision needs three things the rest of this section covers:

- A fixed set of cases, run before and after the change, described in [Anatomy of an eval-driven loop]({{ '/sections/20-loop-engineering/anatomy-of-an-eval-loop.html' | relative_url }}).
- A grader whose own accuracy has been measured, described in [Graders and judges]({{ '/sections/20-loop-engineering/graders-and-judges.html' | relative_url }}).
- A keep-or-revert rule that refuses a change when any reliable case got worse, also in the anatomy page.

Without them, the person approving a change sees a diff and an argument, and no number.

## Related pages elsewhere on this site

| Page | Covers |
|---|---|
| [Hill-climbing and quality ratchets]({{ '/sections/10-orchestration/hill-climbing.html' | relative_url }}) | the basic climb, local maxima and a minimal ratchet script |
| [Goals and loops]({{ '/sections/10-orchestration/goals-and-loops.html' | relative_url }}) | `/goal`, Stop hooks and `/loop` in Claude Code |
| [Evaluating a harness change]({{ '/sections/16-logging-and-evaluation/evaluating-changes.html' | relative_url }}) | task sets, fair runs and reading a before-and-after result |
| [pass@k and pass^k]({{ '/sections/16-logging-and-evaluation/pass-at-k.html' | relative_url }}) | the arithmetic of repeated attempts |
| [The improvement loop]({{ '/sections/17-building-a-harness/reflexivity-loop.html' | relative_url }}) | turning friction into a harness change by hand |
| [Self-improving harness research]({{ '/sections/17-building-a-harness/self-improving-harnesses.html' | relative_url }}) | 2026 papers on automated harness changes |
| [Agent management science]({{ '/sections/21-agent-management-science/' | relative_url }}) | delegation, verification and flow, borrowed from management science |

## Pitfalls and lessons

| Pitfall | What happens | Instead |
|---|---|---|
| A loop with no grader | the agent retries until it says it is done, which is not the same as done | add a check that can fail, even a script that counts broken links |
| A hill-climbing loop with no fixed case set | each round is measured on different examples, so a score change has no single cause | freeze the cases and change only the harness |
| An analysis agent that merges its own changes | one bad diagnosis reaches every future run | it proposes; an eval and a person decide |
| A loop with no budget or stop rule | cost and time grow without a matching gain | set a round cap, a spend cap and a no-progress rule before the first round |

## Sources

- The four loops and their human checkpoints: Sydney Runkle, [The Art of Loop Engineering](https://www.langchain.com/blog/the-art-of-loop-engineering), LangChain blog, 2026-06-16. Verified 2026-12-09.
- An agent as a model using tools in a loop: Erik Schluntz and Barry Zhang, Anthropic, [Building effective agents](https://www.anthropic.com/research/building-effective-agents), 2024-12-19. Verified 2026-12-09.
- The documentation-agent example is illustrative, adapted from the article's own docs-agent example.

{% include page_nav.html %}
