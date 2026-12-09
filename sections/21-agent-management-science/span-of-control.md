---
title: "Span of control and coordinator structures"
parent: "Agent management science"
nav_order: 2
last_updated: "2026-12-09"
---

{% include page_nav.html %}

# Span of control and coordinator structures

Part of [Agent management science]({{ '/sections/21-agent-management-science/' | relative_url }}).

Span of control is the number of workers one manager directs. For agents, the span a coordinator can handle depends less on the number of workers than on how much their work overlaps. A worker on an isolated task, in its own copy of the code, costs the coordinator a roughly fixed amount. Workers that share files or depend on each other's output cost far more. Keep tasks independent and give each worker its own workspace. Add a layer of coordinators only when one coordinator's context or one person's review time runs out.

![A tree diagram. A person at the top briefs one coordinator agent. The coordinator briefs four worker agents, each in its own workspace with its own task. Each worker returns a report and a branch to the coordinator. The coordinator verifies each result and returns one summary to the person. A side note shows that workers on isolated tasks need no links between them, while workers on shared files need links between every pair.]({{ '/assets/images/21-agent-management-science/coordinator-workers.svg' | relative_url }}){: style="width:100%"}

*A coordinator over isolated workers. Diagram drawn for this page.*

## Contents
{: .no_toc .text-delta }

1. TOC
{:toc}

## Why span is limited

V. A. Graicunas argued in 1933 that a manager's burden grows much faster than the number of direct reports. The manager must also handle the relationships between them, and between groups of them. His count of relationships for n reports is n(2^(n-1) + n - 1). It grows exponentially because it counts the manager's relationship with every possible group of reports, and the number of groups doubles with each report added:

| Reports | Relationships |
|---|---|
| 2 | 6 |
| 4 | 44 |
| 6 | 222 |
| 8 | 1,080 |

The exact numbers are a model, and later writers disputed them. The point that survives is that the cost lies in the interactions, not in the count. Fred Brooks made the same point about software teams: n people have n(n-1)/2 pairwise channels, which is why adding people to a late project can make it later.

## What this means for agents

| If workers | The coordinator must | Cost grows |
|---|---|---|
| have isolated tasks in separate workspaces | brief each, verify each result | in proportion to the number of workers |
| share files | also merge their changes and resolve conflicts | with the number of pairs that touch the same files |
| depend on each other's output | also order the work and pass results along | with the length and width of the dependency chain |

The design rule follows: split work so tasks are independent, and give each worker its own copy of the repository. Git worktrees, one checkout per worker, do this for code. Then the coordinator's cost stays close to linear.

### Example: four workers, two ways

A coordinator has four documentation pages to write.

1. Split by page, each worker in its own worktree. Each worker writes one page. The coordinator checks four results and merges four branches that touch different files.
2. Split by concern: one worker writes text, one diagrams, one examples, one citations, all on the same four pages. Every page is touched by four workers. The coordinator spends its time on merge conflicts and on text that refers to changed diagrams.

The first split finishes faster with the same number of workers.

## The coordinator's own limit

A coordinator is an agent with a context window. Each worker's brief and report takes space in it. Two habits keep it from filling:

- Ask workers for short, structured reports: what changed, the evidence, what was not done. Keep full logs in files the coordinator reads only when a result looks wrong.
- Hand verification to a separate step, such as a test run or a reviewer agent, so the coordinator reads verdicts, not diffs.

When one coordinator still runs out, add a layer: a coordinator per area, each over its own workers, reporting to a top coordinator or to the person. Each layer adds a hand-off where detail can drop out, so add one only when needed.

## Patterns in practice

| Pattern | Shape | Good for |
|---|---|---|
| Orchestrator and workers | one coordinator splits a task, workers run in parallel, the coordinator combines | research, multi-file changes with independent parts |
| Pipeline | each agent hands its output to the next | writing, then reviewing, then testing |
| Peer sessions | several long-running sessions, each owning an area, coordinating by messages | ongoing work on several repositories |

Anthropic's account of its multi-agent research system describes the orchestrator-and-workers pattern: a lead agent plans, starts sub-agents with detailed task descriptions, and combines their findings. A 2025 study of failures in multi-agent systems (MAST) groups many observed failures under misalignment between agents. Examples are one agent ignoring another's output, or working from a different reading of the task. These are the interaction costs Graicunas described.

## Pitfalls

| Pitfall | What happens | Instead |
|---|---|---|
| Many workers on shared files | the coordinator spends its time merging | split by file or module; one workspace each |
| Long worker reports | the coordinator's context fills | short structured reports; logs in files |
| A layer per problem | detail drops out at each hand-off | add a layer only when one coordinator runs out |
| Counting workers as capacity | the bottleneck is review, not workers | see [Flow and throughput]({{ '/sections/21-agent-management-science/flow-and-throughput.html' | relative_url }}) |

## Sources

- The relationship count: V. A. Graicunas, "Relationship in Organization", 1933, reprinted in Luther Gulick and Lyndall Urwick (eds.), Papers on the Science of Administration, Institute of Public Administration, 1937. Verified 2026-12-09.
- Pairwise communication channels and adding people to a late project: Frederick P. Brooks Jr., The Mythical Man-Month: Essays on Software Engineering, Addison-Wesley, 1975. Verified 2026-12-09.
- The orchestrator-and-workers pattern: Anthropic, [How we built our multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system), 2025. Also Erik Schluntz and Barry Zhang, Anthropic, [Building effective agents](https://www.anthropic.com/research/building-effective-agents), 2024. Both verified 2026-12-09.
- Multi-agent failure taxonomy: Mert Cemri et al., [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657), 2025. Verified 2026-12-09.
- The four-page example is illustrative.

{% include page_nav.html %}
