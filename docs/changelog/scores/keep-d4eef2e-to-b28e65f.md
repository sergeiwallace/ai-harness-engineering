# Keep rule: `d4eef2e` to `b28e65f`

The outcome is keep, exit 0. No page scores lower than at `d4eef2e`. Nine of the 26 pages score
higher, by band or by criteria passed.

`d4eef2e` is the last scored table. Its own keep rule said revert, and what was decided then is
in [keep-645cfc4-to-d4eef2e.md](keep-645cfc4-to-d4eef2e.md). `b28e65f` is main after three more
changes: word lists on twelve pages, the reworked talk landing page, and round 3 of the climb on
six pages. Both runs were judged by `judge-593e49d653fa75cd`, under the rule that settles a
changed verdict by the majority of three or five readings.

## What moved

| | `d4eef2e` | `b28e65f` |
|---|---|---|
| The 18 talk pages at 1/5 | 0 | 0 |
| The 18 talk pages at 2/5 | 8 | 3 |
| The 18 talk pages at 3/5 | 10 | 15 |
| All 26 pages at 1/5 | 0 | 0 |
| All 26 pages at 2/5 | 10 | 5 |
| All 26 pages at 3/5 | 16 | 21 |

Five pages rose from 2/5 to 3/5: Case studies, From prompts to context to loops, Long-running
autonomy with a person in the loop, The self-improving harness and Self-improving systems. On
each, criterion 6 now passes and criterion 10 is the only fail left.

The five pages still at 2/5:

| Page | Score | Criteria that fail |
|---|---|---|
| Self-improving harness research | 2/5 (10 of 12) | 6, 10 |
| Hill-climbing and its traps | 2/5 (10 of 12) | 6, 10 |
| Case study: green checks, broken page | 2/5 (10 of 12) | 4, 10 |
| Self-Improving AI Loops: Hill-Climbing with Evals (the talk landing page) | 2/5 (7 of 12) | 6, 7, 9, 10, 12 |
| Hill-climbing and quality ratchets | 2/5 (7 of 12) | 4, 6, 7, 10, 11 |

## The pages a decision hung on

| Page | Before | After | Criteria whose settled verdict changed | Readings, in order |
|---|---|---|---|---|
| Self-improving harness research | 2/5 (9 of 12) | 2/5 (10 of 12) | 4 now passes | pass, pass, pass |
| | | | 12 now passes | pass, pass, pass |
| | | | 6 now fails | fail, pass, fail, pass, fail |
| The talk landing page | 2/5 (4 of 12) | 2/5 (7 of 12) | 3, 4 and 8 now pass | pass, pass, pass for each |
| From prompts to context to loops | 2/5 (10 of 12) | 3/5 (11 of 12) | 6 now passes | pass, pass, pass |
| Hill-climbing and its traps | 2/5 (10 of 12) | 2/5 (10 of 12) | none | 6 still fails on one reading |

On the research page criterion 6 passed three of three at `d4eef2e` and fails three of five here.
The judge's sentence: The "Evidence for enforcing over instructing" section packs three studies
into one table, with dense figures such as "0.201 to 0.604 at twenty" that a skimming viewer
cannot grasp in seconds.

## What was decided

These are the coordinator's decisions. The outcome above stays as the script printed it.

1. Self-improving harness research: no revert. The condition set at the last step was at least
   10 of 12 after round 3, and the page reads 10 of 12.
2. The talk landing page: criteria 9 and 12 are declared exceptions for this page. It is a hub.
   By ruling it carries no worked example and no what-goes-wrong or try-it section of its own.
   The judge's verdicts on 9 and 12 are kept as written, and both count as fails in the score
   above. The exception is recorded in
   [decision record 0009](../../adr/0009-page-quality-loop.md).
3. Hill-climbing and its traps, and Verification, trust and incentives: fixed forward in a small
   round 4, which landed after this capture. Neither is reverted, because round 2 did not edit
   either and there is no worse version to remove. Their reading at the round 4 commit is in
   [keep-b28e65f-to-35ee31e.md](keep-b28e65f-to-35ee31e.md).

## What the readings showed

| | Count |
|---|---|
| Pages judged again | 22 |
| Pages whose capture is byte for byte the one judged at `d4eef2e`, verdicts carried | 4 |
| Verdicts whose first reading differed from the one stored at `d4eef2e` | 17 |
| Of those, three readings that all agree | 9 |
| Of those, three readings that split and went to five | 8 |
| Further readings made | 50 calls, 1.71 US dollars at list price |

Six of the eight splits are on criterion 6 or criterion 4. Two of the five gains on criterion 6
are majorities of three to two: Case studies and The self-improving harness.

| Page | Criterion | Five readings, in order | Counts as |
|---|---|---|---|
| Self-improving harness research | 6 Skimmable | fail, pass, fail, pass, fail | fail, worse than at `d4eef2e` |
| Case studies | 6 Skimmable | pass, fail, pass, pass, fail | pass, a gain |
| Case studies | 4 Visual quality | fail, pass, pass, pass, pass | pass, as at `d4eef2e` |
| The self-improving harness | 6 Skimmable | pass, pass, fail, fail, pass | pass, a gain |
| Evaluating a harness change | 4 Visual quality | fail, pass, pass, pass, pass | pass, as at `d4eef2e` |
| Evaluating a harness change | 6 Skimmable | fail, pass, pass, fail, pass | pass, as at `d4eef2e` |
| Start here: loops without a custom harness | 10 Audience fit | pass, fail, pass, fail, fail | fail, as at `d4eef2e` |
| Negative controls and ablations | 10 Audience fit | pass, pass, fail, pass, fail | pass, a gain |

## Criterion 10 after the word lists

Criterion 10 failed on 23 of 26 pages at `d4eef2e` and fails on 21 here. Two pages gained it:
Model judges and how to trust them, on three of three readings, and Negative controls and
ablations, on three of five.

## How the rounds were run

The comparisons were made while the capture was still running, on the pages judged by then, so
that the pages a decision hung on were settled first. Pages not yet judged show as "not judged"
in those tables. The last comparison was made on all 26 pages.

The table for this commit is [b28e65f.md](b28e65f.md).

## First comparison

```bash
python3 -I scripts/page_score.py d4eef2e b28e65f --needed needed.json
```

Exit code 3, hold.

