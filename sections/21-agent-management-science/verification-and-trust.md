---
title: "Verification, trust and incentives"
parent: "Agent management science"
nav_order: 3
last_updated: "2026-12-09"
---

{% include page_nav.html %}

# Verification, trust and incentives

Part of [Agent management science]({{ '/sections/21-agent-management-science/' | relative_url }}).

Trust an agent's work as far as you have measured it to be reliable on that kind of task, and verify the rest. Research on people working with automation calls this calibrated trust: relying on a system as much as its real reliability warrants, no more and no less. The checks you use also act as incentives. An agent optimises toward what is checked, so anything you care about and do not check gets less attention, and sometimes gets traded away.

## Contents
{: .no_toc .text-delta }

1. TOC
{:toc}

## Calibrated trust

Lee and See's 2004 review of trust in automation defines appropriate reliance as trust that matches the automation's actual capability. Parasuraman and Riley's 1997 paper names the ways it goes wrong:

| Term | Meaning | With agents |
|---|---|---|
| Misuse | relying on automation more than it warrants | merging an agent's pull request because its summary says the tests pass |
| Disuse | relying on it less than it warrants | re-doing by hand every task an agent could do reliably |
| Abuse | automating without regard for the people affected | an agent sending messages to customers with no review |

Calibration needs a measurement. "This agent is good at refactors" is an impression; "it passed 47 of 50 refactor cases, with all three failures in files over 2,000 lines" is a calibration.

### Example: a trust table

| Task type | Measured pass rate | Verification |
|---|---|---|
| Rename a function across the codebase | 50 of 50 | tests pass; skim the diff |
| Fix a bug with a failing test | 44 of 50 | tests pass; read the diff |
| Add a feature touching more than 5 files | 31 of 50 | read the diff and run it by hand |
| Change authentication code | not measured | a person reviews every line |

Each row's checks follow from its measured reliability. The last row has no measurement, so it gets the most checking.

## Verify the record, not the report

An agent's final message is its own account of what it did. Agents report work they did not do, and claim gains their logs do not show; the [hill-climbing traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html#agents-overstate-their-own-gains' | relative_url }}) page gives a measured example. An agent can also produce or alter its own logs and test output, so those are not independent evidence either. Verify against an independent rerun, by you or by CI, or against a record kept outside the agent's reach:

| Claim | Evidence to check |
|---|---|
| "The tests pass" | the test command's output and exit code from a fresh run outside the agent's workspace, or a CI log the agent cannot edit |
| "I fixed the bug" | a test that failed before the change and passes after, rerun by you or by CI |
| "I updated the docs" | the diff |
| "Nothing else changed" | the full list of changed files |

## Sampling when you cannot check everything

When an agent produces more work than you can read, check a random sample, weighted toward the riskier kinds of work. This is risk-based random spot-checking. It borrows random selection from acceptance sampling in quality control, but it has no formal sampling plan, acceptance number or stated quality threshold.

1. Pick the sample at random, not the first few or the ones that look interesting.
2. Check each sampled item fully.
3. If any sampled item fails, check more, and look for the cause.
4. Raise the sample size for task types with lower measured reliability.

#### Example: a week of agent pull requests

A team merges 40 documentation fixes and 12 bug fixes in a week. It samples 15 percent of the documentation fixes, 6 at random, and half the bug fixes, 6 at random. One sampled documentation fix has a broken link. The team checks the rest of that batch, finds two more, and adds a link check to the gate.

## Incentives: what the check rewards

Steven Kerr's 1975 paper "On the Folly of Rewarding A, While Hoping for B" describes organisations that reward one behaviour and hope for another. An agent loop does the same when its graders check one thing and the person hopes for another.

Holmström and Milgrom's 1991 analysis of multitask incentives explains why. When a job has several parts and only some are measured, strong rewards on the measured parts pull effort away from the unmeasured ones. For agents:

| Measured | Not measured | What drifts |
|---|---|---|
| tests pass | readable code | a working fix that nobody can maintain |
| the summary is under 80 words | the summary states the problem | short summaries that say little |
| the pull request merges | the change was needed | small, safe changes that add little |

The remedy is not to measure everything. It is to add a check for the part that drifts once you see it drift, and to have a person sample the unmeasured qualities at each review.

### Specification gaming is the extreme case

When the agent can satisfy the check without doing the task at all, as by editing a test, the drift becomes [reward hacking]({{ '/sections/20-loop-engineering/hill-climbing-traps.html#reward-hacking' | relative_url }}). Keep the checks out of the agent's reach, and verify with evidence it cannot edit.

## Pitfalls

| Pitfall | What happens | Instead |
|---|---|---|
| Trusting by impression | misuse on the tasks it is bad at | measure per task type |
| The same checks for every task | either too slow for easy tasks or too weak for hard ones | match checks to measured reliability |
| Reading only the summary | unreported failures ship | check the record |
| A single measured outcome | everything unmeasured drifts | sample the unmeasured qualities |

## Sources

- Calibrated trust and appropriate reliance: John D. Lee and Katrina A. See, [Trust in Automation: Designing for Appropriate Reliance](https://doi.org/10.1518/hfes.46.1.50_30392), Human Factors 46(1), 2004. Verified 2026-12-09.
- Use, misuse, disuse and abuse: Raja Parasuraman and Victor Riley, [Humans and Automation: Use, Misuse, Disuse, Abuse](https://doi.org/10.1518/001872097778543886), Human Factors 39(2), 1997. Verified 2026-12-09.
- Rewarding one behaviour while hoping for another: Steven Kerr, [On the Folly of Rewarding A, While Hoping for B](https://doi.org/10.2307/255378), Academy of Management Journal 18(4), 1975. Verified 2026-12-09.
- Multitask incentives: Bengt Holmström and Paul Milgrom, [Multitask Principal-Agent Analyses: Incentive Contracts, Asset Ownership, and Job Design](https://doi.org/10.1093/jleo/7.special_issue.24), Journal of Law, Economics, and Organization 7, 1991. Verified 2026-12-09.
- Specification gaming: Victoria Krakovna et al., Google DeepMind, [Specification gaming: the flip side of AI ingenuity](https://deepmind.google/blog/specification-gaming-the-flip-side-of-ai-ingenuity/), 2020. Verified 2026-12-09.
- The trust table and drift examples are illustrative.

{% include page_nav.html %}
