---
title: "Merging at agent speed"
parent: "Shipping with agents"
nav_order: 3
last_updated: "2026-12-09"
---

{% include page_nav.html %}

# Merging at agent speed

Part of [Shipping with agents]({{ '/sections/22-shipping-with-agents/' | relative_url }}).

When many agents finish changes at once, the merge step decides how fast anything ships. A single person or coordinator who approves each merge becomes the slowest step in the whole system. This page follows one harness through three merge models: a coordinator who said "go" to every merge, a merge queue, and parallel self-merge with automatic safeguards. It ends with batching, the numbers worth watching, and the checks that stay in place whatever the model.

## Contents
{: .no_toc .text-delta }

1. TOC
{:toc}

## Why one approver becomes the bottleneck

Trunk-based development is the practice of merging small changes into one main branch at least daily, instead of keeping long-lived feature branches. It suits agents well: each change is small and each agent works from a fresh main. It also means a high merge rate, and every manual step in the merge path is multiplied by that rate.

Suppose a coordinator spends 3 minutes deciding each merge and 30 changes are ready in an hour. The coordinator needs 90 minutes of work per hour of arrivals. The queue grows without limit, whatever else improves. [Flow and throughput]({{ '/sections/21-agent-management-science/flow-and-throughput.html' | relative_url }}) gives the queueing theory: a step above full load never catches up.

## Three merge models

| Model | Who decides each merge | What it guarantees | What it cost here |
|---|---|---|---|
| A coordinator says go | one coordinator session, after its own final test run | the combined result was tested on one machine | a third of all waiting time was the line for that one test run |
| A merge queue | a service | each change is tested on top of main and the changes ahead of it | the queue's own test runs became the limit, on runners that were still being made reliable |
| Parallel self-merge | each session, for its own change | nothing on main is reverted, and what landed equals what was reviewed | relies on selected tests and a scheduled full run to catch interactions |

### The coordinator model

Every change on the main repository went through one coordinator. It built a trial merge, ran the tests, and sent the author a go-ahead bound to the exact commit. That run caught real failures: six in three days, two of them interactions between changes that merged cleanly as text. It also ran at most two test runs at a time on its own busy machine, so it became the line every change stood in.

### The merge queue

A merge queue takes ready changes and tests each one combined with the latest main and the changes ahead of it, then merges it if that combination passes. [Merge queue]({{ '/sections/13-code-review/merge-queue.html' | relative_url }}) describes how the harness ran one, using Mergify on its own runners, with readiness bound to one commit and a priority lane for fixes to a broken main. The harness chose a hosted queue over building its own because the free plan fit its scale.

### Parallel self-merge

The model in use since December 2026 drops the serial step entirely. Every session merges its own ready change, at the same time as every other session. Three automatic checks replace the person in the path:

1. A no-revert check before the merge. It compares the change against a freshly fetched main and refuses if the merge would undo anything already on main. It takes about 2.5 seconds.
2. An exact-head merge. The merge command names the commit that was tested, and the host refuses it if the branch has moved since.
3. A content check after the merge. The patch of the commit that landed must equal the patch of the reviewed change. A mismatch goes to the machine's coordinator at once.

Only the merge call itself is serialised, because concurrent merges contend for the lock on the main branch's ref; a lock error is retried. The tests are the change's own selected tests, never the whole suite. Interactions that selection misses are caught by the scheduled full run on main. [Testing at agent speed]({{ '/sections/22-shipping-with-agents/testing-at-agent-speed.html' | relative_url }}) covers both.

### Example: three sessions merge at once

```text
14:02:10 session A  no-revert check ok (2.4 s)  merge at head 3f9e1a2 ok  patch equal
14:02:11 session B  no-revert check ok (2.6 s)  merge: ref lock busy, retry  ok  patch equal
14:02:13 session C  no-revert check FAILED: would revert a line added by 3f9e1a2
14:02:13 session C  rebase onto new main, rerun selected tests, retry
```

Session C's branch was cut before A's change landed and touched the same lines. The check caught it before anything reached main.

## Batching and the backlog

A backlog of open pull requests is work in progress, and every open change can conflict with every other. The harness keeps it small with a few habits:

- Batch before you open. Fold small related changes into one pull request.
- Supersede your own older pull request with the new one, name it in the description, and close it.
- Put documentation-only changes into one docs batch and resolve their conflicts there.
- Rebase your own branch onto main and fix your own conflicts.
- A coordinator drains what is left, oldest first, with urgent fixes ahead of everything.

Priority rises with age, so an old change is never starved by a stream of new ones.

### The numbers to watch

Five numbers describe the backlog: the open count, the time from opening to merge, and the median, mean and maximum age of open pull requests. The aim is to keep each as low as possible. None is a target to stop at. Each drain pass posts them in one line, before and after:

```text
13:00Z open=41 median=6.2h mean=11.0h max=52h merged_24h=118 median_ttm=3.1h
13:40Z open=17 median=2.0h mean=4.4h max=26h merged_24h=142 median_ttm=2.8h
```

Time to merge is close to the "lead time for changes" in the DORA metrics, a set of four delivery measures from the DevOps Research and Assessment program. The other three are deployment frequency, change failure rate and time to restore service.

## What stays gated

Removing the person from routine merges does not remove every check. These stay in every model:

| Check | Why it stays |
|---|---|
| A secret scan | a leaked credential cannot be unmerged |
| A security read by a coordinator for changes to sensitive paths | authentication, sandboxing, guards and CI workflows change what every agent may do |
| Commit provenance trailers | each commit records which session and model wrote it |
| The exact-head pin | the tested commit is the merged commit |
| Drafts and explicit holds | the author or the owner can stop a change |
| Owner comments | a comment from the owner on a pull request must be answered before it merges |

The sensitive-path list lives in one configuration file, which the merge tool and the drain script both read, so there is one definition.

## Pitfalls

| Pitfall | What happens | Instead |
|---|---|---|
| A manual go for each merge | the queue grows faster than the person works | automatic checks; people review after |
| Merging by hand beside a queue | the queue's running candidates are built on a stale base | one merge route at a time |
| Many small open pull requests on the same files | conflicts multiply | batch and supersede |
| Only the open count tracked | old changes rot while the count looks fine | track median and maximum age too |
| No check after the merge | a wrong squash lands silently | compare the landed patch with the reviewed one |

## Sources

- Trunk-based development: Paul Hammant, [Trunk Based Development](https://trunkbaseddevelopment.com/). Verified 2026-12-09.
- The four DORA metrics: Nicole Forsgren, Jez Humble and Gene Kim, [Accelerate: The Science of Lean Software and DevOps: Building and Scaling High Performing Technology Organizations](https://itrevolution.com/product/accelerate/), IT Revolution, 2018. Verified 2026-12-09.
- Merge queues: GitHub, [Managing a merge queue](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-a-merge-queue), and Mergify, [Merge Queue](https://docs.mergify.com/merge-queue/), both also cited in [Merge queue]({{ '/sections/13-code-review/merge-queue.html' | relative_url }}). Verified 2026-12-09.
- Queues above full load: John D. C. Little, "A proof for the queuing formula: L = λW", Operations Research 9(3), 1961, [doi:10.1287/opre.9.3.383](https://doi.org/10.1287/opre.9.3.383). Verified 2026-12-09.
- The three merge models, the six caught failures, the 2.5-second check and the backlog numbers: the author's own harness, described conceptually. The transcripts are illustrative.

{% include page_nav.html %}
