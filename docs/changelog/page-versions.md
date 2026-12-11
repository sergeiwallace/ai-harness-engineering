# Page versions

One row per page per landed version, newest first. Scores use the bands in
[decision record 0009](../adr/0009-page-quality-loop.md) and are written with their scale, for
example "2/5 (8 of 12)". A band of 4/5 or 5/5 appears only with Sergei's verdict on that version.
"Not judged" means the judge has not scored that version yet.

## Rulings that shape this log

| When (UTC) | Ruling | Effect |
|---|---|---|
| 2026-12-11 07:25 | Sergei: the wiki pages come first, then the slide deck, then the demo app. The app moves out of the way until he deems it ready | Talk-path pages are reworked before slide bodies. No page or slide links the demo app. The ratchet and hill-climbing pages absorb the demo's time |
| 2026-12-11 07:27 | Sergei: the first review scores read too generous beside his own verdicts | Scores are anchored to his verdicts. A page in the state he called too light scores at most 2/5, and the judge alone never awards more than 3/5 |
| 2026-12-11 07:32 | Sergei: font size matters little because he zooms the browser. A page must be easy to take in when skimmed, with detail on linked pages | No criterion scores text size. Reflow under zoom is a gate. Talk-path pages are skim pages whose sections end with "Read more" links to depth pages. The rubric has twelve criteria |

## Judge calibration

No calibration has been recorded yet. Each entry will give the date, the judge id, the label
count, agreement, true positive rate and true negative rate with their lower bounds, and whether
every labelled-light page scored at most 2/5.

## Versions

| Landed (UTC) | Pull request | Merge commit | Page | Score before | Score after | Criteria that changed | What changed | Live page | Source |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-11 07:58 | [#22](https://github.com/sergeiwallace/ai-harness-engineering/pull/22) | `f59c8ea` | Evaluations (overview) | 2/5, from review pass 1: depth failed | Not judged. A reviewer's read of the screenshots: 3/5 | Depth, source support | Rebuilt as a skim page: five key points, a case-set diagram, tables for the parts of an eval, a worked example, "Read more" links, a "Try this Monday" box | [page](https://sergeiwallace.github.io/ai-harness-engineering/sections/24-evaluations/) | [source](https://github.com/sergeiwallace/ai-harness-engineering/blob/main/sections/24-evaluations/overview.md) |
| 2026-12-11 07:58 | [#22](https://github.com/sergeiwallace/ai-harness-engineering/pull/22) | `f59c8ea` | Graders: deterministic first | Not judged | Not judged. A reviewer's read: 3/5 | | Three-step grader diagram, a worked example of five graders in order, a section on checks that use the product the way a person does | [page](https://sergeiwallace.github.io/ai-harness-engineering/sections/24-evaluations/graders.html) | [source](https://github.com/sergeiwallace/ai-harness-engineering/blob/main/sections/24-evaluations/graders.md) |
| 2026-12-11 07:58 | [#22](https://github.com/sergeiwallace/ai-harness-engineering/pull/22) | `f59c8ea` | Model judges and how to trust them | Not judged | Not judged. A reviewer's read: 3/5 | | A 60-output agreement grid as the hero, the two rates to read, a judge prompt to copy, known biases and their fixes | [page](https://sergeiwallace.github.io/ai-harness-engineering/sections/24-evaluations/model-judges.html) | [source](https://github.com/sergeiwallace/ai-harness-engineering/blob/main/sections/24-evaluations/model-judges.md) |
| 2026-12-11 07:58 | [#22](https://github.com/sergeiwallace/ai-harness-engineering/pull/22) | `f59c8ea` | Repeated runs: pass@k and pass^k | Not judged | Not judged. A reviewer's read: 3/5 | | Five-runs grid showing a flaky case, a table of which number answers which question, worked arithmetic | [page](https://sergeiwallace.github.io/ai-harness-engineering/sections/24-evaluations/repeated-runs.html) | [source](https://github.com/sergeiwallace/ai-harness-engineering/blob/main/sections/24-evaluations/repeated-runs.md) |
| 2026-12-11 07:58 | [#22](https://github.com/sergeiwallace/ai-harness-engineering/pull/22) | `f59c8ea` | Negative controls and ablations | Not judged | Not judged. A reviewer's read: 3/5 | | Known-bad and unchanged-baseline diagrams, an ablation with numbers, a checklist to run before trusting a climb | [page](https://sergeiwallace.github.io/ai-harness-engineering/sections/24-evaluations/controls-and-ablations.html) | [source](https://github.com/sergeiwallace/ai-harness-engineering/blob/main/sections/24-evaluations/controls-and-ablations.md) |
| 2026-12-11 07:58 | [#22](https://github.com/sergeiwallace/ai-harness-engineering/pull/22) | `f59c8ea` | Benchmarks and saturation | Not judged | Not judged. A reviewer's read: 3/5 | | The life of one public benchmark as the hero, four ways a benchmark stops working with a published example each | [page](https://sergeiwallace.github.io/ai-harness-engineering/sections/24-evaluations/benchmarks.html) | [source](https://github.com/sergeiwallace/ai-harness-engineering/blob/main/sections/24-evaluations/benchmarks.md) |
