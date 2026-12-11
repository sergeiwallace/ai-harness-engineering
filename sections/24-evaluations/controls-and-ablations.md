---
title: "Negative controls and ablations"
parent: "Evaluations"
nav_order: 4
last_updated: "2026-12-11"
---

{% include page_nav.html %}

# Negative controls and ablations

Part of [Evaluations]({{ '/sections/24-evaluations/' | relative_url }}). The traps these controls guard against are on [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }}).

A negative control proves the loop can say no. An ablation proves each kept part does work.

![Two rows. A known bad output goes to the graders, which must fail it. The unchanged baseline goes to the graders, which must give the same score.]({{ '/assets/images/24-evaluations/negative-control.svg' | relative_url }}){: style="width:100%"}

*A negative control and a null change. Diagram drawn for this page.*

## Contents
{: .no_toc .text-delta }

1. TOC
{:toc}

## Negative controls

A negative control is a run where you know the right answer is "no gain", used to prove the loop can say no.

| Control | What you feed the loop | Expected verdict | If the loop says keep |
|---|---|---|---|
| Null change | the baseline itself, relabeled as a candidate | no gain | the keep rule is reading noise as gain; raise the runs per case or the threshold |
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

{% include page_nav.html %}
