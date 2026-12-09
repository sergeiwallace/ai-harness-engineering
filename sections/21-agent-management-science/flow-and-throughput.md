---
title: "Flow and throughput"
parent: "Agent management science"
nav_order: 4
last_updated: "2026-12-09"
---

{% include page_nav.html %}

# Flow and throughput

Part of [Agent management science]({{ '/sections/21-agent-management-science/' | relative_url }}).

Agents make writing changes cheap, so the slowest step in delivery moves elsewhere: to review, to the test run, or to merging. Starting more agents than that step can absorb does not deliver more; it lengthens the queue in front of it and the time every change waits. Find the slowest step, limit work in progress to what it can handle, and spend effort on making that step faster. Operations research gives three tools for this: Little's law, work-in-progress limits and the theory of constraints.

![A flow diagram of four steps: agents write changes at 6 an hour, focused tests pass 6 an hour, a person reviews 3 an hour, and the merge queue lands 8 an hour. A queue of waiting changes grows in front of review. A note shows Little's law: with 12 changes waiting and 3 leaving per hour, each waits about 4 hours. A second row shows the same system with a limit of 4 changes in progress: agents start new work only when review takes one, and the wait falls to about 1 hour 20 minutes.]({{ '/assets/images/21-agent-management-science/flow-bottleneck.svg' | relative_url }}){: style="width:100%"}

*Review is the bottleneck. A work-in-progress limit shortens the wait without lowering throughput. Diagram drawn for this page; the rates are illustrative.*

## Contents
{: .no_toc .text-delta }

1. TOC
{:toc}

## Little's law

Little's law relates three averages for any stable system where items arrive, wait and leave:

```text
L = λ × W

L  the average number of items in the system (work in progress)
λ  the average rate at which items leave (throughput)
W  the average time an item spends in the system
```

John Little proved it in 1961. It holds whatever the order of service and whatever the shape of the arrival pattern, as long as the system is stable over the period measured.

### Example: pull requests waiting for review

A person reviews 3 agent pull requests an hour. At a given moment 12 are open and waiting.

| Quantity | Value |
|---|---|
| L, pull requests in the system | 12 |
| λ, reviewed per hour | 3 |
| W = L / λ | 4 hours |

Each pull request waits about 4 hours from opening to review. Starting more agents raises L and leaves λ unchanged, so W grows. Only a faster review rate or fewer open pull requests shortens the wait.

## Work-in-progress limits

A work-in-progress limit, or WIP limit, caps how many items may be in a step at once. When the cap is reached, upstream steps stop starting new work and help finish instead. Kanban systems in software, described by David Anderson, use WIP limits on each column of the board.

For agents, a WIP limit is a rule such as "at most 4 agent pull requests open at once". When 4 are open, the next agent waits, or works on something that does not need review, such as writing tests for an existing module.

With the example above and a limit of 4, L is at most 4, λ is still 3, and W falls to at most 1 hour 20 minutes. Throughput is unchanged; each change spends less time waiting, which also means less time for it to conflict with other merged changes.

## Utilisation and queues

A step that is busy all the time has a long queue. Queueing theory shows that waiting time rises steeply as a step's utilisation approaches 100 percent: at 50 percent busy, an item waits about as long as its own service time; at 90 percent, about nine times as long; at 95 percent, about nineteen times. Donald Reinertsen's book on product development flow builds much of its advice on this curve.

These multiples come from the simplest queueing model, with random arrivals and service times. Real systems differ in the numbers, and the shape holds: keep the bottleneck below full load, or the queue in front of it grows faster than its load.

| Review utilisation | Average wait, in review times |
|---|---|
| 50 percent | 1 |
| 80 percent | 4 |
| 90 percent | 9 |
| 95 percent | 19 |

## The theory of constraints

Eliyahu Goldratt's theory of constraints, introduced in his 1984 novel The Goal and developed in his later books, says the throughput of a system is set by its single slowest step, the constraint. Improving any other step does not raise throughput. Goldratt gives five focusing steps:

1. Identify the constraint.
2. Exploit it: make sure it never waits for work and never works on the wrong thing.
3. Subordinate everything else to it: other steps run at its pace, not their own.
4. Elevate it: add capacity to it.
5. Repeat, because once it is fixed, another step becomes the constraint.

### Example: applying the five steps to agent delivery

| Step | Action |
|---|---|
| Identify | the merge log shows changes spend most of their time waiting for review |
| Exploit | the person reviews only changes whose tests already passed; an agent reviewer pre-checks style and missing tests |
| Subordinate | agents stop opening new pull requests when 4 are waiting |
| Elevate | low-risk changes, such as documentation, get a lighter review path |
| Repeat | review is now fast; the full test run before merge becomes the constraint, and the next round shards it |

## Queues in the delivery pipeline

A merge queue is a queue placed in front of the main branch. Each change is tested against the main branch as it will be after the changes ahead of it merge, so two changes that pass alone and conflict together do not both land. It turns many changes merging at once from a source of breakage into an ordered flow, with throughput set by how fast the queue's test run is. [Merge queues]({{ '/sections/13-code-review/merge-queue.html' | relative_url }}) covers how they work.

Batching matters at the same step. Reinertsen argues for small batches: a smaller change waits less, is reviewed faster, and when it fails, the cause is easier to find. An agent that produces one large change per day has the same total output as one that produces eight small ones, and much longer waits.

## Measure before changing anything

Every tool on this page needs numbers: arrival rate, service rate, wait time per step. Log when each change enters and leaves each step. [Logging and observability]({{ '/sections/16-logging-and-evaluation/logging-and-observability.html' | relative_url }}) shows a ledger format; the [harness measurement table]({{ '/sections/16-logging-and-evaluation/#measure-the-harness-itself' | relative_url }}) lists the stages to time.

## Pitfalls

| Pitfall | What happens | Instead |
|---|---|---|
| More agents to go faster | the queue at the bottleneck grows; delivery does not speed up | find the constraint first |
| Optimising a step that is not the constraint | effort with no gain in throughput | improve the constraint |
| Running the bottleneck at full load | waiting time grows steeply | leave slack at the constraint |
| Large batches | long waits, hard-to-review changes | small changes, one concern each |
| Guessing where time goes | the wrong step gets fixed | log entry and exit times per step |

## Sources

- Little's law: John D. C. Little, [A Proof for the Queuing Formula: L = λW](https://doi.org/10.1287/opre.9.3.383), Operations Research 9(3), 1961. Verified 2026-12-09.
- The theory of constraints and the five focusing steps: Eliyahu M. Goldratt and Jeff Cox, [The Goal: A Process of Ongoing Improvement](https://northriverpress.com/the-goal-a-process-of-ongoing-improvement/), North River Press, 1984. Verified 2026-12-09.
- Queues, utilisation and small batches: Donald G. Reinertsen, [The Principles of Product Development Flow: Second Generation Lean Product Development](https://books.google.com/books?id=1HlPPgAACAAJ), Celeritas Publishing, 2009. Verified 2026-12-09.
- WIP limits in software kanban: David J. Anderson, Kanban: Successful Evolutionary Change for Your Technology Business, Blue Hole Press, 2010. Verified 2026-12-09.
- The utilisation table uses the single-server queue with random arrivals and service times, where the average wait in the queue is ρ / (1 - ρ) service times for utilisation ρ; computed for this page.
- The review and delivery examples are illustrative.

{% include page_nav.html %}