| Page | Before | After | Criteria that changed |
|---|---|---|---|
| sections-10-orchestration-goals-and-loops | 3/5 (11 of 12) | not judged | |
| sections-10-orchestration-hill-climbing | 2/5 (7 of 12) | not judged | |
| sections-12-testing-oracle-integrity | 3/5 (9 of 12) | not judged | |
| sections-16-logging-and-evaluation-evaluating-changes | 3/5 (11 of 12) | not judged | |
| sections-16-logging-and-evaluation-pass-at-k | 3/5 (11 of 12) | not judged | |
| /sections/17-building-a-harness/self-improving-harnesses.html | 2/5 (9 of 12) | 2/5 (10 of 12) | 4 now passes (1 reading), 6 now fails (1 reading), 12 now passes (1 reading) (3 awaiting more readings) |
| sections-19-chat-and-desktop-clients-harness-habits-in-a-chat-app | 3/5 (12 of 12) | not judged | |
| sections-20-loop-engineering | 3/5 (11 of 12) | not judged | |
| sections-20-loop-engineering-anatomy-of-an-eval-loop | 3/5 (11 of 12) | not judged | |
| sections-20-loop-engineering-beginner-on-ramp | 3/5 (11 of 12) | not judged | |
| sections-20-loop-engineering-case-studies | 2/5 (10 of 12) | not judged | |
| sections-20-loop-engineering-from-prompts-to-loops | 2/5 (10 of 12) | not judged | |
| sections-20-loop-engineering-hill-climbing-traps | 2/5 (10 of 12) | not judged | |
| sections-20-loop-engineering-long-running-autonomy | 2/5 (10 of 12) | not judged | |
| sections-20-loop-engineering-self-improving-harness | 2/5 (10 of 12) | not judged | |
| sections-20-loop-engineering-self-improving-systems | 2/5 (10 of 12) | not judged | |
| sections-20-loop-engineering-start-monday | 3/5 (12 of 12) | not judged | |
| sections-20-loop-engineering-the-ratchet | 3/5 (11 of 12) | not judged | |
| sections-21-agent-management-science-verification-and-trust | 3/5 (10 of 12) | not judged | |
| sections-24-evaluations | 3/5 (12 of 12) | not judged | |
| sections-24-evaluations-case-study-green-checks-broken-page | 2/5 (10 of 12) | not judged | |
| sections-24-evaluations-controls-and-ablations | 3/5 (11 of 12) | not judged | |
| sections-24-evaluations-graders | 3/5 (11 of 12) | not judged | |
| sections-24-evaluations-model-judges | 3/5 (11 of 12) | not judged | |
| sections-24-evaluations-repeated-runs | 3/5 (11 of 12) | not judged | |
| talk-loop-engineering | 2/5 (4 of 12) | not judged | |

hold: 3 changed verdicts await 6 more readings (page_judge.py reread)

## Readings, round 1

```bash
python3 scripts/page_judge.py reread --captures <captures of b28e65f> --run evals/quality/runs/b28e65f --needed needed.json
```

Exit code 0.

```text
sections-17-building-a-harness-self-improving-harnesses: criterion 12 readings pass, pass, pass
sections-17-building-a-harness-self-improving-harnesses: criterion 4 readings pass, pass, pass
sections-17-building-a-harness-self-improving-harnesses: criterion 6 readings fail, pass, fail
{"calls": 6, "input_tokens": 27682, "output_tokens": 3056, "cache_read_tokens": 80502, "cache_write_tokens": 0, "cost_usd": 0.206743}
```

## Comparison 2, after the readings

```bash
python3 -I scripts/page_score.py d4eef2e b28e65f --needed needed.json
```

Exit code 3, hold.

| Page | Before | After | Criteria that changed |
|---|---|---|---|
| sections-10-orchestration-goals-and-loops | 3/5 (11 of 12) | not judged | |
| sections-10-orchestration-hill-climbing | 2/5 (7 of 12) | not judged | |
| sections-12-testing-oracle-integrity | 3/5 (9 of 12) | not judged | |
| sections-16-logging-and-evaluation-evaluating-changes | 3/5 (11 of 12) | not judged | |
| sections-16-logging-and-evaluation-pass-at-k | 3/5 (11 of 12) | not judged | |
| /sections/17-building-a-harness/self-improving-harnesses.html | 2/5 (9 of 12) | 2/5 (10 of 12) | 4 now passes (3 readings), 6 now fails (3 readings), 12 now passes (3 readings) (1 awaiting more readings) |
| sections-19-chat-and-desktop-clients-harness-habits-in-a-chat-app | 3/5 (12 of 12) | not judged | |
| sections-20-loop-engineering | 3/5 (11 of 12) | not judged | |
| sections-20-loop-engineering-anatomy-of-an-eval-loop | 3/5 (11 of 12) | not judged | |
| sections-20-loop-engineering-beginner-on-ramp | 3/5 (11 of 12) | not judged | |
| sections-20-loop-engineering-case-studies | 2/5 (10 of 12) | not judged | |
| sections-20-loop-engineering-from-prompts-to-loops | 2/5 (10 of 12) | not judged | |
| sections-20-loop-engineering-hill-climbing-traps | 2/5 (10 of 12) | not judged | |
| sections-20-loop-engineering-long-running-autonomy | 2/5 (10 of 12) | not judged | |
| sections-20-loop-engineering-self-improving-harness | 2/5 (10 of 12) | not judged | |
| sections-20-loop-engineering-self-improving-systems | 2/5 (10 of 12) | not judged | |
| sections-20-loop-engineering-start-monday | 3/5 (12 of 12) | not judged | |
| sections-20-loop-engineering-the-ratchet | 3/5 (11 of 12) | not judged | |
| sections-21-agent-management-science-verification-and-trust | 3/5 (10 of 12) | not judged | |
| sections-24-evaluations | 3/5 (12 of 12) | not judged | |
| sections-24-evaluations-case-study-green-checks-broken-page | 2/5 (10 of 12) | not judged | |
| sections-24-evaluations-controls-and-ablations | 3/5 (11 of 12) | not judged | |
| sections-24-evaluations-graders | 3/5 (11 of 12) | not judged | |
| sections-24-evaluations-model-judges | 3/5 (11 of 12) | not judged | |
| sections-24-evaluations-repeated-runs | 3/5 (11 of 12) | not judged | |
| talk-loop-engineering | 2/5 (4 of 12) | not judged | |

hold: 1 changed verdicts await 2 more readings (page_judge.py reread)

## Readings, round 2

```bash
python3 scripts/page_judge.py reread --captures <captures of b28e65f> --run evals/quality/runs/b28e65f --needed needed.json
```

Exit code 0.

```text
sections-17-building-a-harness-self-improving-harnesses: criterion 6 readings fail, pass, fail, pass, fail
{"calls": 2, "input_tokens": 238, "output_tokens": 1622, "cache_read_tokens": 42362, "cache_write_tokens": 0, "cost_usd": 0.046051}
```

## Comparison 3, after the readings

```bash
python3 -I scripts/page_score.py d4eef2e b28e65f --needed needed.json
```

Exit code 3, hold.

