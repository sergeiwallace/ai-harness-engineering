---
title: "Agent management science"
permalink: /sections/21-agent-management-science/
nav_order: 31
has_children: true
has_toc: false
last_updated: "2026-12-09"
---

{% include page_nav.html %}

# Agent management science

Running several AI agents is a management problem. You hand work to someone who knows less about your goals than you do. You check results you cannot fully observe, and you keep work moving through a limited supply of review time. Economics, organization theory and operations research have studied each of these for decades, and their results transfer to agents with few changes. This section takes five of those results and shows what each means for briefs, coordinator structures, verification, throughput and the split of work between people and agents.

![A table-like diagram with five rows. Each row pairs a management problem with the concept that addresses it and what it means for agents. Delegating with hidden information pairs with the principal-agent problem and means a brief with the goal, the limits and the evidence of done. Too many direct reports pairs with span of control and means a coordinator over a small number of workers. Checking unobservable work pairs with trust calibration and means verification matched to the agent's measured reliability. Rewarding the measurable pairs with multitask incentives and means checks on what the grader leaves out. Work piling up pairs with Little's law and the theory of constraints and means limiting work in progress at the slowest step, usually review.]({{ '/assets/images/21-agent-management-science/problems-and-concepts.svg' | relative_url }}){: style="width:100%"}

*Five management problems, the concept from the literature that addresses each, and what it means for agents. Diagram drawn for this page.*

## At a glance

| Problem | Concept | Go deeper |
|---|---|---|
| The agent does not know what you know | principal-agent problems, specification | [Delegation and briefs]({{ '/sections/21-agent-management-science/delegation-and-briefs.html' | relative_url }}) |
| One coordinator cannot track many workers | span of control | [Span of control and coordinator structures]({{ '/sections/21-agent-management-science/span-of-control.html' | relative_url }}) |
| You cannot watch every step | verification, trust calibration, incentives | [Verification, trust and incentives]({{ '/sections/21-agent-management-science/verification-and-trust.html' | relative_url }}) |
| Work piles up waiting for review | Little's law, work-in-progress limits, the theory of constraints | [Flow and throughput]({{ '/sections/21-agent-management-science/flow-and-throughput.html' | relative_url }}) |
| Deciding what a person does and what an agent does | comparative advantage, levels of automation | [Splitting work between people and agents]({{ '/sections/21-agent-management-science/human-agent-teams.html' | relative_url }}) |

### Pages in this section

1. This overview.
2. [Delegation and briefs]({{ '/sections/21-agent-management-science/delegation-and-briefs.html' | relative_url }}): what a principal needs to tell an agent, and why a brief is a contract.
3. [Span of control and coordinator structures]({{ '/sections/21-agent-management-science/span-of-control.html' | relative_url }}): how many workers one coordinator can manage, and when to add a layer.
4. [Verification, trust and incentives]({{ '/sections/21-agent-management-science/verification-and-trust.html' | relative_url }}): how much to check, and how a measure shapes what gets done.
5. [Flow and throughput]({{ '/sections/21-agent-management-science/flow-and-throughput.html' | relative_url }}): queues, work-in-progress limits, the bottleneck and merge queues.
6. [Splitting work between people and agents]({{ '/sections/21-agent-management-science/human-agent-teams.html' | relative_url }}): who decides, who builds, who reviews.

## Why management ideas transfer

Three properties of human organizations are also properties of agent systems.

| Property | In a team of people | In a team of agents |
|---|---|---|
| Information is split | the manager knows the goal; the worker knows the details of the task | the person knows the goal; the agent sees only its brief and the files it reads |
| Effort is hard to observe | a manager sees outcomes, not every hour of work | a coordinator sees a final report, not every tool call |
| Attention is limited | a manager can follow only so many reports | a coordinator's context window and a person's review time are both finite |

The differences matter too. An agent does not have career interests, so incentive problems show up as specification gaming rather than shirking. A suitably instrumented harness can retain an agent's tool calls and their results, so verification can read that record instead of trusting the report. The trace still has to be checked for completeness, because reasoning the harness does not record, missing telemetry and editable logs all leave gaps. And agents are cheap to start, so the limit is almost never the number of workers; it is review capacity.

## Example: one evening with five agents

A person starts five agents on five bugs at 18:00.

1. Two briefs were vague. Those agents fix a different bug than the one meant, and the person rewrites the briefs. [Delegation and briefs]({{ '/sections/21-agent-management-science/delegation-and-briefs.html' | relative_url }}).
2. By 19:00 five pull requests wait for review, and the person reviews one every 20 minutes. The last waits until 20:40. [Flow and throughput]({{ '/sections/21-agent-management-science/flow-and-throughput.html' | relative_url }}).
3. One pull request passes its tests because the agent changed the test. [Verification, trust and incentives]({{ '/sections/21-agent-management-science/verification-and-trust.html' | relative_url }}).

These examples mainly expose management failures rather than model limits, and each has a known remedy.

## Related pages elsewhere on this site

| Page | Covers |
|---|---|
| [Agent profiles, sub-agents and delegation]({{ '/sections/08-delegation/' | relative_url }}) | the mechanics of starting and briefing sub-agents |
| [Coordinating several sessions]({{ '/sections/09-session-coordination/' | relative_url }}) | messaging, locks and shared ownership between sessions |
| [Merge queues]({{ '/sections/13-code-review/merge-queue.html' | relative_url }}) | how a queue lands many changes without breaking the main branch |
| [Human gates, decisions and alignment]({{ '/sections/14-human-gates/' | relative_url }}) | which acts a person must approve |
| [Loop engineering and eval-driven loops]({{ '/sections/20-loop-engineering/' | relative_url }}) | measuring and improving agent work with evals |

## Sources

Each page lists its own sources. The overview draws on:

- The principal-agent problem and agency costs: Michael C. Jensen and William H. Meckling, [Theory of the Firm: Managerial Behavior, Agency Costs and Ownership Structure](https://doi.org/10.1016/0304-405X%2876%2990026-X), Journal of Financial Economics 3(4), 1976. Verified 2026-12-09.
- Little's law: John D. C. Little, [A Proof for the Queuing Formula: L = λW](https://doi.org/10.1287/opre.9.3.383), Operations Research 9(3), 1961. Verified 2026-12-09.
- The evening example is illustrative.

{% include page_nav.html %}
