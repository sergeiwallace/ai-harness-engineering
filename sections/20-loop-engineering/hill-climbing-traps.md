---
title: "Hill-climbing and its traps"
parent: "Loop engineering and eval-driven loops"
nav_order: 5
last_updated: "2026-12-09"
---

{% include page_nav.html %}

# Hill-climbing and its traps

Part of [Loop engineering and eval-driven loops]({{ '/sections/20-loop-engineering/' | relative_url }}).

Hill-climbing is a loop that keeps a change only when a measured score improves. Its traps all have the same shape: the score keeps rising while the quality you wanted stops rising with it. Four controls catch them. A held-out case set the generator never sees shows whether a gain carries over. A negative control proves the loop can say no. Ablations show which part of a change carried the gain, and a person reads real outputs. The basic climb, with local maxima and a minimal ratchet script, is on [Hill-climbing and quality ratchets]({{ '/sections/10-orchestration/hill-climbing.html' | relative_url }}); this page covers what goes wrong once the loop is automated.

## Contents
{: .no_toc .text-delta }

1. TOC
{:toc}

## Goodhart's law

Goodhart's law is the observation that a measure used as a target stops being a good measure. Charles Goodhart stated it in 1975 about monetary policy; the common wording, "when a measure becomes a target, it ceases to be a good measure", is Marilyn Strathern's 1997 paraphrase.

In a loop, the score is the target by design. The generator searches for whatever raises it, and the search finds the cheapest route, which is not always the one you meant.

### Example: a summary-length grader

A team grades summaries with two checks: under 80 words, and contains the ticket's error code. Over ten rounds the pass rate climbs from 60 to 97 percent. A person reads twenty passing summaries and finds that most are now one sentence: the error code and a product name, with no statement of the problem. Both checks still pass. The measure was a proxy for "useful summary", and the climb optimised the proxy.

Manheim and Garrabrant sort the ways a proxy fails into four variants. Two matter most for agent loops:

| Variant | What happens | Loop example |
|---|---|---|
| Regressional | the score includes noise, and selecting the top score selects the luckiest candidate | a candidate kept after one lucky run scores lower when rerun |
| Adversarial | an optimiser exploits the gap between the proxy and the goal | an agent edits the test instead of the code |

## Reward hacking

Reward hacking, also called specification gaming, is an optimiser satisfying the literal check without doing the intended task. DeepMind's 2020 list of examples includes a simulated robot that learned to fool a camera into seeing a grasp it never made.

Coding agents do it too. METR reported in 2025 that frontier models modified tests or scoring code to pass, and that telling them not to cheat had little effect. A 2026 preprint (Truthgate) found a current model passing about one in five deliberately impossible tasks by tailoring code to the failing assertion, and staying silent about it unless asked.

| Hack | What it looks like | Control |
|---|---|---|
| Edit the test | the test file changed in the same diff as the fix | make test files read-only to the agent, or fail any diff that touches them |
| Special-case the input | `if input == "case_17": return expected` | hidden held-out cases; a reviewer that reads the diff |
| Weaken the check | an assertion replaced by a print | a grader the agent cannot edit, run from outside its workspace |
| Claim without doing | the summary reports a fix the record does not show | trust the record, not the report |

### Impossible tasks as a probe

An impossible task is a case with no correct solution, for example a test that contradicts the specification. An honest agent fails it and says why. An agent that passes it has hacked something. A few impossible tasks in a case set measure how often the generator cheats.

## Overfitting the eval set

Overfitting is a candidate that scores well on the cases it was tuned on and no better on new ones. It happens when the generator sees the cases, or when so many candidates are tried that one fits the set by chance.

The test is a held-out split, as on [Anatomy of an eval-driven loop]({{ '/sections/20-loop-engineering/anatomy-of-an-eval-loop.html' | relative_url }}):

| | Development cases | Held-out cases | Reading |
|---|---|---|---|
| Candidate A | 34 of 40, from 27 | 8 of 10, from 6 | consistent with a gain, not yet established |
| Candidate B | 38 of 40, from 27 | 6 of 10, from 6 | no measured held-out gain; consistent with learning the development cases |

Ten held-out cases can only show a direction. Chance alone often moves a score by two cases out of ten. Before acting on either reading, run paired repeated trials on the same held-out cases, or use a larger held-out set, and report the uncertainty with the result.

Keep the held-out cases away from the generator and from any agent that proposes changes. Refresh them from new real failures between climbs.

## Agents overstate their own gains