| Page | Before | After | Criteria that changed |
|---|---|---|---|
| sections-10-orchestration-goals-and-loops | 3/5 (11 of 12) | not judged | |
| sections-10-orchestration-hill-climbing | 2/5 (7 of 12) | not judged | |
| sections-12-testing-oracle-integrity | 3/5 (9 of 12) | not judged | |
| sections-16-logging-and-evaluation-evaluating-changes | 3/5 (11 of 12) | not judged | |
| sections-16-logging-and-evaluation-pass-at-k | 3/5 (11 of 12) | not judged | |
| /sections/17-building-a-harness/self-improving-harnesses.html | 2/5 (9 of 12) | 2/5 (10 of 12) | 4 now passes (3 readings), 6 now fails (5 readings), 12 now passes (3 readings) |
| sections-19-chat-and-desktop-clients-harness-habits-in-a-chat-app | 3/5 (12 of 12) | not judged | |
| sections-20-loop-engineering | 3/5 (11 of 12) | not judged | |
| sections-20-loop-engineering-anatomy-of-an-eval-loop | 3/5 (11 of 12) | not judged | |
| sections-20-loop-engineering-beginner-on-ramp | 3/5 (11 of 12) | not judged | |
| sections-20-loop-engineering-case-studies | 2/5 (10 of 12) | not judged | |
| /sections/20-loop-engineering/from-prompts-to-loops.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 6 now passes (1 reading) (1 awaiting more readings) |
| /sections/20-loop-engineering/hill-climbing-traps.html | 2/5 (10 of 12) | 2/5 (10 of 12) |  |
| sections-20-loop-engineering-long-running-autonomy | 2/5 (10 of 12) | not judged | |
| sections-20-loop-engineering-self-improving-harness | 2/5 (10 of 12) | not judged | |
| sections-20-loop-engineering-self-improving-systems | 2/5 (10 of 12) | not judged | |
| sections-20-loop-engineering-start-monday | 3/5 (12 of 12) | not judged | |
| sections-20-loop-engineering-the-ratchet | 3/5 (11 of 12) | not judged | |
| sections-21-agent-management-science-verification-and-trust | 3/5 (10 of 12) | not judged | |
| sections-24-evaluations | 3/5 (12 of 12) | not judged | |
| sections-24-evaluations-case-study-green-checks-broken-page | 2/5 (10 of 12) | not judged | |
| sections-24-evaluations-controls-and-ablations | 3/5 (11 of 12) | not judged | |
| sections-24-evaluations-graders | 3/5 (11 of 12) | not judged | |
| sections-24-evaluations-model-judges | 3/5 (11 of 12) | not judged | |
| sections-24-evaluations-repeated-runs | 3/5 (11 of 12) | not judged | |
| /talk/loop-engineering/ | 2/5 (4 of 12) | 2/5 (7 of 12) | 3 now passes (1 reading), 4 now passes (1 reading), 8 now passes (1 reading) (3 awaiting more readings) |

hold: 4 changed verdicts await 8 more readings (page_judge.py reread)

## Readings, round 3

```bash
python3 scripts/page_judge.py reread --captures <captures of b28e65f> --run evals/quality/runs/b28e65f --needed needed.json
```

Exit code 0.

```text
talk-loop-engineering: criterion 3 readings pass, pass, pass
talk-loop-engineering: criterion 8 readings pass, pass, pass
talk-loop-engineering: criterion 4 readings pass, pass, pass
sections-20-loop-engineering-from-prompts-to-loops: criterion 6 readings pass, pass, pass
{"calls": 8, "input_tokens": 25078, "output_tokens": 2261, "cache_read_tokens": 56362, "cache_write_tokens": 0, "cost_usd": 0.172485}
```

## Comparison 4, after the readings

```bash
python3 -I scripts/page_score.py d4eef2e b28e65f --needed needed.json
```

Exit code 0, keep.

| Page | Before | After | Criteria that changed |
|---|---|---|---|
| sections-10-orchestration-goals-and-loops | 3/5 (11 of 12) | not judged | |
| sections-10-orchestration-hill-climbing | 2/5 (7 of 12) | not judged | |
| sections-12-testing-oracle-integrity | 3/5 (9 of 12) | not judged | |
| sections-16-logging-and-evaluation-evaluating-changes | 3/5 (11 of 12) | not judged | |
| sections-16-logging-and-evaluation-pass-at-k | 3/5 (11 of 12) | not judged | |
| /sections/17-building-a-harness/self-improving-harnesses.html | 2/5 (9 of 12) | 2/5 (10 of 12) | 4 now passes (3 readings), 6 now fails (5 readings), 12 now passes (3 readings) |
| sections-19-chat-and-desktop-clients-harness-habits-in-a-chat-app | 3/5 (12 of 12) | not judged | |
| sections-20-loop-engineering | 3/5 (11 of 12) | not judged | |
| sections-20-loop-engineering-anatomy-of-an-eval-loop | 3/5 (11 of 12) | not judged | |
| sections-20-loop-engineering-beginner-on-ramp | 3/5 (11 of 12) | not judged | |
| sections-20-loop-engineering-case-studies | 2/5 (10 of 12) | not judged | |
| /sections/20-loop-engineering/from-prompts-to-loops.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 6 now passes (3 readings) |
| /sections/20-loop-engineering/hill-climbing-traps.html | 2/5 (10 of 12) | 2/5 (10 of 12) |  |
| sections-20-loop-engineering-long-running-autonomy | 2/5 (10 of 12) | not judged | |
| sections-20-loop-engineering-self-improving-harness | 2/5 (10 of 12) | not judged | |
| sections-20-loop-engineering-self-improving-systems | 2/5 (10 of 12) | not judged | |
| sections-20-loop-engineering-start-monday | 3/5 (12 of 12) | not judged | |
| sections-20-loop-engineering-the-ratchet | 3/5 (11 of 12) | not judged | |
| sections-21-agent-management-science-verification-and-trust | 3/5 (10 of 12) | not judged | |
| sections-24-evaluations | 3/5 (12 of 12) | not judged | |
| sections-24-evaluations-case-study-green-checks-broken-page | 2/5 (10 of 12) | not judged | |
| sections-24-evaluations-controls-and-ablations | 3/5 (11 of 12) | not judged | |
| sections-24-evaluations-graders | 3/5 (11 of 12) | not judged | |
| sections-24-evaluations-model-judges | 3/5 (11 of 12) | not judged | |
| sections-24-evaluations-repeated-runs | 3/5 (11 of 12) | not judged | |
| /talk/loop-engineering/ | 2/5 (4 of 12) | 2/5 (7 of 12) | 3 now passes (3 readings), 4 now passes (3 readings), 8 now passes (3 readings) |

keep: no page scores lower than the kept version

## Comparison 5, with the pages judged since

```bash
python3 -I scripts/page_score.py d4eef2e b28e65f --needed needed.json
```

Exit code 3, hold.

