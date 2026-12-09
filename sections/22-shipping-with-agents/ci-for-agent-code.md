---
title: "CI for agent-written code"
parent: "Shipping with agents"
nav_order: 2
last_updated: "2026-12-09"
---

{% include page_nav.html %}

# CI for agent-written code

Part of [Shipping with agents]({{ '/sections/22-shipping-with-agents/' | relative_url }}).

Continuous integration, or CI, is the practice of merging every change into a shared main branch often, with an automated build and test run on each one. With agents, the question is not whether to have CI but where each check runs. Some checks belong on the agent's own machine before a push, some on shared runners after it, and some on a schedule. This page covers that split, what it takes to run your own runners, and the most expensive failure in CI: a red check that nobody reads.

## Contents
{: .no_toc .text-delta }

1. TOC
{:toc}

## Three places a check can run

| Where | When | What runs there | Why there |
|---|---|---|---|
| The agent's machine, before a push | every push | lint, formatting, a secret scan, the tests the change selects | the agent sees the failure while it still has the context to fix it |
| Shared runners, on the pull request | every pull request | the same selected tests on a clean checkout, and checks the local machine cannot run | a clean machine catches "works on mine" |
| Shared runners, on a schedule | twice a day on a pinned commit of main | the whole suite, slow tests and tests that need a machine to themselves | catches what selection missed, without holding any one change |

The rule of thumb is that a check runs as early as it can give a trustworthy answer. A secret scan before the push stops the secret from ever reaching the remote. The whole suite on every pull request holds every merge for its full run time, so it moves to the schedule. [Testing at agent speed]({{ '/sections/22-shipping-with-agents/testing-at-agent-speed.html' | relative_url }}) covers how the selected tests are chosen.

### Example: one push

```text
$ git push
pre-push: ruff check ............ ok
pre-push: ruff format --check ... ok
pre-push: secret scan ........... ok
pre-push: selected tests ........ 14 files, 212 passed in 41 s
pushed wt/export-fix -> origin
```

The agent waits under a minute. The pull request then runs the same 14 files on a clean runner, and the full suite runs at the next scheduled time.

## Self-hosted runners

A runner is the machine that executes CI jobs. Hosted runners are rented by the minute from the CI provider. Self-hosted runners are your own machines, registered with the provider, which send jobs to them.

The harness moved to self-hosted runners for cost: agents run far more jobs than a small team, and per-minute billing grew with them. Self-hosting brings its own work:

| Concern | What the harness does |
|---|---|
| A runner must not starve the machine's interactive sessions | each runner runs in a resource-limited control group with a low CPU weight, so it yields to people and agents and uses idle capacity freely |
| A job must not leak into the next one | the direction chosen is ephemeral runners: each registration takes one job and is replaced after it |
| Maintenance must not cut running jobs | draining a runner stops new registrations and waits for the current job; it never kills it |
| The runner's credentials must stay out of jobs | registration tokens are minted by a separate privileged step and never handed to sessions or jobs |
| Which work a runner may take | each repository carries a work class, such as general or personal-only, and a runner accepts only the classes its machine may run |

A control group, or cgroup, is a Linux kernel feature that limits and weights the CPU, memory and I/O a group of processes may use. A limit set this way costs nothing while the runner is idle.

### Example: a drain that does not cut a job

A runner is busy with a 20-minute test job when maintenance starts.

1. The maintenance tool marks the runner's slot as draining and records that on disk, so a reboot remembers it.
2. The runner finishes its current job. Nothing signals or stops it.
3. The ephemeral registration exits after its one job, and no replacement is created while the slot drains.
4. The tool checks that no process is left in the runner's control group, then reports the slot drained.

## A red check that nobody reads

A check that fails all the time stops carrying information. People learn to merge past it, and the next real failure looks the same as the hundred before it.

When the harness first read its self-hosted CI history closely, it found:

| Reading over about two days | Value |
|---|---|
| Runs created | 300 |
| Runs that succeeded | 0 |
| Runs cancelled | 218 |
| Runs still queued or pending | 79 |
| Runs in progress | 1, started about 23 hours earlier |

Three separate faults produced that table. A runner's listener had stalled with one job held. Older pending runs were being cancelled because the provider keeps only one pending run per concurrency group. And the full suite failed the same environment-specific tests on every branch. Nobody had noticed, because every merge was being decided by a local test run instead.

The repair order was fixed by the evidence: make the runners pick up jobs and go green first, and only then add more runners. Adding runners to a stalled pool adds more stalled runners.

Practices that keep a check meaningful:

- Treat a check that is always red as broken, and fix or remove it the same day.
- Keep a list of known failures, each with a task to fix it, so a new failure stands out from the known ones.
- Alert on "no successful run in N hours", not only on a failed run.
- Make one check the deciding one for a merge, and make sure it runs.

## Pitfalls

| Pitfall | What happens | Instead |
|---|---|---|
| The whole suite on every pull request | every merge waits for the slowest run | selected tests on pull requests, the whole suite on a schedule |
| More runners before the first one works | more capacity in a stalled pool | make one runner reliable, then scale |
| A check people merge past | the real failure hides among false ones | fix or delete it; track known failures |
| Long-lived runners shared between jobs | one job's leftovers affect the next | ephemeral runners, one job each |
| Self-hosted runners on a public repository | a stranger's pull request can run code on your machine | GitHub advises against it; use hosted runners there |

## Sources

- Continuous integration as a practice: Martin Fowler, "Continuous Integration", martinfowler.com, revised 2024, [martinfowler.com/articles/continuousIntegration.html](https://martinfowler.com/articles/continuousIntegration.html). Not re-checked for this version.
- One pending run per concurrency group: [GitHub Actions docs: Control the concurrency of workflows and jobs](https://docs.github.com/en/actions/writing-workflows/choosing-what-your-workflow-does/control-the-concurrency-of-workflows-and-jobs), read 2026-11-02 by the harness's own design work. Not re-checked for this version.
- Ephemeral self-hosted runners and the security warning for public repositories: [GitHub Actions docs: Self-hosted runners](https://docs.github.com/en/actions/hosting-your-own-runners/managing-self-hosted-runners/about-self-hosted-runners). Not re-checked for this version.
- cgroup v2 CPU weight and memory limits: [Linux kernel documentation: Control Group v2](https://docs.kernel.org/admin-guide/cgroup-v2.html), read 2026-11-02 by the harness's own design work. Not re-checked for this version.
- The run counts and the drain sequence: the author's own harness, described conceptually. The push transcript is illustrative.

{% include page_nav.html %}
