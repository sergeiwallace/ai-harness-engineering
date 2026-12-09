---
title: "Merge queue"
parent: "Code review"
nav_order: 4
last_updated: "2026-12-09"
---

{% include page_nav.html %}

# Merge queue
{: .no_toc }

A merge queue is a service that merges changes one candidate at a time. Each ready change joins the queue, is tested on top of the latest main branch and every change queued ahead of it, and merges once that combined candidate passes. When many agents finish at once, it replaces the person or coordinator session who would otherwise decide what merges next.

This page covers:

1. what the queue does with a ready change
2. why readiness belongs to one exact commit
3. a worked example with a red candidate
4. the priority lane, pauses and the fallback route
5. pitfalls.

[Review rounds and stop rules]({{ '/sections/13-code-review/review-loops.html' | relative_url }}) covers the review a change passes before it is ready. [Testing agent-written code]({{ '/sections/12-testing/' | relative_url }}) covers which tests the candidate runs.

![A flow of one change through the queue. A ready change, marked ready on one exact commit, joins the queue, where a priority label goes first. The queue builds a candidate from main, the changes ahead and this change, and runs the selected tests on it. Green squashes the change onto main. Red sends it back to the author, and the changes behind it are retested. A new push leaves the queue until the change is marked ready again.]({{ '/assets/images/13-code-review/merge-queue.svg' | relative_url }}){: style="width:100%"}

*One change through the queue. Green merges it; red sends it back and retests the changes behind it.*

<details markdown="1">
<summary>Contents of this page</summary>

* TOC
{:toc}

</details>

## Why agents need a queue

Two branches that pass their tests alone can fail together. One renames a function; the other adds a caller of the old name. Each branch is green, and `main` is red once both land.

The usual fixes each have a cost when agents produce the changes:

| Approach | What it costs with many agents |
|:--|:--|
| Each author merges when its own tests pass | Nobody tests the combination, so `main` breaks |
| One person or coordinator session merges in turn | Every merge waits for that one actor, who becomes the slowest step |
| The queue builds and tests the combination | A service does the waiting and the testing; no actor is in the merge path |

## What the queue does

1. The author marks the change ready. Readiness is a status on one exact commit, set only after the author's own tests passed on that commit.
2. The queue checks its entry conditions: the change targets `main`, has no conflict, carries the ready status, and has no do-not-merge label.
3. It builds a candidate: the latest `main`, plus every change queued ahead, plus this change.
4. It runs the selected tests on the candidate.
5. If they pass, it squashes the change onto `main`.
6. If they fail, it drops the change, reports the failing check on it, and retests the changes behind it without it.

### Readiness belongs to one commit

A label such as "ready to merge" stays on a pull request when the author pushes again. If the label is what queues the change, the new commit enters the queue on the strength of tests that ran on the old one.

The fix is to make readiness a status on the commit itself:

| Event | Label as readiness | Status on the commit as readiness |
|:--|:--|:--|
| Author's tests pass, change marked ready | Queued | Queued |
| Author pushes a fix afterwards | Still queued, untested | Leaves the queue: the new commit has no status |
| Author's tests pass on the new commit | No change | Marked ready again, queued |

A label added by hand, without the status, queues nothing.

## Worked example: three changes, one red

Three agents finish within a few minutes. The queue holds them in order:

```text
queue:  A (export fix)   B (rename helper)   C (new report)
```

1. Candidate 1 is `main + A`. Its selected tests pass, and A merges.
2. Candidate 2 is `main + A + B`. A test that reads the renamed helper fails. B is dropped and its author gets the failing check.
3. Candidate 3 is `main + A + C`, built without B. Its tests pass, and C merges.
4. B's author fixes the missed caller and pushes. The new commit has no ready status, so it is not in the queue until its own tests pass and it is marked ready again.

```text
candidate main+A       selected tests: pass   -> A merged
candidate main+A+B     selected tests: FAIL   -> B dropped, author notified
candidate main+A+C     selected tests: pass   -> C merged
```

No person or coordinator chose the order or ran a merge command. The only person-shaped step left is B's author fixing B.

## The priority lane