| Page | Before | After | Criteria that changed |
|---|---|---|---|
| sections-10-orchestration-goals-and-loops | 3/5 (11 of 12) | not judged | |
| sections-10-orchestration-hill-climbing | 2/5 (7 of 12) | not judged | |
| sections-12-testing-oracle-integrity | 3/5 (9 of 12) | not judged | |
| sections-16-logging-and-evaluation-evaluating-changes | 3/5 (11 of 12) | not judged | |
| sections-16-logging-and-evaluation-pass-at-k | 3/5 (11 of 12) | not judged | |
| /sections/17-building-a-harness/self-improving-harnesses.html | 2/5 (9 of 12) | 2/5 (10 of 12) | 4 now passes (3 readings), 6 now fails (5 readings), 12 now passes (3 readings) |
| sections-19-chat-and-desktop-clients-harness-habits-in-a-chat-app | 3/5 (12 of 12) | not judged | |
| sections-20-loop-engineering | 3/5 (11 of 12) | not judged | |
| sections-20-loop-engineering-anatomy-of-an-eval-loop | 3/5 (11 of 12) | not judged | |
| sections-20-loop-engineering-beginner-on-ramp | 3/5 (11 of 12) | not judged | |
| /sections/20-loop-engineering/case-studies.html | 2/5 (10 of 12) | 2/5 (10 of 12) | 4 now fails (1 reading), 6 now passes (1 reading) (2 awaiting more readings) |
| /sections/20-loop-engineering/from-prompts-to-loops.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 6 now passes (3 readings) |
| /sections/20-loop-engineering/hill-climbing-traps.html | 2/5 (10 of 12) | 2/5 (10 of 12) |  |
| /sections/20-loop-engineering/long-running-autonomy.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 6 now passes (1 reading) (1 awaiting more readings) |
| /sections/20-loop-engineering/self-improving-harness.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 6 now passes (1 reading) (1 awaiting more readings) |
| /sections/20-loop-engineering/self-improving-systems.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 6 now passes (1 reading) (1 awaiting more readings) |
| sections-20-loop-engineering-start-monday | 3/5 (12 of 12) | not judged | |
| sections-20-loop-engineering-the-ratchet | 3/5 (11 of 12) | not judged | |
| sections-21-agent-management-science-verification-and-trust | 3/5 (10 of 12) | not judged | |
| sections-24-evaluations | 3/5 (12 of 12) | not judged | |
| sections-24-evaluations-case-study-green-checks-broken-page | 2/5 (10 of 12) | not judged | |
| sections-24-evaluations-controls-and-ablations | 3/5 (11 of 12) | not judged | |
| sections-24-evaluations-graders | 3/5 (11 of 12) | not judged | |
| sections-24-evaluations-model-judges | 3/5 (11 of 12) | not judged | |
| sections-24-evaluations-repeated-runs | 3/5 (11 of 12) | not judged | |
| /talk/loop-engineering/ | 2/5 (4 of 12) | 2/5 (7 of 12) | 3 now passes (3 readings), 4 now passes (3 readings), 8 now passes (3 readings) |

hold: 5 changed verdicts await 10 more readings (page_judge.py reread)

## Readings, round 4

```bash
python3 scripts/page_judge.py reread --captures <captures of b28e65f> --run evals/quality/runs/b28e65f --needed needed.json
```

Exit code 0.

```text
sections-20-loop-engineering-long-running-autonomy: criterion 6 readings pass, pass, pass
sections-20-loop-engineering-self-improving-harness: criterion 6 readings pass, pass, fail
sections-20-loop-engineering-case-studies: criterion 6 readings pass, fail, pass
sections-20-loop-engineering-case-studies: criterion 4 readings fail, pass, pass
sections-20-loop-engineering-self-improving-systems: criterion 6 readings pass, pass, pass
{"calls": 10, "input_tokens": 25792, "output_tokens": 4843, "cache_read_tokens": 143048, "cache_write_tokens": 28372, "cost_usd": 0.407547}
```

## Comparison 6, after the readings

```bash
python3 -I scripts/page_score.py d4eef2e b28e65f --needed needed.json
```

Exit code 3, hold.

| Page | Before | After | Criteria that changed |
|---|---|---|---|
| sections-10-orchestration-goals-and-loops | 3/5 (11 of 12) | not judged | |
| sections-10-orchestration-hill-climbing | 2/5 (7 of 12) | not judged | |
| sections-12-testing-oracle-integrity | 3/5 (9 of 12) | not judged | |
| sections-16-logging-and-evaluation-evaluating-changes | 3/5 (11 of 12) | not judged | |
| sections-16-logging-and-evaluation-pass-at-k | 3/5 (11 of 12) | not judged | |
| /sections/17-building-a-harness/self-improving-harnesses.html | 2/5 (9 of 12) | 2/5 (10 of 12) | 4 now passes (3 readings), 6 now fails (5 readings), 12 now passes (3 readings) |
| sections-19-chat-and-desktop-clients-harness-habits-in-a-chat-app | 3/5 (12 of 12) | not judged | |
| sections-20-loop-engineering | 3/5 (11 of 12) | not judged | |
| sections-20-loop-engineering-anatomy-of-an-eval-loop | 3/5 (11 of 12) | not judged | |
| sections-20-loop-engineering-beginner-on-ramp | 3/5 (11 of 12) | not judged | |
| /sections/20-loop-engineering/case-studies.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 4 unchanged (3 readings), 6 now passes (3 readings) (2 awaiting more readings) |
| /sections/20-loop-engineering/from-prompts-to-loops.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 6 now passes (3 readings) |
| /sections/20-loop-engineering/hill-climbing-traps.html | 2/5 (10 of 12) | 2/5 (10 of 12) |  |
| /sections/20-loop-engineering/long-running-autonomy.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 6 now passes (3 readings) |
| /sections/20-loop-engineering/self-improving-harness.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 6 now passes (3 readings) (1 awaiting more readings) |
| /sections/20-loop-engineering/self-improving-systems.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 6 now passes (3 readings) |
| sections-20-loop-engineering-start-monday | 3/5 (12 of 12) | not judged | |
| sections-20-loop-engineering-the-ratchet | 3/5 (11 of 12) | not judged | |
| sections-21-agent-management-science-verification-and-trust | 3/5 (10 of 12) | not judged | |
| sections-24-evaluations | 3/5 (12 of 12) | not judged | |
| sections-24-evaluations-case-study-green-checks-broken-page | 2/5 (10 of 12) | not judged | |
| sections-24-evaluations-controls-and-ablations | 3/5 (11 of 12) | not judged | |
| sections-24-evaluations-graders | 3/5 (11 of 12) | not judged | |
| sections-24-evaluations-model-judges | 3/5 (11 of 12) | not judged | |
| sections-24-evaluations-repeated-runs | 3/5 (11 of 12) | not judged | |
| /talk/loop-engineering/ | 2/5 (4 of 12) | 2/5 (7 of 12) | 3 now passes (3 readings), 4 now passes (3 readings), 8 now passes (3 readings) |

hold: 3 changed verdicts await 6 more readings (page_judge.py reread)

## Readings, round 5

```bash
python3 scripts/page_judge.py reread --captures <captures of b28e65f> --run evals/quality/runs/b28e65f --needed needed.json
```

Exit code 0.

```text
sections-20-loop-engineering-self-improving-harness: criterion 6 readings pass, pass, fail, fail, pass
sections-20-loop-engineering-case-studies: criterion 4 readings fail, pass, pass, pass, pass
sections-20-loop-engineering-case-studies: criterion 6 readings pass, fail, pass, pass, fail
{"calls": 6, "input_tokens": 25316, "output_tokens": 3125, "cache_read_tokens": 94050, "cache_write_tokens": 0, "cost_usd": 0.200831}
```

