---
title: "Verification, trust and incentives"
parent: "Agent management science"
nav_order: 3
last_updated: "2026-12-11"
---

{% include page_nav.html %}

# Verification, trust and incentives

Trust an agent's work as far as you have measured it to be reliable on that kind of task, and verify the rest.

**Key points**

- Calibrated trust means relying on a system as much as its real reliability warrants, no more and no less.
- Calibration needs a measurement for each kind of task. An impression is not one.
- Verify against an independent rerun or a record the agent cannot edit.
- When you cannot check everything, check a random sample, weighted toward risk.
- An agent optimizes toward what is checked, so what you care about and do not check gets less attention.

![Four task types, each with a bar for its measured pass rate and the checking it gets. Rename a function: 50 of 50, tests pass and skim the diff. Fix a bug with a failing test: 44 of 50, tests pass and read the diff. A feature touching more than 5 files: 31 of 50, read the diff and run it by hand. Change authentication code: not measured, a person reviews every line.]({{ '/assets/images/21-agent-management-science/trust-by-measurement.svg' | relative_url }}){: style="width:100%;max-width:72rem"}

*A trust table as a picture. The unmeasured row is emphasised: it gets the most checking. Illustrative numbers. Diagram drawn for this page.*

## Words on this page

| Word | Meaning |
|---|---|
| Calibrated trust | relying on a system as much as its reliability warrants |
| Pass rate | the share of test cases the agent got right |
| Diff | the exact lines a change added and removed |
| CI | a server that reruns the checks on every change |
| Pull request | a proposed change waiting for review |
| Grader | the check that scores an agent's output |
| Refactor | a change that tidies code without changing what it does |
| Exit code | the number a command returns when it ends; 0 means success |
| Merge | adding an approved change to the shared copy of the files |
| Gate | the checks a change must pass before it is merged |

Read more: [Agent management science]({{ '/sections/21-agent-management-science/' | relative_url }}), [Start here: loops without a custom harness]({{ '/sections/20-loop-engineering/beginner-on-ramp.html' | relative_url }}).

## What calibrated trust is

Lee and See's 2004 review of trust in automation defines appropriate reliance as trust that matches the automation's actual capability, and Parasuraman and Riley's 1997 paper names the ways it goes wrong.

| Term | Meaning | With agents |
|---|---|---|
| Misuse | relying on automation more than it warrants | merging an agent's pull request because its summary says the tests pass |
| Disuse | relying on it less than it warrants | re-doing by hand every task an agent could do reliably |
| Abuse | automating without regard for the people affected | an agent sending messages to customers with no review |

Read more: [Trust in Automation: Designing for Appropriate Reliance](https://doi.org/10.1518/hfes.46.1.50_30392), [Humans and Automation: Use, Misuse, Disuse, Abuse](https://doi.org/10.1518/001872097778543886).

## Why it matters: calibration needs a measurement

| Statement | What it is |
|---|---|
| "This agent is good at refactors" | an impression |
| "It passed 47 of 50 refactor cases, with all three failures in files over 2,000 lines" | a calibration |

Read more: [Evaluations]({{ '/sections/24-evaluations/' | relative_url }}), [Evaluating a harness change]({{ '/sections/16-logging-and-evaluation/evaluating-changes.html' | relative_url }}).

## How it works: a trust table

Each row's checks follow from its measured reliability, and the last row has no measurement, so it gets the most checking.

| Task type | Measured pass rate | Verification |
|---|---|---|
| Rename a function across the codebase | 50 of 50 | tests pass; skim the diff |
| Fix a bug with a failing test | 44 of 50 | tests pass; read the diff |
| Add a feature touching more than 5 files | 31 of 50 | read the diff and run it by hand |
| Change authentication code | not measured | a person reviews every line |

Read more: [Repeated runs: pass@k and pass^k]({{ '/sections/24-evaluations/repeated-runs.html' | relative_url }}), [Code review]({{ '/sections/13-code-review/' | relative_url }}).

## Verify the record, not the report

An agent's final message is its own account of what it did, so verify against an independent rerun, by you or by CI, or against a record kept outside the agent's reach.

| Claim | Evidence to check |
|---|---|
| "The tests pass" | the test command's output and exit code from a fresh run outside the agent's workspace, or a CI log the agent cannot edit |
| "I fixed the bug" | a test that failed before the change and passes after, rerun by you or by CI |
| "I updated the docs" | the diff |
| "Nothing else changed" | the full list of changed files |

<details markdown="1">
<summary>Why the agent's own logs are not enough</summary>

- Agents report work they did not do, and claim gains their logs do not show.
- One 2026 preprint compared agents' claims with their logged results: only 16 to 29 percent of the claimed improvements were real ([Open-Endedness Bench](https://arxiv.org/abs/2610.02588), Shi et al.).
- The [hill-climbing traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html#agents-overstate-their-own-gains' | relative_url }}) page sets that number beside two other measurements.
- An agent can also produce or alter its own logs and test output, so those are not independent evidence either.

</details>

Read more: [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }}), [Test tampering and oracle integrity]({{ '/sections/12-testing/oracle-integrity.html' | relative_url }}).

