---
title: "The ratchet"
parent: "Loop Engineering"
nav_order: 4
last_updated: "2026-12-11"
---

{% include page_nav.html %}

# The ratchet

A ratchet is a rule that lets the score move only one way: a change is kept only when it beats the best version so far.

**Key points**

- Most candidates are reverted, and that is normal.
- Compare case by case: a higher average that breaks a reliable case is reverted.
- Each round starts from the best kept version, never from the last attempt.
- When a reliable case fails, hold: run more trials before deciding.

![Score over ten rounds. Kept candidates step the best-so-far line up; reverted ones leave it flat, so the line never goes down. One reverted candidate had a higher average and broke a reliable case.]({{ '/assets/images/20-loop-engineering/ratchet.svg' | relative_url }}){: style="width:100%;max-width:71rem"}

*The best score so far over ten rounds: it steps up or stays flat, and never goes down. Illustrative chart drawn for this site.*

<details markdown="1">
<summary>On this page</summary>

1. TOC
{:toc}

</details>

## Words on this page

| Word | Meaning |
|---|---|
| Candidate | one proposed version: a changed prompt, setting or tool setup |
| Best so far | the last version the ratchet kept |
| Split | one part of the case set, scored on its own |
| Held-out split | cases kept away from whoever proposes the changes |
| Reliable case | a case that passed every run for the best version |
| Hold | do not decide yet; run more trials first |
| Development cases | the cases the loop tunes on |
| Baseline | the scores before a change, kept for comparison |
| Temperature | a setting for how much the model's answers vary |
| Reasoning effort | a setting for how long the model thinks before answering |

Read more: [Anatomy of an eval-driven loop]({{ '/sections/20-loop-engineering/anatomy-of-an-eval-loop.html' | relative_url }}), [Evaluations]({{ '/sections/24-evaluations/' | relative_url }}).

## Why it matters: a higher score can hide a broken case

One candidate from the ten-round example below, round 5, scored two cases higher than the best version and was still reverted.

| Cases | Best so far, round 3 | Candidate, round 5 |
|---|---|---|
| The 39 other development cases | 27 pass | 30 pass |
| Case 17, which passed every run so far | pass, 3 of 3 runs | fail, 0 of 3 runs |
| Development total | 28 of 40 | 30 of 40 |
| Held-out total | 6 of 10 | 6 of 10 |

- The total rose by two, and a reliable case broke.
- The ratchet held the candidate and ran case 17 ten more times. It failed 9 of them, so the candidate was reverted.
- A user who depended on case 17 would have seen a product that got worse.

<details markdown="1">
<summary>Derivation: why a broken reliable case is unlikely to be noise</summary>

Suppose the change did nothing to case 17, and the case fails now and then by chance. The chance of failing 3 runs out of 3 by luck is the per-run failure chance raised to the power 3.

| If the case truly passes | Chance of 0 passes in 3 runs | In words |
|---|---|---|
| 90 percent of runs | 0.1 to the power 3, which is 0.001 | 1 time in 1,000 |
| 80 percent of runs | 0.2 to the power 3, which is 0.008 | 8 times in 1,000 |
| 70 percent of runs | 0.3 to the power 3, which is 0.027 | 27 times in 1,000 |

- Bad luck is a poor explanation, so the candidate most likely broke the case.
- The arithmetic assumes independent runs. Runs that share a cache or a flaky service fail together, so a hold with more trials is the careful choice.
- The numbers were computed for this page.

</details>