## Comparison 7, after the readings

```bash
python3 -I scripts/page_score.py d4eef2e b28e65f --needed needed.json
```

Exit code 0, keep.

| Page | Before | After | Criteria that changed |
|---|---|---|---|
| sections-10-orchestration-goals-and-loops | 3/5 (11 of 12) | not judged | |
| sections-10-orchestration-hill-climbing | 2/5 (7 of 12) | not judged | |
| sections-12-testing-oracle-integrity | 3/5 (9 of 12) | not judged | |
| sections-16-logging-and-evaluation-evaluating-changes | 3/5 (11 of 12) | not judged | |
| sections-16-logging-and-evaluation-pass-at-k | 3/5 (11 of 12) | not judged | |
| /sections/17-building-a-harness/self-improving-harnesses.html | 2/5 (9 of 12) | 2/5 (10 of 12) | 4 now passes (3 readings), 6 now fails (5 readings), 12 now passes (3 readings) |
| sections-19-chat-and-desktop-clients-harness-habits-in-a-chat-app | 3/5 (12 of 12) | not judged | |
| sections-20-loop-engineering | 3/5 (11 of 12) | not judged | |
| /sections/20-loop-engineering/anatomy-of-an-eval-loop.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| sections-20-loop-engineering-beginner-on-ramp | 3/5 (11 of 12) | not judged | |
| /sections/20-loop-engineering/case-studies.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 4 unchanged (5 readings), 6 now passes (5 readings) |
| /sections/20-loop-engineering/from-prompts-to-loops.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 6 now passes (3 readings) |
| /sections/20-loop-engineering/hill-climbing-traps.html | 2/5 (10 of 12) | 2/5 (10 of 12) |  |
| /sections/20-loop-engineering/long-running-autonomy.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 6 now passes (3 readings) |
| /sections/20-loop-engineering/self-improving-harness.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 6 now passes (5 readings) |
| /sections/20-loop-engineering/self-improving-systems.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 6 now passes (3 readings) |
| sections-20-loop-engineering-start-monday | 3/5 (12 of 12) | not judged | |
| sections-20-loop-engineering-the-ratchet | 3/5 (11 of 12) | not judged | |
| sections-21-agent-management-science-verification-and-trust | 3/5 (10 of 12) | not judged | |
| sections-24-evaluations | 3/5 (12 of 12) | not judged | |
| sections-24-evaluations-case-study-green-checks-broken-page | 2/5 (10 of 12) | not judged | |
| sections-24-evaluations-controls-and-ablations | 3/5 (11 of 12) | not judged | |
| sections-24-evaluations-graders | 3/5 (11 of 12) | not judged | |
| sections-24-evaluations-model-judges | 3/5 (11 of 12) | not judged | |
| sections-24-evaluations-repeated-runs | 3/5 (11 of 12) | not judged | |
| /talk/loop-engineering/ | 2/5 (4 of 12) | 2/5 (7 of 12) | 3 now passes (3 readings), 4 now passes (3 readings), 8 now passes (3 readings) |

keep: no page scores lower than the kept version

## Comparison 8, with the pages judged since

```bash
python3 -I scripts/page_score.py d4eef2e b28e65f --needed needed.json
```

Exit code 3, hold.

| Page | Before | After | Criteria that changed |
|---|---|---|---|
| sections-10-orchestration-goals-and-loops | 3/5 (11 of 12) | not judged | |
| sections-10-orchestration-hill-climbing | 2/5 (7 of 12) | not judged | |
| sections-12-testing-oracle-integrity | 3/5 (9 of 12) | not judged | |
| sections-16-logging-and-evaluation-evaluating-changes | 3/5 (11 of 12) | not judged | |
| sections-16-logging-and-evaluation-pass-at-k | 3/5 (11 of 12) | not judged | |
| /sections/17-building-a-harness/self-improving-harnesses.html | 2/5 (9 of 12) | 2/5 (10 of 12) | 4 now passes (3 readings), 6 now fails (5 readings), 12 now passes (3 readings) |
| sections-19-chat-and-desktop-clients-harness-habits-in-a-chat-app | 3/5 (12 of 12) | not judged | |
| /sections/20-loop-engineering/ | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/20-loop-engineering/anatomy-of-an-eval-loop.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/20-loop-engineering/beginner-on-ramp.html | 3/5 (11 of 12) | 3/5 (12 of 12) | 10 now passes (1 reading) (1 awaiting more readings) |
| /sections/20-loop-engineering/case-studies.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 4 unchanged (5 readings), 6 now passes (5 readings) |
| /sections/20-loop-engineering/from-prompts-to-loops.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 6 now passes (3 readings) |
| /sections/20-loop-engineering/hill-climbing-traps.html | 2/5 (10 of 12) | 2/5 (10 of 12) |  |
| /sections/20-loop-engineering/long-running-autonomy.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 6 now passes (3 readings) |
| /sections/20-loop-engineering/self-improving-harness.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 6 now passes (5 readings) |
| /sections/20-loop-engineering/self-improving-systems.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 6 now passes (3 readings) |
| sections-20-loop-engineering-start-monday | 3/5 (12 of 12) | not judged | |
| /sections/20-loop-engineering/the-ratchet.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| sections-21-agent-management-science-verification-and-trust | 3/5 (10 of 12) | not judged | |
| /sections/24-evaluations/ | 3/5 (12 of 12) | 3/5 (12 of 12) |  |
| /sections/24-evaluations/case-study-green-checks-broken-page.html | 2/5 (10 of 12) | 2/5 (10 of 12) |  |
| /sections/24-evaluations/controls-and-ablations.html | 3/5 (11 of 12) | 3/5 (12 of 12) | 10 now passes (1 reading) (1 awaiting more readings) |
| /sections/24-evaluations/graders.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/24-evaluations/model-judges.html | 3/5 (11 of 12) | 3/5 (12 of 12) | 10 now passes (1 reading) (1 awaiting more readings) |
| /sections/24-evaluations/repeated-runs.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /talk/loop-engineering/ | 2/5 (4 of 12) | 2/5 (7 of 12) | 3 now passes (3 readings), 4 now passes (3 readings), 8 now passes (3 readings) |

hold: 3 changed verdicts await 6 more readings (page_judge.py reread)

## Readings, round 6

```bash
python3 scripts/page_judge.py reread --captures <captures of b28e65f> --run evals/quality/runs/b28e65f --needed needed.json
```

Exit code 0.

```text
sections-24-evaluations-model-judges: criterion 10 readings pass, pass, pass
sections-20-loop-engineering-beginner-on-ramp: criterion 10 readings pass, fail, pass
sections-24-evaluations-controls-and-ablations: criterion 10 readings pass, pass, fail
{"calls": 6, "input_tokens": 660, "output_tokens": 4350, "cache_read_tokens": 23686, "cache_write_tokens": 13630, "cost_usd": 0.17878}
```

