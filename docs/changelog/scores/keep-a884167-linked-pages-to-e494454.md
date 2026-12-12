# Keep rule: `a884167-linked-pages` to `e494454`

The outcome is keep, exit 0, on the first comparison. All four linked pages score higher after
their rework. No second reading was needed.

These four pages are linked from the talk and were reworked into the skim format after
`a884167`. They are not in the table at `a884167`, so they were captured and judged as they
were at that commit in a run of their own, `a884167-linked-pages`. The after side is the table
at `e494454`. Both runs were judged by `judge-593e49d653fa75cd`.

## What moved

| Page | Before | After | Still fails |
|---|---|---|---|
| Evaluating a harness change | 2/5 (3 of 12) | 3/5 (11 of 12) | 10 Audience fit |
| pass@k and pass^k | 2/5 (6 of 12) | 3/5 (11 of 12) | 10 Audience fit |
| Self-improving harness research | 2/5 (6 of 12) | 2/5 (10 of 12) | 6 Skimmable, 10 Audience fit |
| Harness habits in a chat app | 1/5 (4 of 12) | 2/5 (8 of 12) | 9 Depth, 10 Audience fit, 11 Source support, 12 Story order |

No criterion that passed before fails after.

## What holds the two pages at 2/5

| Page | Criterion | The judge's sentence |
|---|---|---|
| Self-improving harness research | 6 Skimmable | In "Evidence for enforcing over instructing", the five-study table is packed with figures, which a viewer cannot take in within seconds |
| Harness habits in a chat app | 9 Depth | Comparison and what-goes-wrong tables exist, but the worked examples are text prompts with no quantities worked through |

Harness habits in a chat app also fails criterion 11: two claims, in Habit 3 and Habit 5, have
no entry in the Sources list. It failed that criterion before the rework for the same two
claims.

In the comparison below, the 18 pages that are in the table at `e494454` and not in this
before run show as new.

The tables are [a884167-linked-pages.md](a884167-linked-pages.md) and [e494454.md](e494454.md).

## First comparison

```bash
python3 -I scripts/page_score.py a884167-linked-pages e494454 --needed needed.json
```

Exit code 0, keep.

| Page | Before | After | Criteria that changed |
|---|---|---|---|
| /sections/16-logging-and-evaluation/evaluating-changes.html | 2/5 (3 of 12) | 3/5 (11 of 12) | 3 now passes, 4 now passes, 6 now passes, 7 now passes, 8 now passes, 9 now passes, 11 now passes, 12 now passes |
| /sections/16-logging-and-evaluation/pass-at-k.html | 2/5 (6 of 12) | 3/5 (11 of 12) | 3 now passes, 6 now passes, 8 now passes, 9 now passes, 12 now passes |
| /sections/17-building-a-harness/self-improving-harnesses.html | 2/5 (6 of 12) | 2/5 (10 of 12) | 3 now passes, 4 now passes, 8 now passes, 12 now passes |
| /sections/19-chat-and-desktop-clients/harness-habits-in-a-chat-app.html | 1/5 (4 of 12) | 2/5 (8 of 12) | 2 now passes, 6 now passes, 7 now passes, 8 now passes |
| /sections/20-loop-engineering/ | new | 3/5 (10 of 12) | |
| /sections/20-loop-engineering/anatomy-of-an-eval-loop.html | new | 3/5 (11 of 12) | |
| /sections/20-loop-engineering/beginner-on-ramp.html | new | 3/5 (11 of 12) | |
| /sections/20-loop-engineering/case-studies.html | new | 2/5 (10 of 12) | |
| /sections/20-loop-engineering/from-prompts-to-loops.html | new | 3/5 (11 of 12) | |
| /sections/20-loop-engineering/hill-climbing-traps.html | new | 3/5 (11 of 12) | |
| /sections/20-loop-engineering/long-running-autonomy.html | new | 2/5 (10 of 12) | |
| /sections/20-loop-engineering/self-improving-harness.html | new | 2/5 (10 of 12) | |
| /sections/20-loop-engineering/self-improving-systems.html | new | 2/5 (10 of 12) | |
| /sections/20-loop-engineering/start-monday.html | new | 2/5 (10 of 12) | |
| /sections/20-loop-engineering/the-ratchet.html | new | 3/5 (11 of 12) | |
| /sections/24-evaluations/ | new | 3/5 (12 of 12) | |
| /sections/24-evaluations/case-study-green-checks-broken-page.html | new | 2/5 (10 of 12) | |
| /sections/24-evaluations/controls-and-ablations.html | new | 3/5 (11 of 12) | |
| /sections/24-evaluations/graders.html | new | 3/5 (11 of 12) | |
| /sections/24-evaluations/model-judges.html | new | 3/5 (11 of 12) | |
| /sections/24-evaluations/repeated-runs.html | new | 3/5 (11 of 12) | |
| /talk/loop-engineering/ | new | 2/5 (3 of 12) | |

keep: no page scores lower than the kept version
