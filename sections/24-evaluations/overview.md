---
title: "Evaluations"
permalink: /sections/24-evaluations/
nav_order: 30.5
has_children: true
has_toc: false
last_updated: "2026-12-11"
---

{% include page_nav.html %}

# Evaluations

An evaluation, or eval, is a repeatable test that scores an output. This section covers how to build one you can trust: the case set, the graders, model judges, repeated runs and the controls that prove a grader works. [Loop Engineering]({{ '/sections/20-loop-engineering/' | relative_url }}) covers the loops that use them to decide which change to keep.

![Forty fixed cases: thirty development cases the loop tunes against and ten held-out cases it never sees.]({{ '/assets/images/24-evaluations/case-set.svg' | relative_url }}){: style="width:100%"}

*A case set with held-out cases. Diagram drawn for this page.*

## At a glance

| Topic | In one line | Page |
|---|---|---|
| Case sets | fixed inputs, each with a known way to judge it, split into development and held-out cases | this page |
| Graders | deterministic checks first, a model judge only where code cannot check | [Graders: deterministic first]({{ '/sections/24-evaluations/graders.html' | relative_url }}) |
| Model judges | advisory until calibrated against human labels; known biases and fixes | [Model judges and how to trust them]({{ '/sections/24-evaluations/model-judges.html' | relative_url }}) |
| Repeated runs | pass@k when one success is enough, pass^k when every run must work | [Repeated runs: pass@k and pass^k]({{ '/sections/24-evaluations/repeated-runs.html' | relative_url }}) |
| Controls | a known-bad candidate, a null change and ablations | [Negative controls and ablations]({{ '/sections/24-evaluations/controls-and-ablations.html' | relative_url }}) |
| Benchmarks | public suites saturate; your own case set predicts better | [Benchmarks and saturation]({{ '/sections/24-evaluations/benchmarks.html' | relative_url }}) |

## The case set

A case is one input plus a way to judge its output. A case set is frozen: nobody edits it during a climb, because a change to the cases changes the score for reasons unrelated to the candidate.

Split it in two:

| Split | Used for | Who may see it |
|---|---|---|
| Development | scoring each round | the loop and the generator's failure reports |
| Held out | confirming a kept candidate, each round or at the end | only the ratchet's check; the generator sees at most a generic revert notice |

A candidate that climbs on the development cases and stays flat on the held-out cases has learned the development cases, not the task.

Tell the generator nothing about the held-out results beyond keep or revert. If it learns which held-out cases failed, it can tune to them, and they stop being held out. A held-out set checked every round still leaks a little through which candidates survive. Refresh it between climbs.

## Run each case more than once

Agents give different results on the same input. One run per case measures luck. Run each case several times, and read the results with [pass@k and pass^k]({{ '/sections/16-logging-and-evaluation/pass-at-k.html' | relative_url }}). Three runs per case is enough to flag an unstable case during a climb. It is weak evidence that a case is reliable, as the table below shows.

This page uses two views of a case, and keeps them apart:

| View | A case counts when | Used for |
|---|---|---|
| Capability | at least 2 of its 3 runs pass | the development score, which the climb tries to raise |
| Reliable | all k of its k runs passed at baseline, the pass^k view | the regression guard: the ratchet reverts a candidate that breaks one |

A pass count also bounds how reliable a case is. Assume the runs are independent trials with a fixed failure probability. If a case passed all k runs, the one-sided 95 percent upper confidence limit on its failure rate is 1 - 0.05^(1/k). Agent runs that share a cache, a seed or a flaky service are correlated, and then the true limit is higher.

| Passed in a row | One-sided 95 percent upper confidence limit on the failure rate |
|---|---|
| 3 of 3 | 63 percent |
| 10 of 10 | 26 percent |
| 29 of 29 | 10 percent |
| 59 of 59 | 5 percent |

Three clean runs is a weak claim. State the bound with the result.

## Related pages

- [Anatomy of an eval-driven loop]({{ '/sections/20-loop-engineering/anatomy-of-an-eval-loop.html' | relative_url }}): where the evaluation sits in one round of the loop.
- [Evaluating a harness change]({{ '/sections/16-logging-and-evaluation/evaluating-changes.html' | relative_url }}): the same ideas applied to a change in your own harness.


{% include page_nav.html %}