## Comparison 9, after the readings

```bash
python3 -I scripts/page_score.py d4eef2e b28e65f --needed needed.json
```

Exit code 3, hold.

| Page | Before | After | Criteria that changed |
|---|---|---|---|
| sections-10-orchestration-goals-and-loops | 3/5 (11 of 12) | not judged | |
| sections-10-orchestration-hill-climbing | 2/5 (7 of 12) | not judged | |
| sections-12-testing-oracle-integrity | 3/5 (9 of 12) | not judged | |
| sections-16-logging-and-evaluation-evaluating-changes | 3/5 (11 of 12) | not judged | |
| sections-16-logging-and-evaluation-pass-at-k | 3/5 (11 of 12) | not judged | |
| /sections/17-building-a-harness/self-improving-harnesses.html | 2/5 (9 of 12) | 2/5 (10 of 12) | 4 now passes (3 readings), 6 now fails (5 readings), 12 now passes (3 readings) |
| sections-19-chat-and-desktop-clients-harness-habits-in-a-chat-app | 3/5 (12 of 12) | not judged | |
| /sections/20-loop-engineering/ | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/20-loop-engineering/anatomy-of-an-eval-loop.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/20-loop-engineering/beginner-on-ramp.html | 3/5 (11 of 12) | 3/5 (12 of 12) | 10 now passes (3 readings) (1 awaiting more readings) |
| /sections/20-loop-engineering/case-studies.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 4 unchanged (5 readings), 6 now passes (5 readings) |
| /sections/20-loop-engineering/from-prompts-to-loops.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 6 now passes (3 readings) |
| /sections/20-loop-engineering/hill-climbing-traps.html | 2/5 (10 of 12) | 2/5 (10 of 12) |  |
| /sections/20-loop-engineering/long-running-autonomy.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 6 now passes (3 readings) |
| /sections/20-loop-engineering/self-improving-harness.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 6 now passes (5 readings) |
| /sections/20-loop-engineering/self-improving-systems.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 6 now passes (3 readings) |
| sections-20-loop-engineering-start-monday | 3/5 (12 of 12) | not judged | |
| /sections/20-loop-engineering/the-ratchet.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| sections-21-agent-management-science-verification-and-trust | 3/5 (10 of 12) | not judged | |
| /sections/24-evaluations/ | 3/5 (12 of 12) | 3/5 (12 of 12) |  |
| /sections/24-evaluations/case-study-green-checks-broken-page.html | 2/5 (10 of 12) | 2/5 (10 of 12) |  |
| /sections/24-evaluations/controls-and-ablations.html | 3/5 (11 of 12) | 3/5 (12 of 12) | 10 now passes (3 readings) (1 awaiting more readings) |
| /sections/24-evaluations/graders.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/24-evaluations/model-judges.html | 3/5 (11 of 12) | 3/5 (12 of 12) | 10 now passes (3 readings) |
| /sections/24-evaluations/repeated-runs.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /talk/loop-engineering/ | 2/5 (4 of 12) | 2/5 (7 of 12) | 3 now passes (3 readings), 4 now passes (3 readings), 8 now passes (3 readings) |

hold: 2 changed verdicts await 4 more readings (page_judge.py reread)

## Readings, round 7

```bash
python3 scripts/page_judge.py reread --captures <captures of b28e65f> --run evals/quality/runs/b28e65f --needed needed.json
```

Exit code 0.

```text
sections-24-evaluations-controls-and-ablations: criterion 10 readings pass, pass, fail, pass, fail
sections-20-loop-engineering-beginner-on-ramp: criterion 10 readings pass, fail, pass, fail, fail
{"calls": 4, "input_tokens": 440, "output_tokens": 3243, "cache_read_tokens": 24930, "cache_write_tokens": 0, "cost_usd": 0.078767}
```

## Comparison 10, after the readings

```bash
python3 -I scripts/page_score.py d4eef2e b28e65f --needed needed.json
```

Exit code 0, keep.

| Page | Before | After | Criteria that changed |
|---|---|---|---|
| sections-10-orchestration-goals-and-loops | 3/5 (11 of 12) | not judged | |
| sections-10-orchestration-hill-climbing | 2/5 (7 of 12) | not judged | |
| sections-12-testing-oracle-integrity | 3/5 (9 of 12) | not judged | |
| sections-16-logging-and-evaluation-evaluating-changes | 3/5 (11 of 12) | not judged | |
| sections-16-logging-and-evaluation-pass-at-k | 3/5 (11 of 12) | not judged | |
| /sections/17-building-a-harness/self-improving-harnesses.html | 2/5 (9 of 12) | 2/5 (10 of 12) | 4 now passes (3 readings), 6 now fails (5 readings), 12 now passes (3 readings) |
| sections-19-chat-and-desktop-clients-harness-habits-in-a-chat-app | 3/5 (12 of 12) | not judged | |
| /sections/20-loop-engineering/ | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/20-loop-engineering/anatomy-of-an-eval-loop.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/20-loop-engineering/beginner-on-ramp.html | 3/5 (11 of 12) | 3/5 (11 of 12) | 10 unchanged (5 readings) |
| /sections/20-loop-engineering/case-studies.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 4 unchanged (5 readings), 6 now passes (5 readings) |
| /sections/20-loop-engineering/from-prompts-to-loops.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 6 now passes (3 readings) |
| /sections/20-loop-engineering/hill-climbing-traps.html | 2/5 (10 of 12) | 2/5 (10 of 12) |  |
| /sections/20-loop-engineering/long-running-autonomy.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 6 now passes (3 readings) |
| /sections/20-loop-engineering/self-improving-harness.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 6 now passes (5 readings) |
| /sections/20-loop-engineering/self-improving-systems.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 6 now passes (3 readings) |
| sections-20-loop-engineering-start-monday | 3/5 (12 of 12) | not judged | |
| /sections/20-loop-engineering/the-ratchet.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| sections-21-agent-management-science-verification-and-trust | 3/5 (10 of 12) | not judged | |
| /sections/24-evaluations/ | 3/5 (12 of 12) | 3/5 (12 of 12) |  |
| /sections/24-evaluations/case-study-green-checks-broken-page.html | 2/5 (10 of 12) | 2/5 (10 of 12) |  |
| /sections/24-evaluations/controls-and-ablations.html | 3/5 (11 of 12) | 3/5 (12 of 12) | 10 now passes (5 readings) |
| /sections/24-evaluations/graders.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/24-evaluations/model-judges.html | 3/5 (11 of 12) | 3/5 (12 of 12) | 10 now passes (3 readings) |
| /sections/24-evaluations/repeated-runs.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /talk/loop-engineering/ | 2/5 (4 of 12) | 2/5 (7 of 12) | 3 now passes (3 readings), 4 now passes (3 readings), 8 now passes (3 readings) |

keep: no page scores lower than the kept version

## Comparison 11, with the pages judged since

