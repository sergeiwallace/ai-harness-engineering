---
title: "Testing at agent speed"
parent: "Shipping with agents"
nav_order: 4
last_updated: "2026-12-09"
---

{% include page_nav.html %}

# Testing at agent speed

Part of [Shipping with agents]({{ '/sections/22-shipping-with-agents/' | relative_url }}).

When agents write most of the code, tests are both the main check on correctness and the main cost in the delivery path. A large suite that took ten minutes for one developer takes hours when twenty sessions run it on one machine. This page covers what made testing fast enough without making it weaker. Tests are chosen from the change, and a shared test foundation keeps parallel runs safe. One gate per session admits runs by measured load, and an old failure is told apart from a new one.

[Testing agent-written code]({{ '/sections/12-testing/' | relative_url }}) covers what a good test checks. This page is about running tests at scale.

## Contents
{: .no_toc .text-delta }

1. TOC
{:toc}

## Behaviour first, so fewer tests carry more

A behaviour-first test drives the code through the entry point a user or caller touches, such as a command, a route or a page, and checks what they would see. A function-level test checks one internal function. Agents write function-level tests by default, because they are easy to produce and always pass on the code just written.

The harness's rule is that tests derive from the acceptance criteria in the plan, one test per criterion, through the real entry point. A function-level test needs a stated reason. This keeps the suite smaller for the same coverage of what the code is for, and every test it does run means something. [Testing at the real entry point]({{ '/sections/12-testing/entry-point-testing.html' | relative_url }}) has a worked example.

## Tests chosen from the change

Test selection runs only the tests a change can affect. [Selective tests on pull requests]({{ '/sections/12-testing/#selective-tests-on-pull-requests' | relative_url }}) describes the selector. Three measured lessons from running one:

| What was measured | What it showed | What changed |
|---|---|---|
| A documentation-only push waited 88 s for a slot, then spent 190 s collecting 56,775 tests, and ran 0 of its 24 selected files before its 600 s budget ran out | the test runner was collecting the whole suite before running any selected test | collection now covers only the files the selection depends on, and a change with no code skips it |
| One change to a core module selected 1,788 of 2,354 test files: 52,318 cases in 6 hours 19 minutes | a shared module is a hub, and a change to it selects nearly everything | a change over a size limit is refused with three choices: split it, repair the selector, or ask the owner |
| A three-file change ran 1,154 cases, and 43% of them came from an "always run" list | lists of tests to run on every change grow quietly | every always-run entry needs a reason, and each test's duration is recorded |

### Example: a refused hub change

```text
$ git push
selected tests: conftest.py changed; selection covers about 2,606 test files
REFUSED: this change selects nearly the whole suite.
  1. split it so each part selects a bounded set
  2. repair the selector so it maps the change to the tests it affects
  3. ask the owner of the shared fixture to decide
```

A conftest file holds fixtures that pytest shares across many test files, which is why a change to one reaches so far.

## A shared test foundation

A test foundation is a small library and plugin that every repository's tests use, so the same safety rules apply everywhere. The harness keeps its foundation as a separate package inside the repository, ready to split out. It provides two things the merge path depends on.

The first is a parallel-safety contract. A test that needs the machine to itself carries a `serial` marker. Examples are a test that binds a fixed port, runs a system service, or reads the real home directory. The plugin watches for those actions at run time, through Python's audit hooks, and fails any unmarked test that does one. A run with no serial tests can share the machine with other runs; one with serial tests takes an exclusive slot for that part.

The second is selection by import closure. The selector builds a reverse import graph of the whole tree, including the implicit edges pytest adds through shared fixture files and plugins. A change then selects every test whose imports reach it, however indirectly. Each test plan records the set of paths it depends on. When another change merges, a waiting run is cancelled only if the merged change touches that set.

### Example: a merge that no longer cancels a docs run

| Event | Before the closure | After |
|---|---|---|
| A docs change waits for its test run | waiting | waiting, depends on 3 paths |
| An unrelated code change merges | the docs run is cancelled and starts again | the merged files share no path with the 3, so the run continues |

Before this change, one code merge once voided four documentation runs of about 25 minutes each.

## One test gate per session

A test gate is the check a change must pass before it is pushed. On a shared machine, a gate also has to decide when a run may start. The harness uses two controls.

1. A machine-wide pool of test slots. A heavy run takes a slot; a run that needs the machine to itself takes the whole pool. A run that cannot get a slot within its time limit reports "waiting", not "failed".
2. Admission by measured stall, not by load. Before a parallel test run, the session asks a small command, `machine-contention` in this harness, whether the machine is contended. The command reads Linux pressure-stall information, which reports the share of time every runnable task was stalled on CPU, memory or I/O. It answers HOLD only when that stall is high over both the last minute and the last five minutes.

Load average alone is a poor signal. One reading on a 16-core machine showed a load of 17.7 with no CPU stall and 3% I/O stall: busy, but nobody was waiting. A rule keyed on load would have held every launch.

```bash
machine-contention admit && pytest -n 8 tests/test_export.py
```

The `&&` matters. The command exits 2 on HOLD, so pytest does not start. A version that only prints the verdict and always exits 0 does not stop anything; a hook refuses pytest chained behind it.

## Telling an old failure from a new one

A flaky test passes and fails on the same code. A test that already fails on main is an inherited failure. Both make a red result ambiguous, and an agent faced with an ambiguous red either edits the test or stops.

| Kind of red | How the harness tells | What happens |
|---|---|---|
| Known failure on main | it is on a list of known failures, each with a task to fix it | does not block; the task owner fixes it |
| Inherited from the base | the gate reruns the failing test at the merge base, in a temporary worktree | if it fails there too, it is reported as inherited and does not block |
| New failure | it passes at the base and fails on the change | blocks the push |
| Flaky | it passes on a plain rerun | recorded; repeated flakes become a task |

Any session that meets a red test, old or new, fixes it in its own commit, or files a task when the fix is out of proportion. Calling a failure "pre-existing" requires rerunning it at the base commit first. Large end-to-end tests flake more often than small ones: Google reported in 2016 that about 16% of its tests showed some flakiness.

## Pitfalls

| Pitfall | What happens | Instead |
|---|---|---|
| Collecting the whole suite before a small selection | minutes of overhead on every push | collect only what the selection depends on |
| An always-run list with no owner | it grows until it dominates small changes | a reason per entry, durations recorded |
| A shared resource used by an unmarked test | parallel runs break each other at random | a serial marker, enforced at run time |
| Gating test runs on load average | idle slots on a busy but healthy machine | gate on measured stall |
| Treating every red as new | agents edit tests to get past old failures | rerun at the base; keep a known-failure list |

## Sources

- Linux pressure-stall information: Johannes Weiner, [PSI - Pressure Stall Information](https://docs.kernel.org/accounting/psi.html), Linux kernel documentation, 2018. Verified 2026-12-09.
- Python audit hooks: Steve Dower, [Python Runtime Audit Hooks (PEP 578)](https://peps.python.org/pep-0578/), 2019. Verified 2026-12-09.
- Flaky tests at Google: John Micco, Google, [Flaky Tests at Google and How We Mitigate Them](https://testing.googleblog.com/2016/05/flaky-tests-at-google-and-how-we.html), Google Testing Blog, 2016. Verified 2026-12-09.
- The measured pushes, the hub change, the always-run share and the load reading: the author's own harness, measured in November 2026 and described conceptually. The transcripts are illustrative.

{% include page_nav.html %}