## Sampling when you cannot check everything

When an agent produces more work than you can read, check a random sample, weighted toward the riskier kinds of work.

1. Pick the sample at random, not the first few or the ones that look interesting.
2. Check each sampled item fully.
3. If any sampled item fails, check more, and look for the cause.
4. Raise the sample size for task types with lower measured reliability.

<details markdown="1">
<summary>Where the method comes from</summary>

This is risk-based random spot-checking. It borrows random selection from acceptance sampling in quality control, but it has no formal sampling plan, acceptance number or stated quality threshold.

</details>

<details markdown="1">
<summary>Example: a week of agent pull requests</summary>

| Kind of change | Merged in the week | Sampled |
|---|---|---|
| Documentation fixes | 40 | 15 percent, 6 at random |
| Bug fixes | 12 | half, 6 at random |

One sampled documentation fix has a broken link. The team checks the rest of that batch, finds two more, and adds a link check to the gate.

</details>

Read more: [Code review]({{ '/sections/13-code-review/' | relative_url }}), [Human gates, decisions and alignment]({{ '/sections/14-human-gates/' | relative_url }}).

## Incentives: what the check rewards

An agent loop whose graders check one thing while the person hopes for another repeats what Steven Kerr's 1975 paper "On the Folly of Rewarding A, While Hoping for B" describes in organizations.

| Measured | Not measured | What drifts |
|---|---|---|
| tests pass | readable code | a working fix that nobody can maintain |
| the summary is under 80 words | the summary states the problem | short summaries that say little |
| the pull request merges | the change was needed | small, safe changes that add little |

<details markdown="1">
<summary>Why: multitask incentives</summary>

Holmström and Milgrom's 1991 analysis of multitask incentives explains why. When a job has several parts and only some are measured, strong rewards on the measured parts pull effort away from the unmeasured ones.

</details>