```bash
python3 -I scripts/page_score.py d4eef2e b28e65f --needed needed.json
```

Exit code 3, hold.

| Page | Before | After | Criteria that changed |
|---|---|---|---|
| sections-10-orchestration-goals-and-loops | 3/5 (11 of 12) | not judged | |
| sections-10-orchestration-hill-climbing | 2/5 (7 of 12) | not judged | |
| sections-12-testing-oracle-integrity | 3/5 (9 of 12) | not judged | |
| /sections/16-logging-and-evaluation/evaluating-changes.html | 3/5 (11 of 12) | 2/5 (9 of 12) | 4 now fails (1 reading), 6 now fails (1 reading) (2 awaiting more readings) |
| /sections/16-logging-and-evaluation/pass-at-k.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/17-building-a-harness/self-improving-harnesses.html | 2/5 (9 of 12) | 2/5 (10 of 12) | 4 now passes (3 readings), 6 now fails (5 readings), 12 now passes (3 readings) |
| sections-19-chat-and-desktop-clients-harness-habits-in-a-chat-app | 3/5 (12 of 12) | not judged | |
| /sections/20-loop-engineering/ | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/20-loop-engineering/anatomy-of-an-eval-loop.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/20-loop-engineering/beginner-on-ramp.html | 3/5 (11 of 12) | 3/5 (11 of 12) | 10 unchanged (5 readings) |
| /sections/20-loop-engineering/case-studies.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 4 unchanged (5 readings), 6 now passes (5 readings) |
| /sections/20-loop-engineering/from-prompts-to-loops.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 6 now passes (3 readings) |
| /sections/20-loop-engineering/hill-climbing-traps.html | 2/5 (10 of 12) | 2/5 (10 of 12) |  |
| /sections/20-loop-engineering/long-running-autonomy.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 6 now passes (3 readings) |
| /sections/20-loop-engineering/self-improving-harness.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 6 now passes (5 readings) |
| /sections/20-loop-engineering/self-improving-systems.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 6 now passes (3 readings) |
| sections-20-loop-engineering-start-monday | 3/5 (12 of 12) | not judged | |
| /sections/20-loop-engineering/the-ratchet.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| sections-21-agent-management-science-verification-and-trust | 3/5 (10 of 12) | not judged | |
| /sections/24-evaluations/ | 3/5 (12 of 12) | 3/5 (12 of 12) |  |
| /sections/24-evaluations/case-study-green-checks-broken-page.html | 2/5 (10 of 12) | 2/5 (10 of 12) |  |
| /sections/24-evaluations/controls-and-ablations.html | 3/5 (11 of 12) | 3/5 (12 of 12) | 10 now passes (5 readings) |
| /sections/24-evaluations/graders.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/24-evaluations/model-judges.html | 3/5 (11 of 12) | 3/5 (12 of 12) | 10 now passes (3 readings) |
| /sections/24-evaluations/repeated-runs.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /talk/loop-engineering/ | 2/5 (4 of 12) | 2/5 (7 of 12) | 3 now passes (3 readings), 4 now passes (3 readings), 8 now passes (3 readings) |

hold: 2 changed verdicts await 4 more readings (page_judge.py reread)

## Readings, round 8

```bash
python3 scripts/page_judge.py reread --captures <captures of b28e65f> --run evals/quality/runs/b28e65f --needed needed.json
```

Exit code 0.

```text
sections-16-logging-and-evaluation-evaluating-changes: criterion 4 readings fail, pass, pass
sections-16-logging-and-evaluation-evaluating-changes: criterion 6 readings fail, pass, pass
{"calls": 4, "input_tokens": 32476, "output_tokens": 2144, "cache_read_tokens": 79220, "cache_write_tokens": 0, "cost_usd": 0.207491}
```

## Comparison 12, after the readings

```bash
python3 -I scripts/page_score.py d4eef2e b28e65f --needed needed.json
```

Exit code 3, hold.

| Page | Before | After | Criteria that changed |
|---|---|---|---|
| sections-10-orchestration-goals-and-loops | 3/5 (11 of 12) | not judged | |
| /sections/10-orchestration/hill-climbing.html | 2/5 (7 of 12) | 2/5 (7 of 12) |  |
| sections-12-testing-oracle-integrity | 3/5 (9 of 12) | not judged | |
| /sections/16-logging-and-evaluation/evaluating-changes.html | 3/5 (11 of 12) | 3/5 (11 of 12) | 4 unchanged (3 readings), 6 unchanged (3 readings) (2 awaiting more readings) |
| /sections/16-logging-and-evaluation/pass-at-k.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/17-building-a-harness/self-improving-harnesses.html | 2/5 (9 of 12) | 2/5 (10 of 12) | 4 now passes (3 readings), 6 now fails (5 readings), 12 now passes (3 readings) |
| sections-19-chat-and-desktop-clients-harness-habits-in-a-chat-app | 3/5 (12 of 12) | not judged | |
| /sections/20-loop-engineering/ | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/20-loop-engineering/anatomy-of-an-eval-loop.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/20-loop-engineering/beginner-on-ramp.html | 3/5 (11 of 12) | 3/5 (11 of 12) | 10 unchanged (5 readings) |
| /sections/20-loop-engineering/case-studies.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 4 unchanged (5 readings), 6 now passes (5 readings) |
| /sections/20-loop-engineering/from-prompts-to-loops.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 6 now passes (3 readings) |
| /sections/20-loop-engineering/hill-climbing-traps.html | 2/5 (10 of 12) | 2/5 (10 of 12) |  |
| /sections/20-loop-engineering/long-running-autonomy.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 6 now passes (3 readings) |
| /sections/20-loop-engineering/self-improving-harness.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 6 now passes (5 readings) |
| /sections/20-loop-engineering/self-improving-systems.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 6 now passes (3 readings) |
| sections-20-loop-engineering-start-monday | 3/5 (12 of 12) | not judged | |
| /sections/20-loop-engineering/the-ratchet.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| sections-21-agent-management-science-verification-and-trust | 3/5 (10 of 12) | not judged | |
| /sections/24-evaluations/ | 3/5 (12 of 12) | 3/5 (12 of 12) |  |
| /sections/24-evaluations/case-study-green-checks-broken-page.html | 2/5 (10 of 12) | 2/5 (10 of 12) |  |
| /sections/24-evaluations/controls-and-ablations.html | 3/5 (11 of 12) | 3/5 (12 of 12) | 10 now passes (5 readings) |
| /sections/24-evaluations/graders.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/24-evaluations/model-judges.html | 3/5 (11 of 12) | 3/5 (12 of 12) | 10 now passes (3 readings) |
| /sections/24-evaluations/repeated-runs.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /talk/loop-engineering/ | 2/5 (4 of 12) | 2/5 (7 of 12) | 3 now passes (3 readings), 4 now passes (3 readings), 8 now passes (3 readings) |

hold: 2 changed verdicts await 4 more readings (page_judge.py reread)

## Readings, round 9