A change that fixes a red `main` should not wait behind ten feature changes. A priority label moves it to the front of the queue. Keep the label for that kind of change:

- a fix for a failure on `main`, which every other candidate would otherwise hit
- an urgent operational fix, such as one that frees a full disk.

A priority change does not interrupt candidates already running; it goes next.

## Changes that select nearly everything

The candidate runs only the tests the combined change can affect. A change to a shared test fixture or the test runner's configuration can select nearly the whole suite. The queue refuses such a change with a named choice:

1. Split the change so each part selects a bounded set.
2. Repair the selector, so the change maps to the tests it really affects.
3. Ask the owner to decide.

It never falls back to running everything on the candidate: whole-suite runs belong to a scheduled run on `main`. [Testing agent-written code]({{ '/sections/12-testing/#selective-tests-on-pull-requests' | relative_url }}) covers selection and that scheduled run, which catches what selection misses.

## Pauses and freezes

Sometimes nothing should merge: during a release freeze, after a merge whose result does not match what was tested, or when an install of the merged change failed on a machine.

- Each reason is its own pause cause, set and cleared by its owner.
- Clearing one cause never clears another. A freeze that expires leaves a mismatch pause in place.
- One program reconciles the queue's paused state with the set of causes. A pause reason it did not write is treated as a fault, and the queue stays paused.

A paused queue keeps its order. Running checks stop and restart when it resumes.

## The fallback route

A queue is a service, and services go down. Keep the previous merge route installed behind one configuration switch:

1. Pause the queue and confirm the pause took effect.
2. Flip the switch, so the old route may merge again.
3. Merge through the old route until the queue is back.
4. Flip the switch back and mark each waiting change ready again.

Only one route may merge at a time. Every merge tool reads the switch when it runs, so a second route cannot publish while the queue owns `main`.

## Pitfalls

| Pitfall | Why it bites | Fix |
|:--|:--|:--|
| A label as the readiness signal | A new push keeps the label and skips its tests | A status on the exact commit |
| Merging by hand beside the queue | Every running candidate is now built on a stale base | One route at a time, enforced by a switch every merge tool reads |
| Running the full suite on a hub change to get it through | It holds the queue for hours | Split it, repair the selector, or ask the owner |
| Raising every concurrency setting at once | You cannot tell which change helped or hurt | One change per measured interval |
| Unpausing by hand | Another cause, such as a mismatch, is released with it | Clear only your own cause |

## From my harness

| Mechanism | Layer | What it does |
|:--|:--|:--|
| A merge queue (Mergify) on self-hosted runners | 4 | Tests each candidate and squashes the change once it passes |
| A ready command | 2 | Checks the author's local verdict on the head commit, then sets the ready status on that commit |
| A merge-authority switch | 3 | Every merge tool reads it at call time and refuses unless it is the current route |
| A pause controller | 3 | Holds one owned cause per pause reason and alone changes the queue's paused state |
| A follow timer on every machine | 2 | Moves each machine's main checkout to the new `main`, installs when needed, and checks the merged result matches what was tested |

To start: turn on your Git host's merge queue for one repository, require one check on the candidate, and stop merging by hand.

Since December 2026 the busiest repository in my harness no longer merges through the queue. Its candidate test runs became the slowest step, so each session merges its own ready change in parallel. A no-revert check, the exact-head pin and a patch comparison after the merge take the queue's place. The scheduled full run on `main` catches what selection misses. [Merging at agent speed]({{ '/sections/22-shipping-with-agents/merging-at-agent-speed.html' | relative_url }}) describes that model. The queue design on this page still fits a repository whose candidate runs are fast compared with its merge rate.

## Sources

- [GitHub docs: Managing a merge queue](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-a-merge-queue), read 2026-12-02: required checks run on the change applied to the latest target branch, and a change whose checks fail is removed from the queue.
- [Mergify docs: Merge queue](https://docs.mergify.com/merge-queue/), read 2026-12-02: each queued change is tested on top of the ones ahead of it against the latest main, with priority rules and a pause.
- The readiness status, the pause causes, the fallback switch and the worked example: from the author's own harness, described conceptually. The transcripts are illustrations written for this page.

{% include page_nav.html %}
