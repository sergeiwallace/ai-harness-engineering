---
title: "pass@k and pass^k"
parent: "Evaluating a harness change"
grand_parent: "Logging, observability and evaluation"
nav_order: 1
redirect_from:
  - /sections/16-logging-and-evaluation/advanced.html
last_updated: "2026-12-11"
---

{% include page_nav.html %}

# pass@k and pass^k

The reference for pass@k and pass^k: what each one counts, the arithmetic, and how to estimate both from your own runs.

**Key points**

- pass@k counts a task as solved if any of k attempts succeeds. pass^k counts it only if all k succeed.
- The same agent can look excellent under one and poor under the other.
- Pick the one that matches how you use the agent: retries with a check, or unattended.
- Estimate per task. A pooled success rate hides the hard tasks.

![Paired bars for a per-attempt success rate of 0.7. For k from 1 to 5, pass@k rises 0.70, 0.91, 0.97, 0.99, 1.00, while pass^k falls 0.70, 0.49, 0.34, 0.24, 0.17.]({{ '/assets/images/16-logging-and-evaluation/pass-at-k-two-stories.svg' | relative_url }}){: style="width:100%;max-width:72rem"}

*One agent, two stories. Retries make it look reliable; consistency requirements make it look fragile. Diagram drawn for this page.*

## Words on this page

| Word | Meaning |
|---|---|
| Attempt | one run of the agent on one task |
| k | how many attempts are counted together |
| p | the chance that one attempt succeeds |
| Independent | one attempt's result does not change another's |
| Pooled | runs from every task counted as one pile |
| Unattended | running with nobody checking each result |
| Harness | everything around the model: instructions, tools, checks and settings |
| Eval | a repeatable test that scores an output |
| Test suite | the set of automated tests for a piece of code |
| Patch | one proposed change to code |

Read more: [Evaluating a harness change]({{ '/sections/16-logging-and-evaluation/evaluating-changes.html' | relative_url }}), [Logging, observability and evaluation]({{ '/sections/16-logging-and-evaluation/' | relative_url }}).

## What the two measures count

An agent that runs the same task several times does not always get the same result, and two measures from Anthropic's eval guide describe repeated attempts.

| Measure | Solved when | Models the case where |
|---|---|---|
| pass@k | at least one of k attempts succeeds | you can try several times and keep the best, for example with a test that tells you which attempt worked |
| pass^k | every one of k attempts succeeds | the agent must get it right every time, for example a task that runs unattended every day |

Read more: [Repeated runs: pass@k and pass^k]({{ '/sections/24-evaluations/repeated-runs.html' | relative_url }}), [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents).

## Why it matters: which one to use

A change that raises pass@3 and lowers pass^3 made the agent more capable and less consistent, and whether that helps depends on which row describes how you run it.

| Measure | Use when | Example |
|---|---|---|
| pass@k | a check tells you which attempt worked, so you can keep the best | a test suite picks the passing patch out of three |
| pass^k | the agent runs unattended, or its first answer is trusted | a nightly job; a customer-facing agent |
| Both | comparing two harness versions | report both, side by side |