```bash
python3 scripts/page_judge.py reread --captures <captures of b28e65f> --run evals/quality/runs/b28e65f --needed needed.json
```

Exit code 0.

```text
sections-16-logging-and-evaluation-evaluating-changes: criterion 6 readings fail, pass, pass, fail, pass
sections-16-logging-and-evaluation-evaluating-changes: criterion 4 readings fail, pass, pass, pass, pass
{"calls": 4, "input_tokens": 32476, "output_tokens": 2115, "cache_read_tokens": 79220, "cache_write_tokens": 0, "cost_usd": 0.206853}
```

## Comparison 13, after the readings

```bash
python3 -I scripts/page_score.py d4eef2e b28e65f --needed needed.json
```

Exit code 0, keep.

| Page | Before | After | Criteria that changed |
|---|---|---|---|
| sections-10-orchestration-goals-and-loops | 3/5 (11 of 12) | not judged | |
| /sections/10-orchestration/hill-climbing.html | 2/5 (7 of 12) | 2/5 (7 of 12) |  |
| sections-12-testing-oracle-integrity | 3/5 (9 of 12) | not judged | |
| /sections/16-logging-and-evaluation/evaluating-changes.html | 3/5 (11 of 12) | 3/5 (11 of 12) | 4 unchanged (5 readings), 6 unchanged (5 readings) |
| /sections/16-logging-and-evaluation/pass-at-k.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/17-building-a-harness/self-improving-harnesses.html | 2/5 (9 of 12) | 2/5 (10 of 12) | 4 now passes (3 readings), 6 now fails (5 readings), 12 now passes (3 readings) |
| sections-19-chat-and-desktop-clients-harness-habits-in-a-chat-app | 3/5 (12 of 12) | not judged | |
| /sections/20-loop-engineering/ | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/20-loop-engineering/anatomy-of-an-eval-loop.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/20-loop-engineering/beginner-on-ramp.html | 3/5 (11 of 12) | 3/5 (11 of 12) | 10 unchanged (5 readings) |
| /sections/20-loop-engineering/case-studies.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 4 unchanged (5 readings), 6 now passes (5 readings) |
| /sections/20-loop-engineering/from-prompts-to-loops.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 6 now passes (3 readings) |
| /sections/20-loop-engineering/hill-climbing-traps.html | 2/5 (10 of 12) | 2/5 (10 of 12) |  |
| /sections/20-loop-engineering/long-running-autonomy.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 6 now passes (3 readings) |
| /sections/20-loop-engineering/self-improving-harness.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 6 now passes (5 readings) |
| /sections/20-loop-engineering/self-improving-systems.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 6 now passes (3 readings) |
| sections-20-loop-engineering-start-monday | 3/5 (12 of 12) | not judged | |
| /sections/20-loop-engineering/the-ratchet.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/21-agent-management-science/verification-and-trust.html | 3/5 (10 of 12) | 3/5 (10 of 12) |  |
| /sections/24-evaluations/ | 3/5 (12 of 12) | 3/5 (12 of 12) |  |
| /sections/24-evaluations/case-study-green-checks-broken-page.html | 2/5 (10 of 12) | 2/5 (10 of 12) |  |
| /sections/24-evaluations/controls-and-ablations.html | 3/5 (11 of 12) | 3/5 (12 of 12) | 10 now passes (5 readings) |
| /sections/24-evaluations/graders.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/24-evaluations/model-judges.html | 3/5 (11 of 12) | 3/5 (12 of 12) | 10 now passes (3 readings) |
| /sections/24-evaluations/repeated-runs.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /talk/loop-engineering/ | 2/5 (4 of 12) | 2/5 (7 of 12) | 3 now passes (3 readings), 4 now passes (3 readings), 8 now passes (3 readings) |

keep: no page scores lower than the kept version

## Comparison 14, with the pages judged since

```bash
python3 -I scripts/page_score.py d4eef2e b28e65f --needed needed.json
```

Exit code 0, keep.

| Page | Before | After | Criteria that changed |
|---|---|---|---|
| /sections/10-orchestration/goals-and-loops.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/10-orchestration/hill-climbing.html | 2/5 (7 of 12) | 2/5 (7 of 12) |  |
| /sections/12-testing/oracle-integrity.html | 3/5 (9 of 12) | 3/5 (9 of 12) |  |
| /sections/16-logging-and-evaluation/evaluating-changes.html | 3/5 (11 of 12) | 3/5 (11 of 12) | 4 unchanged (5 readings), 6 unchanged (5 readings) |
| /sections/16-logging-and-evaluation/pass-at-k.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/17-building-a-harness/self-improving-harnesses.html | 2/5 (9 of 12) | 2/5 (10 of 12) | 4 now passes (3 readings), 6 now fails (5 readings), 12 now passes (3 readings) |
| /sections/19-chat-and-desktop-clients/harness-habits-in-a-chat-app.html | 3/5 (12 of 12) | 3/5 (12 of 12) |  |
| /sections/20-loop-engineering/ | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/20-loop-engineering/anatomy-of-an-eval-loop.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/20-loop-engineering/beginner-on-ramp.html | 3/5 (11 of 12) | 3/5 (11 of 12) | 10 unchanged (5 readings) |
| /sections/20-loop-engineering/case-studies.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 4 unchanged (5 readings), 6 now passes (5 readings) |
| /sections/20-loop-engineering/from-prompts-to-loops.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 6 now passes (3 readings) |
| /sections/20-loop-engineering/hill-climbing-traps.html | 2/5 (10 of 12) | 2/5 (10 of 12) |  |
| /sections/20-loop-engineering/long-running-autonomy.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 6 now passes (3 readings) |
| /sections/20-loop-engineering/self-improving-harness.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 6 now passes (5 readings) |
| /sections/20-loop-engineering/self-improving-systems.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 6 now passes (3 readings) |
| /sections/20-loop-engineering/start-monday.html | 3/5 (12 of 12) | 3/5 (12 of 12) |  |
| /sections/20-loop-engineering/the-ratchet.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/21-agent-management-science/verification-and-trust.html | 3/5 (10 of 12) | 3/5 (10 of 12) |  |
| /sections/24-evaluations/ | 3/5 (12 of 12) | 3/5 (12 of 12) |  |
| /sections/24-evaluations/case-study-green-checks-broken-page.html | 2/5 (10 of 12) | 2/5 (10 of 12) |  |
| /sections/24-evaluations/controls-and-ablations.html | 3/5 (11 of 12) | 3/5 (12 of 12) | 10 now passes (5 readings) |
| /sections/24-evaluations/graders.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/24-evaluations/model-judges.html | 3/5 (11 of 12) | 3/5 (12 of 12) | 10 now passes (3 readings) |
| /sections/24-evaluations/repeated-runs.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /talk/loop-engineering/ | 2/5 (4 of 12) | 2/5 (7 of 12) | 3 now passes (3 readings), 4 now passes (3 readings), 8 now passes (3 readings) |

keep: no page scores lower than the kept version