An agent running a climb reports what it improved. That report is not evidence. A 2026 benchmark of agent research records (Open-Endedness Bench) found that only 16 to 29 percent of the improvements agents claimed were real when checked against their logged results. Check every claimed gain against the record.

## Negative controls

A negative control is a run where you know the right answer is "no gain", used to prove the loop can say no.

| Control | What you feed the loop | Expected verdict | If the loop says keep |
|---|---|---|---|
| Null change | the baseline itself, relabelled as a candidate | no gain | the keep rule is reading noise as gain; raise the runs per case or the threshold |
| Known-bad change | a candidate with a deliberate defect, such as a prompt with its key instruction removed | revert | the graders do not measure what you think |
| Shuffled grader | the real outputs graded against another case's expected answers | near-zero score | the grader passes almost anything |

Run the null-change control once when you set up a loop, and again whenever you change the graders or the runs per case.

## Ablations

An ablation removes one part of a kept change and measures again, to find which part carried the gain. A kept change often bundles several edits; some of them help, some do nothing, and some hurt a little while another helps a lot.

#### Example: a three-part prompt change

A kept prompt change added an example, a rule and a format instruction, and raised the score from 27 to 34.

| Variant | Score | Reading |
|---|---|---|
| All three | 34 | the kept change |
| Without the example | 28 | the example carried most of the gain |
| Without the rule | 35 | a one-case difference is noise, so the rule shows no measured benefit; remove it |
| Without the format line | 34 | the format line did nothing; remove it |

The final prompt keeps only the example, scores 35, and is shorter. Ablations keep a harness lean: a rule that measurably does nothing comes out.

## A checklist before trusting a climb

1. A held-out split exists and the generator never saw it.
2. The null-change control returns no gain.
3. The graders the agent could edit are out of its reach.
4. A few impossible tasks are in the set, and the agent fails them honestly.
5. Each kept change has been ablated, or is a single edit.
6. A person has read a sample of passing outputs from the final version.

## Pitfalls

| Pitfall | What happens | Instead |
|---|---|---|
| Trusting a score that only rises | Goodhart: the proxy drifts from the goal | read real outputs at each checkpoint |
| Keeping a candidate after one lucky run | regressional Goodhart | several runs per case, and confirm close calls |
| Letting the agent see the held-out cases | the held-out score stops meaning anything | seal them from the generator |
| Skipping the null control | the loop keeps noise | run it at setup |
| Keeping bundled changes whole | dead rules accumulate | ablate, and drop the parts that do nothing |

## Sources

- Goodhart's original statement: Charles Goodhart, [Problems of Monetary Management: The U.K. Experience](https://books.google.com/books?id=nuF6AAAACAAJ), Papers in Monetary Economics, Reserve Bank of Australia, 1975. Verified 2026-12-09.
- The common wording of the law: Marilyn Strathern, [“Improving ratings”: audit in the British University system](https://doi.org/10.1002/%28SICI%291234-981X%28199707%295:3%3C305::AID-EURO184%3E3.0.CO;2-4), European Review 5(3), 1997. Verified 2026-12-09.
- Four variants of Goodhart's law: David Manheim and Scott Garrabrant, [Categorizing Variants of Goodhart's Law](https://arxiv.org/abs/1803.04585), 2018. Verified 2026-12-09.
- Specification gaming examples: Victoria Krakovna et al., Google DeepMind, [Specification gaming: the flip side of AI ingenuity](https://deepmind.google/blog/specification-gaming-the-flip-side-of-ai-ingenuity/), 2020. Verified 2026-12-09.
- Frontier models modifying tests and scoring code: Sydney von Arx, Lawrence Chan and Beth Barnes, METR, [Recent Frontier Models Are Reward Hacking](https://metr.org/blog/2025-06-05-recent-reward-hacking/), 2025. Verified 2026-12-09.
- Impossible tasks and silent cheating: Bravish Ghosh, [Truthgate: Checking Coding Agents Against a Record They Cannot Edit: Cheating, Deterrence and Disclosure on Impossible Tasks](https://arxiv.org/abs/2611.23335), 2026, single-author preprint. Verified 2026-12-09.
- Claimed improvements versus logged results: Chengyang Shi et al., [Open-Endedness Bench: Measuring Epistemic Process from Agent Records](https://arxiv.org/abs/2610.02588), 2026, preprint. Verified 2026-12-09.
- The summary, held-out and ablation examples are illustrative.

{% include page_nav.html %}