Read more: [Evaluating a harness change]({{ '/sections/16-logging-and-evaluation/evaluating-changes.html' | relative_url }}), [Repeated runs: which number to read]({{ '/sections/24-evaluations/repeated-runs.html' | relative_url }}#which-number-to-read).

## How it works: the arithmetic

If one attempt succeeds with probability p and attempts are independent, both measures follow from p, shown here for p = 0.7.

| k | pass@k = 1 - (1 - p)^k | pass^k = p^k |
|---|---|---|
| 1 | 0.70 | 0.70 |
| 2 | 0.91 | 0.49 |
| 3 | 0.97 | 0.34 |
| 4 | 0.99 | 0.24 |
| 5 | 1.00 (0.998) | 0.17 |

<details markdown="1">
<summary>What each formula says</summary>

```text
pass@k = 1 - (1 - p)^k      the chance that not all k attempts fail
pass^k = p^k                the chance that all k attempts succeed
```

</details>

Read more: [Repeated runs: the arithmetic]({{ '/sections/24-evaluations/repeated-runs.html' | relative_url }}#how-it-works-the-arithmetic).

## Estimating from your runs: two ways

Real attempts are not perfectly independent, so estimate from what you observe.

| Way | How | Good for |
|---|---|---|
| From an overall success rate | estimate p as c / n from n runs with c successes, then plug it into the formulas | quick, and good enough for a first reading |
| Per task, from that task's own runs | count subsets (smaller groups) of k runs, then average over tasks | closer to the truth for small samples |

<details markdown="1">
<summary>From n runs with c successes: a worked example</summary>

1. Estimate p as c / n.
2. Plug it into the formulas above.
   - 10 runs, 7 successes: p = 0.7, pass@3 = 0.97, pass^3 = 0.34.

</details>

<details markdown="1">
<summary>Directly, per task: the estimate and the code</summary>

With n runs per task (n at least k), you can estimate pass^k per task as the fraction of size-k subsets of the runs that are all successes, and pass@k as one minus the fraction that are all failures. Average over tasks.

```python
from math import comb

def pass_at_k(n, c, k):
    """At least one of k runs drawn from n (c successes) succeeds."""
    if n - c < k:
        return 1.0
    return 1 - comb(n - c, k) / comb(n, k)

def pass_hat_k(n, c, k):
    """All k runs drawn from n (c successes) succeed."""
    return comb(c, k) / comb(n, k)

print(pass_at_k(10, 7, 3), pass_hat_k(10, 7, 3))   # 0.992, 0.292
```

</details>

<details markdown="1">
<summary>Aside: why the per-task estimate differs from the formula</summary>

With 10 runs and 7 successes:

| Method | pass^3 |
|---|---|
| Formula, p = 0.7 | 0.343 |
| Subset estimate | 0.292 |

The subset estimate samples without replacement from the runs you actually have, which reads a small sample more closely. The gap shrinks as n grows.

</details>

Read more: [Evaluating Large Language Models Trained on Code](https://arxiv.org/abs/2107.03374), [Repeated runs: pass@k and pass^k]({{ '/sections/24-evaluations/repeated-runs.html' | relative_url }}).

## Average per task, not over the pooled runs

Tasks differ in difficulty, and pooling them hides it, as these two tasks, each run many times, show.

| Task | p | pass^3 |
|---|---|---|
| A, easy | 1.0 | 1.000 |
| B, hard | 0.4 | 0.064 |
| Mean of the per-task values | | 0.532 |
| From the pooled p of 0.7 | 0.7 | 0.343 |

<details markdown="1">
<summary>What the pooled figure hides</summary>

- The pooled figure says the agent gets three in a row about a third of the time.
- In fact it always succeeds on A and almost never on B.

Report per-task values, or their mean, and look at the hard tasks by name.

</details>

Read more: [Negative controls and ablations]({{ '/sections/24-evaluations/controls-and-ablations.html' | relative_url }}), [Evaluating a harness change: read the result]({{ '/sections/16-logging-and-evaluation/evaluating-changes.html' | relative_url }}#read-the-result).

## Choosing n and k

| Choice | Guidance |
|---|---|
| k | match it to the use: 1 for a single trusted answer, the retry budget for pass@k, the run length you need clean for pass^k (7 for a week of nightly runs) |
| n, runs per task | at least k; more runs give a steadier estimate, at the cost of a longer and more expensive evaluation |

Read more: [Evaluating a harness change: run fairly]({{ '/sections/16-logging-and-evaluation/evaluating-changes.html' | relative_url }}#run-fairly), [Spend tracking and budget checks]({{ '/sections/16-logging-and-evaluation/spend-and-budgets.html' | relative_url }}).

## Worked example: a nightly job

| Step | Value |
|---|---|
| Task | update a dependency report every night |
| Test runs | 20, of which 18 succeed: p = 0.9 |
| pass^7, a clean week | 0.9^7 = about 0.48 |
| Reading | a failure-free week is close to a coin flip |
| Fix in the system | the scheduler retries a failed run once and alerts on a second failure |

Read more: [Long-running autonomy]({{ '/sections/20-loop-engineering/long-running-autonomy.html' | relative_url }}), [Goals and loops]({{ '/sections/10-orchestration/goals-and-loops.html' | relative_url }}).

## Worked example: two harness versions

Version B improves both, but the reliability gain (pass^3 nearly doubles) is much larger than the capability gain, and for an unattended agent that is the number to report.

| | Version A | Version B |
|---|---|---|
| p per attempt | 0.6 | 0.75 |
| pass@3 | 0.94 | 0.98 |
| pass^3 | 0.22 | 0.42 |

Read more: [Evaluating a harness change]({{ '/sections/16-logging-and-evaluation/evaluating-changes.html' | relative_url }}), [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }}).

## In a chat app and in a coding agent

The same two questions apply whether you press regenerate in a chat app or a scheduler runs an agent for you.

| How you work | Measure that fits | Why |
|---|---|---|
| You regenerate an answer and keep the best one | pass@k | you are the check that tells which attempt worked |
| You rely on the first answer of a saved prompt | pass^k | the first answer is trusted |
| A coding agent retries until the tests pass | pass@k | the test suite picks the passing attempt |
| A scheduled agent runs every night | pass^k | it runs unattended |

Read more: [Harness habits in a chat app]({{ '/sections/19-chat-and-desktop-clients/harness-habits-in-a-chat-app.html' | relative_url }}), [Start here: loops without a custom harness]({{ '/sections/20-loop-engineering/beginner-on-ramp.html' | relative_url }}).

## What goes wrong

| What goes wrong | Why it misleads | Do this instead |
|---|---|---|
| Reporting pass@k for an agent that runs unattended | it looks more reliable than it is | use pass^k for that case |
| Computing pass^k from a pooled success rate | it hides the hard tasks | average per task |
| Runs that share state, such as a cache or a dirty working tree (files an earlier run changed and left behind) | they are not independent | start each run from a clean copy |
| Comparing pass@3 for one version with pass@5 for another | it mixes two values of k | fix k before the runs |

Read more: [Repeated runs: what goes wrong]({{ '/sections/24-evaluations/repeated-runs.html' | relative_url }}#what-goes-wrong), [Test tampering and oracle integrity]({{ '/sections/12-testing/oracle-integrity.html' | relative_url }}).

## Try it

{: .new-title }
> Try this Monday
>
> 1. Pick one prompt you reuse in Claude Desktop, claude.ai or Copilot Chat, and write one yes-or-no check for its answer.
> 2. Run it five times in fresh chats and mark each answer pass or fail.
> 3. Read the count twice: did any answer pass (pass@5), and did all five pass (pass^5)? Use the one that matches how you rely on the prompt.

## Next

- [Repeated runs: pass@k and pass^k]({{ '/sections/24-evaluations/repeated-runs.html' | relative_url }}): the talk version, with published results and repeated runs inside a loop.
- [Evaluating a harness change]({{ '/sections/16-logging-and-evaluation/evaluating-changes.html' | relative_url }}): the recipe these measures belong to.
- [Negative controls and ablations]({{ '/sections/24-evaluations/controls-and-ablations.html' | relative_url }}): checking that a gain is real.

## Sources

- pass@k, pass^k, capability and regression evals: Anthropic, [Anthropic, Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) (2026-01-09), verified 2026-11-08.
- The per-task pass@k estimator is the unbiased estimator introduced for code-generation evaluation in Chen et al., ["Evaluating Large Language Models Trained on Code"](https://arxiv.org/abs/2107.03374) (2021), not re-checked for this page. The pass^k analogue and the other formulas on this page are standard combinatorics.
- The chat-app comparison is this site's own.

{% include page_nav.html %}