Read more: [Repeated runs: pass@k and pass^k]({{ '/sections/24-evaluations/repeated-runs.html' | relative_url }}), [A statistical approach to model evaluations](https://www.anthropic.com/research/statistical-approach-to-model-evals).

## The rule in three lines

1. Score the candidate on the same cases as the best version so far.
2. Keep it if no split's score fell, at least one rose, and no reliable case broke.
3. Otherwise revert, and start the next round from the best version.

Read more: [Hill-climbing and quality ratchets]({{ '/sections/10-orchestration/hill-climbing.html' | relative_url }}), [Self-Harness: Harnesses That Improve Themselves](https://arxiv.org/abs/2606.09498).

## Ten rounds, one at a time

![A chart of cases passed, out of 40, over a baseline and ten rounds: 20, 24, 22, 28, 25, 30, 33, 29, 31, 36 and 34. Rounds 1, 3, 6 and 9 were kept and step the best-so-far line up. The other six were reverted and leave it flat. Round 5 scored 30, above the best of 28, and was reverted because it broke a reliable case.]({{ '/assets/images/20-loop-engineering/ratchet-rounds.svg' | relative_url }}){: style="width:100%;max-width:60rem"}

*Ten rounds on the 40 development cases. The highlighted point, round 5, beat the best score and was still reverted. Illustrative chart drawn for this page.*

- Rounds 1, 3, 6 and 9 were kept, so the best score went 20, 24, 28, 33, 36.
- The other six rounds were reverted, and the line stayed flat.
- Rounds 2 and 8 beat an earlier round. They did not beat the best, so they were reverted.

Read more: [Case studies]({{ '/sections/20-loop-engineering/case-studies.html' | relative_url }}), [Evaluating a harness change]({{ '/sections/16-logging-and-evaluation/evaluating-changes.html' | relative_url }}).

## The same ten rounds as a table

| Round | Development, of 40 | Held-out, of 10 | Best before | Reliable cases broken | Verdict |
|---|---|---|---|---|---|
| 0 | 20 | 5 | | | baseline |
| 1 | 24 | 5 | 20 and 5 | 0 | keep |
| 2 | 22 | 5 | 24 and 5 | 0 | revert |
| 3 | 28 | 6 | 24 and 5 | 0 | keep |
| 4 | 25 | 6 | 28 and 6 | 0 | revert |
| 5 | 30 | 6 | 28 and 6 | 1 | hold, then revert |
| 6 | 33 | 7 | 28 and 6 | 0 | keep |
| 7 | 29 | 7 | 33 and 7 | 0 | revert |
| 8 | 31 | 7 | 33 and 7 | 0 | revert |
| 9 | 36 | 7 | 33 and 7 | 0 | keep |
| 10 | 34 | 8 | 36 and 7 | 0 | revert |

<details markdown="1">
<summary>Why each round got its verdict</summary>

| Round | Arithmetic against the best | Why |
|---|---|---|
| 1 | 24 minus 20 is +4; held-out 5 minus 5 is 0 | one split rose and none fell |
| 2 | 22 minus 24 is -2 | the development score fell; 22 beats the baseline of 20, and the baseline is no longer the bar |
| 3 | 28 minus 24 is +4; held-out 6 minus 5 is +1 | both splits rose |
| 4 | 25 minus 28 is -3 | the development score fell |
| 5 | 30 minus 28 is +2; held-out 0; one reliable case failed | held, then reverted; see "Why it matters" above |
| 6 | 33 minus 28 is +5; held-out 7 minus 6 is +1 | compared with round 3, the last kept round, not with round 5 |
| 7 | 29 minus 33 is -4 | the development score fell |
| 8 | 31 minus 33 is -2 | round 8 beat round 7, and round 7 was never the bar |
| 9 | 36 minus 33 is +3; held-out 7 minus 7 is 0 | one split rose and none fell |
| 10 | 34 minus 36 is -2; held-out 8 minus 7 is +1 | a gain on one split and a loss on the other is rejected |

- 4 of 10 candidates were kept and 6 were reverted.
- The kept prompt went from 20 to 36 of 40 on the development cases, and from 5 to 7 of 10 on the held-out cases.

</details>

<details markdown="1">
<summary>The setup, and what ten rounds cost in runs</summary>

| Part | In this example |
|---|---|
| Development cases | 40; whoever proposes the changes sees which ones failed |
| Held-out cases | 10; whoever proposes the changes never sees them, and only the ratchet reads their score |
| Runs per case | 3; a case passes when at least 2 of its 3 runs pass |
| Reliable case | passed 3 of 3 runs for the best version |

| Quantity | Calculation | Result |
|---|---|---|
| Runs in one round | 50 cases times 3 runs | 150 runs |
| Runs in the baseline and ten rounds | 11 times 150 | 1,650 runs |
| Confirmation runs in round 5 | 10 runs of one case | 10 runs |

All numbers in this example are illustrative.

</details>

Read more: [Self-Harness: Harnesses That Improve Themselves](https://arxiv.org/abs/2606.09498), [Negative controls and ablations]({{ '/sections/24-evaluations/controls-and-ablations.html' | relative_url }}).

## Keep, hold or revert

| What the comparison shows | Verdict | What happens next |
|---|---|---|
| no split fell, at least one rose, and no reliable case broke | keep | the candidate becomes the best version |
| the score rose and a reliable case failed | hold | run that case more times; revert if it keeps failing |
| any split fell, or nothing rose | revert | the next round starts from the best version |
| the two runs differ in more than the candidate | refuse to compare | rerun both on equal terms |

Read more: [eval-ratchet](https://github.com/sergeiwallace/eval-ratchet), [Case studies]({{ '/sections/20-loop-engineering/case-studies.html' | relative_url }}).

## How published loops write the rule

| Loop | Its keep rule |
|---|---|
| Google's hill-climbing example | keep a change if the score rises, revert it if the score falls |
| Self-Harness, a research system that edits its own harness, the setup around its model | accept an edit only if neither the held-in nor the held-out pass count drops, and at least one rises |
| Self-Harness, on mixed results | an edit that gains on one split and loses on the other is rejected, even if the total rises |
| autoresearch, a small open-source training loop | keep or discard each change on one metric, with every run lasting exactly five minutes |
| Anthropic's eval guide | a capability eval, a test of something new, that passes reliably becomes a regression eval, which later changes must not break |

- A held-in split is the set of cases the proposer of a change may see, called the development cases on this page. A held-out split is never shown to it.
- The ten-round example above uses the Self-Harness rule, plus a hold for a broken reliable case.

Read more: [Self-improving harness research]({{ '/sections/17-building-a-harness/self-improving-harnesses.html' | relative_url }}), [Self-improving systems]({{ '/sections/20-loop-engineering/self-improving-systems.html' | relative_url }}).

## Compare like with like

Two runs are comparable only when the candidate is the one thing that changed.

| Keep this the same | Because a change in it |
|---|---|
| the model and its version | measures the model upgrade, not your change |
| the reasoning effort or temperature | moves scores on its own |
| the case set's version | changes what is being measured |
| the grader, the check that marks pass or fail, and its prompt | changes what counts as a pass |
| the tools and limits the agent had | changes what the agent could do |
| the time or cost allowed per run | lets one side try harder than the other |

Record these settings with every run, and refuse to compare two runs whose settings differ. autoresearch fixes every run at five minutes, which gives about 12 experiments an hour.

Read more: [Negative controls and ablations]({{ '/sections/24-evaluations/controls-and-ablations.html' | relative_url }}), [Benchmarks and saturation]({{ '/sections/24-evaluations/benchmarks.html' | relative_url }}).

## What goes wrong

| Pitfall | What happens | Instead |
|---|---|---|
| Comparing with the last attempt | a reverted change's damage carries into the next round | compare with the best kept version |
| Keeping on the average | a broken reliable case hides under gains elsewhere | compare case by case |
| One run per case | a lucky pass or an unlucky fail decides | run each case several times, and hold when unsure |
| Showing the held-out cases to whoever proposes changes | the held-out score stops being a check | keep one split that is never shown |
| A model upgrade in the middle of a climb | the comparison measures the upgrade | record the settings and start a new baseline |
| Lowering the bar when the loop is stuck | the ratchet stops meaning anything | stop the loop and fix the cases between climbs |

Read more: [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }}), [Model judges and how to trust them]({{ '/sections/24-evaluations/model-judges.html' | relative_url }}).

## Try it

{: .new-title }
> Try this Monday
>
> 1. In your score sheet for a Claude Desktop, claude.ai or Copilot Chat prompt, add a "best so far" column and compare every new version with it, row by row.
> 2. Mark the rows that have passed every time as reliable. If one of them fails for a new version, run it three more times before you decide.
> 3. If the new version is not kept, paste the best prompt back before you make the next change.

Read more: [How to start on Monday]({{ '/sections/20-loop-engineering/start-monday.html' | relative_url }}), [Start here: loops without a custom harness]({{ '/sections/20-loop-engineering/beginner-on-ramp.html' | relative_url }}).

## Sources

- Capability evals that become regression evals, and repeated trials: Anthropic, [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents), 2026-01-09. Verified 2026-12-09.
- Averages hiding per-example regressions: Divya Santhanam, LangChain, [What Is Eval-Driven Development? How to Improve AI Agents](https://www.langchain.com/blog/what-is-eval-driven-development), 2026-11-09. Verified 2026-12-11.
- Keep when the score rises, revert when it falls: Pier Paolo Ippolito and Elia Secchi, Google Developers Blog, [Hill-Climbing Agent Quality with Agents CLI Evaluation](https://developers.googleblog.com/hill-climbing-agent-quality-with-agents-cli-evaluation/), 2026-10-28. Verified 2026-12-11.
- The held-in and held-out acceptance rule, and the split the proposer never sees: Hangfan Zhang et al., [Self-Harness: Harnesses That Improve Themselves](https://arxiv.org/abs/2606.09498), 2026. Verified 2026-12-11.
- One metric, a fixed five-minute run and about 12 experiments an hour: Andrej Karpathy, [autoresearch](https://github.com/karpathy/autoresearch). Verified 2026-12-11.
- Keep, hold and revert as the three verdicts of a comparison: Sergei Wallace and contributors, [eval-ratchet: eval-driven hill climbing for coding-agent harnesses](https://github.com/sergeiwallace/eval-ratchet). Verified 2026-12-09.
- Paired comparisons and the statistics of eval results: Anthropic, [A statistical approach to model evaluations](https://www.anthropic.com/research/statistical-approach-to-model-evals), 2024. Verified 2026-12-09.
- The two charts, the ten-round example and the noise arithmetic are illustrative and were made for this page.

{% include page_nav.html %}
