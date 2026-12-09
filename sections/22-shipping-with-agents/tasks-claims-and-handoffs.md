---
title: "Tasks, claims and handoffs"
parent: "Shipping with agents"
nav_order: 1
last_updated: "2026-12-09"
---

{% include page_nav.html %}

# Tasks, claims and handoffs

Part of [Shipping with agents]({{ '/sections/22-shipping-with-agents/' | relative_url }}).

When people and many agent sessions work on the same projects, the record of who does what has to live outside every conversation. A session's memory ends at compaction or exit, and a person cannot read twenty terminals. This page covers four practices. One task store is the only record, and work is claimed before it starts. A handoff counts only once the receiver accepts it, and each task is routed to the session best placed to do it.

## Contents
{: .no_toc .text-delta }

1. TOC
{:toc}

## One task store as the record

A task store is a database of work items, each with a status, a priority, an owner and links to other items. The harness uses [Beads](https://github.com/gastownhall/beads), an open-source issue tracker built for coding agents. Agents read and write it through its command-line tool. A separate web board, a different open-source project, shows the same data to the person.

The rule is that the task store is the only record. A session does not keep its own to-do list in a notes file, and the coding tool's built-in task list is turned off. Two records drift apart within a day, and then nobody knows which one is right.

What makes a store work for agents, rather than only for people:

| Property | Why agents need it |
|---|---|
| A command that lists work ready to start, as JSON | an agent picks its next task without a person choosing for it |
| An atomic claim | two sessions cannot both take the same task |
| Identifiers that do not collide across parallel branches | sessions in separate worktrees can create tasks at the same moment |
| Dependencies between tasks | "ready" means nothing it depends on is still open |
| A status for "blocked", with a reason | a blocked task says what would unblock it, so another session can act |

Beads gives each issue a hash identifier, so two sessions creating issues at once on different branches never pick the same one. It also offers configurable statuses, labels and due dates as ordinary fields.

### Example: a session's first minute

```text
$ bd ready --json -n 3
[{"id":"web-4f2a","title":"Export fails on empty report","priority":1},
 {"id":"web-9c1e","title":"Add retry to the upload client","priority":2},
 {"id":"web-77d0","title":"Rename the config loader","priority":3}]

$ bd update web-4f2a --claim
claimed web-4f2a
```

The session took the highest-priority ready task. A second session that runs the same claim a moment later is refused and moves to the next item.

## Lessons about the store itself

A shared store is shared state, and shared state fails in the ways distributed systems fail. Three lessons from running one store across several machines:

- Keep one copy authoritative. The harness once had both a live database and a whole-database export file in git, each treated as a source of truth. Merging one machine's live history with the remote produced 957 conflicting rows, most of them rows both sides had added. The fix was to make one copy canonical and the other a derived view.
- Keep identifiers inside the store's own rules. Short human-friendly numbers, such as `web-12`, were stored in a general-purpose field alongside each issue's hash identifier. Nothing enforced uniqueness on that field, so a collision could send an agent to update or close the wrong issue.
- Do not put a shared append-only file in every commit. A ledger file that the commit hook appended to on almost every commit made two unrelated pull requests conflict on that one file. One file per identifier removed the conflicts.

In the harness's own experience, the ready list stays useful only while open issues number a few hundred at most. That is a working limit, not a published one. The harness had nearly a thousand open tasks when it moved to Beads and triaged them during the move.

## Claim before you start

A claim marks a task as owned by one session and moves it to in progress. The harness applies three rules:

1. Every piece of running work has an in-progress task. That includes each sub-agent: a session that starts an agent files a child task for it and closes it when the agent's result is collected.
2. After every merge, a session lists its own in-progress tasks and closes the ones that are verifiably done.
3. A task moves to blocked only through a command that records why and what would unblock it, with a timestamp. A bare status change is refused by a hook.

The second rule catches the most common drift: work that shipped while its task still reads "in progress", so the board overstates what is running.

### Example: closing what shipped

```text
$ bd list --status in_progress --assignee export-session
web-4f2a  Export fails on empty report     in_progress
web-b310  Agent: regression test for export in_progress

$ bd close web-b310 --reason "test merged in the export fix"
$ bd close web-4f2a --reason "fix merged; export of an empty report returns a header row"
```

## Handoffs the receiver accepts

A handoff moves a task from one session to another. The sender often believes the handoff happened when it sent a message. The receiver may never have read it.

The harness counts a handoff only when the receiver replies that it has taken the task. Until then the task stays assigned to the sender, who still owns it. The sequence:

1. The sender writes a brief: the task, the evidence so far, what done looks like.
2. The sender sends it over a channel the receiver reads. [Message channels and fallbacks]({{ '/sections/09-session-coordination/message-channels.html' | relative_url }}) covers how to pick one.
3. The receiver replies "taken", with the task identifier.
4. Only then does the task's assignee change to the receiver.

A sender that changes the assignee first, and then sends a message nobody reads, has lost the task: the board says someone owns it, and nobody does.

## Routing work to the right session

With many sessions on several machines, the question "who should do this?" has a mechanical answer most of the time. The harness routes in a fixed order:

1. A live session dedicated to the task's repository.
2. A general-purpose worker session on the same machine group.
3. The session that received the request keeps it.

A session dedicated to a different project never takes the task, even when it is idle. Its context is about that other project, and the work would interrupt it. A small routing command answers the question from the list of live sessions, and the handoff tool refuses a target that does not match.

### Example: one request, three candidates

A person asks a coordinator to fix a broken link checker in a documentation repository.

| Candidate | Dedicated to | Idle | Chosen |
|---|---|---|---|
| A session on the documentation repository | that repository | no, mid-task | yes: it already has the context, and it queues the task after its current one |
| A general worker | nothing in particular | yes | second choice |
| A session on a data pipeline | another project | yes | never |

## Pitfalls

| Pitfall | What happens | Instead |
|---|---|---|
| A private to-do list beside the store | the two disagree, and the board misleads | one store, the built-in task list off |
| Assigning before the receiver accepts | a task with an owner nobody is | change the assignee after "taken" |
| Work with no in-progress task | the board shows less running than there is | a task for every running session and agent |
| Two authoritative copies of the store | conflicts on every sync | one canonical copy, other copies derived |
| An idle session takes unrelated work | its next real task starts with the wrong context | route by repository first |

## Sources

- Beads, its issue tracker and command-line tool: Steve Yegge and contributors, [Beads - A memory upgrade for your coding agent](https://github.com/gastownhall/beads), 2025, also cited in [Compaction and context]({{ '/sections/11-context-window/compaction.html' | relative_url }}). Verified 2026-12-09. The web board is a separate project and is not cited here.
- The limit of a few hundred open issues: the harness's own experience, not a published limit.
- The conflict count, the identifier collision and the ledger file: the author's own harness, described conceptually.

{% include page_nav.html %}
