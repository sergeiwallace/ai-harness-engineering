---
title: "Shipping with agents"
permalink: /sections/22-shipping-with-agents/
nav_order: 32
has_children: true
has_toc: false
last_updated: "2026-12-09"
---

{% include page_nav.html %}

# Shipping with agents

This section is about delivery: how a team of people and coding agents takes a piece of work from a task to merged, tested code on the main branch. Writing a change is now the cheap step. The expensive steps are the ones around it. Someone has to know who is doing what, test the change and merge it without breaking anyone else. Then someone cleans up, and a person needs to understand what shipped.

The pages come from one harness that runs many agent sessions at once, across several machines, on one large shared repository and many smaller ones. Each page names the problem, says what was built, and gives the numbers that were measured along the way. The industry practices behind each choice are cited where they exist.

![A left-to-right flow of one change. A task in a shared task store is claimed by a session. The session works in its own worktree and runs focused local checks. It pushes a branch and opens a pull request. Selected tests run, then a merge step checks that nothing on main is reverted and lands the change. Every machine follows the new main and installs it. Afterwards a person reads one review queue of what went live. Under the flow, three feedback arrows: a red test goes back to the session, a failed install pauses merging, and a review comment becomes a new task.]({{ '/assets/images/22-shipping-with-agents/delivery-path.svg' | relative_url }}){: style="width:100%"}

*One change from task to review. Each box is a page in this section. Diagram drawn for this page.*

## Pages in this section

1. This overview.
2. [Tasks, claims and handoffs]({{ '/sections/22-shipping-with-agents/tasks-claims-and-handoffs.html' | relative_url }}): one task store as the record of work, claiming, handoffs the receiver accepts, and routing work to the right session.
3. [CI for agent-written code]({{ '/sections/22-shipping-with-agents/ci-for-agent-code.html' | relative_url }}): what runs before a push, self-hosted runners, and the red check that nobody reads.
4. [Merging at agent speed]({{ '/sections/22-shipping-with-agents/merging-at-agent-speed.html' | relative_url }}): why one approver becomes the bottleneck, merge queues, parallel self-merge, batching and what stays gated.
5. [Testing at agent speed]({{ '/sections/22-shipping-with-agents/testing-at-agent-speed.html' | relative_url }}): selective tests, a shared test foundation, a test gate per session, and flaky tests.
6. [Isolation and cleanup]({{ '/sections/22-shipping-with-agents/isolation-and-cleanup.html' | relative_url }}): one worktree per session, and proving a worktree is merged before deleting it.
7. [Review after it is live]({{ '/sections/22-shipping-with-agents/review-after-live.html' | relative_url }}): cross-family review that informs without gating, and one review queue a person reads.

## Contents
{: .no_toc .text-delta }

1. TOC
{:toc}

## What changes when agents write the code

A small team of people ships a few changes a day. The usual tools fit that rate: a person reviews each pull request, a CI service runs the whole test suite, and somebody merges when the checks are green. Agents raise the rate by ten or twenty times, and each of those tools turns into a queue.

| Step | With a few people | With many agent sessions |
|---|---|---|
| Knowing who works on what | a stand-up and a board | dozens of sessions, some of them on other machines, starting and stopping all day |
| Running tests | the full suite on every pull request | the full suite takes longer than writing the change, and parallel runs overload the machine |
| Merging | the author merges after review | one person or coordinator merging in turn becomes the slowest step |
| Cleaning up | a few stale branches a month | hundreds of worktrees and branches a week |
| Understanding what shipped | you reviewed it | changes land faster than one person can read them |

The rest of this section takes those rows one at a time. [Flow and throughput]({{ '/sections/21-agent-management-science/flow-and-throughput.html' | relative_url }}) gives the theory behind the pattern: the slowest step sets the rate, and adding more agents only lengthens the queue in front of it.

## Example: where the time went

Over 93 pull requests in one week, the harness measured where each one spent its time between opening and merging. The merge itself was the smallest part.

| Part of the time | Share |
|---|---|
| The change was still being revised after the pull request opened | 49% |
| Waiting in line for the final test run | 35% |
| The final test run itself | 13% |
| Waiting for the go-ahead after the run | 3% |
| The merge command | 1% |

A third of all the time was a queue in front of one coordinator session. It ran every final test run on one machine, while a second machine sat mostly idle. The fixes on the following pages started from this table: they removed queues and policy waits first, and kept the test runs that had caught real failures.

## Principles that held up

- Measure each wait before you change anything. The table above changed the plan more than any design argument did.
- Remove manual steps from the merge path. A person or coordinator who says "go" for every merge is a queue with a human service time.
- Keep the checks that catch real failures, and run them where the capacity is.
- Prove before you delete. Cleanup runs unattended only when a program can show that nothing unique is lost.
- Review after it is live. A person reads what shipped and steers, instead of approving each change before it lands. [Splitting work between people and agents]({{ '/sections/21-agent-management-science/human-agent-teams.html' | relative_url }}) covers this split.

## Related pages elsewhere on this site

| Page | Covers |
|---|---|
| [Coordinating several sessions]({{ '/sections/09-session-coordination/' | relative_url }}) | messaging between sessions and owning shared actions |
| [Testing agent-written code]({{ '/sections/12-testing/' | relative_url }}) | entry-point tests, oracle integrity and regression tests |
| [Code review]({{ '/sections/13-code-review/' | relative_url }}) | review depth, cross-family review and the merge queue |
| [Harness subsystems as packages]({{ '/sections/23-harness-subsystems-as-packages/' | relative_url }}) | splitting the harness into public packages with private config |

## Sources

Each page lists its own sources. The overview draws on:

- The time breakdown over 93 pull requests: the author's own harness, measured over one week in late October and early November 2026, described here without its internal detail.
- The theory of constraints: Eliyahu M. Goldratt and Jeff Cox, The Goal, North River Press, 1984. Verified 2026-12-09.

{% include page_nav.html %}