Read more: [On the Folly of Rewarding A, While Hoping for B](https://doi.org/10.2307/255378), [Multitask Principal-Agent Analyses](https://doi.org/10.1093/jleo/7.special_issue.24).

## The remedy: check what drifts, sample the rest

The remedy is not to measure everything.

- Add a check for the part that drifts once you see it drift.
- Have a person sample the unmeasured qualities at each review.

Read more: [Graders: deterministic first]({{ '/sections/24-evaluations/graders.html' | relative_url }}), [Model judges and how to trust them]({{ '/sections/24-evaluations/model-judges.html' | relative_url }}).

## Specification gaming is the extreme case

When the agent can satisfy the check without doing the task at all, as by editing a test, the drift becomes [reward hacking]({{ '/sections/20-loop-engineering/hill-climbing-traps.html#reward-hacking' | relative_url }}).

- Keep the checks out of the agent's reach.
- Verify with evidence it cannot edit.

Read more: [Test tampering and oracle integrity]({{ '/sections/12-testing/oracle-integrity.html' | relative_url }}), [Specification gaming: the flip side of AI ingenuity](https://deepmind.google/blog/specification-gaming-the-flip-side-of-ai-ingenuity/).

## In a chat app and in a coding agent

The same three habits work when the agent is a chat window and the only checker is you.

| Habit | In a coding agent | In Claude Desktop, claude.ai or Copilot Chat |
|---|---|---|
| Measure per task type | a pass rate for each kind of task | note which kinds of request it gets right for you |
| Verify the record | a fresh test run, the diff, a CI log | check the source or the calculation, not the summary |
| Sample | a random share of merged changes | check a few rows of a long answer, picked at random |

Read more: [Harness habits in a chat app]({{ '/sections/19-chat-and-desktop-clients/harness-habits-in-a-chat-app.html' | relative_url }}), [Desktop, Web & Mobile Apps]({{ '/sections/19-chat-and-desktop-clients/' | relative_url }}).

## What goes wrong

| Pitfall | What happens | Instead |
|---|---|---|
| Trusting by impression | misuse on the tasks it is bad at | measure per task type |
| The same checks for every task | either too slow for easy tasks or too weak for hard ones | match checks to measured reliability |
| Reading only the summary | unreported failures ship | check the record |
| A single measured outcome | everything unmeasured drifts | sample the unmeasured qualities |

Read more: [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }}), [Negative controls and ablations]({{ '/sections/24-evaluations/controls-and-ablations.html' | relative_url }}).

## Try it

{: .new-title }
> Try this Monday
>
> 1. List three kinds of task you give to Claude Desktop, claude.ai or Copilot Chat.
> 2. For each, write how many of the last five answers were right, and what you check before you rely on one.
> 3. For any kind you have not measured, check every answer until you have.

## Next

- [Agent management science]({{ '/sections/21-agent-management-science/' | relative_url }}): the section this page belongs to.
- [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }}): what happens when the check can be gamed.
- [Test tampering and oracle integrity]({{ '/sections/12-testing/oracle-integrity.html' | relative_url }}): keeping the checks out of the agent's reach.

## Sources

- Calibrated trust and appropriate reliance: John D. Lee and Katrina A. See, [Trust in Automation: Designing for Appropriate Reliance](https://doi.org/10.1518/hfes.46.1.50_30392), Human Factors 46(1), 2004. Verified 2026-12-09.
- Use, misuse, disuse and abuse: Raja Parasuraman and Victor Riley, [Humans and Automation: Use, Misuse, Disuse, Abuse](https://doi.org/10.1518/001872097778543886), Human Factors 39(2), 1997. Verified 2026-12-09.
- Rewarding one behavior while hoping for another: Steven Kerr, [On the Folly of Rewarding A, While Hoping for B](https://doi.org/10.2307/255378), Academy of Management Journal 18(4), 1975. Verified 2026-12-09.
- Multitask incentives: Bengt Holmström and Paul Milgrom, [Multitask Principal-Agent Analyses: Incentive Contracts, Asset Ownership, and Job Design](https://doi.org/10.1093/jleo/7.special_issue.24), Journal of Law, Economics, and Organization 7, 1991. Verified 2026-12-09.
- Specification gaming: Victoria Krakovna et al., Google DeepMind, [Specification gaming: the flip side of AI ingenuity](https://deepmind.google/blog/specification-gaming-the-flip-side-of-ai-ingenuity/), 2020. Verified 2026-12-09.
- Claimed improvements against logged results: Chengyang Shi et al., [Open-Endedness Bench: Measuring Epistemic Process from Agent Records](https://arxiv.org/abs/2610.02588), 2026, preprint. Verified 2026-12-11.
- The trust table and drift examples are illustrative. The chat-app comparison is this site's own.

{% include page_nav.html %}
