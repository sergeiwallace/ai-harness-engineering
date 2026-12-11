# Keep rule: `645cfc4` to `d4eef2e`

The outcome is revert, exit 4, after five rounds of further readings. Four of the 26 pages score
lower than at `645cfc4`. The script's last line is "revert: 4 page(s) score lower than the kept
version".

`645cfc4` is the last kept table. It holds the same first readings as `e494454` for the 18 talk
pages. `d4eef2e` is main after round 2 of the climb, which edited eight pages. Main moved to
`529c935` while this was run. That commit changes no rendered file. Both runs were judged by
`judge-593e49d653fa75cd`, under the rule that settles a changed verdict by the majority of three
or five readings.

## The verdicts that decide it

| Page | Before | After | Criterion | Readings, in order | Stored at `645cfc4` |
|---|---|---|---|---|---|
| Self-improving harness research | 2/5 (10 of 12) | 2/5 (9 of 12) | 4 Visual quality, now fails | fail, fail, fail | pass, pass, pass |
| | | | 12 Story order, now fails | fail, pass, fail, pass, fail | pass, fail, pass, fail, pass |
| From prompts to context to loops | 3/5 (11 of 12) | 2/5 (10 of 12) | 6 Skimmable, now fails | fail, fail, pass, fail, fail | pass, one reading |
| Hill-climbing and its traps | 3/5 (11 of 12) | 2/5 (10 of 12) | 6 Skimmable, now fails | fail, fail, pass, fail, fail | pass, fail, pass, pass, pass |
| Verification, trust and incentives | 3/5 (11 of 12) | 3/5 (10 of 12) | 11 Source support, now fails | fail, fail, pass, fail, fail | pass, one reading |

Round 2 edited the first of these four pages. It did not edit the other three. Their text is the
same at both commits. What changed on them is shared by every page: the includes for the page
head, the line under the title and the page navigation. On the one page compared section by
section, Start here: loops without a custom harness, every section moved by 50 to 80 px.

The judge's sentences for the verdicts above:

| Page | Criterion | Sentence |
|---|---|---|
| Self-improving harness research | 4 | In the outer-loop diagram on screens 2–3, the note 'the evaluator is outside the loop' is set much smaller than the other labels, so the diagram is not uniform. |
| Self-improving harness research | 12 | No why-it-matters section comes before how it works; the personal-harness stakes appear only after The common shape, evidence and counter-result sections. |
| From prompts to context to loops | 6 | The section "The inner loop: one task" makes two points: a four-step list of how the loop runs and a separate table of when it ends. |
| Hill-climbing and its traps | 6 | The "Why it matters" section stacks a chart and a six-row table covering several different traps, so it makes more than one point to absorb in seconds. |
| Verification, trust and incentives | 11 | In the 'Verify the record' section's expandable block, the finding that agents report work they did not do points to another site page, not the Sources list. |

## What was decided

These are the coordinator's decisions on the pages that decide the outcome. The outcome above
stays as the script printed it.

1. From prompts to context to loops: a measurement correction, not a regression caused by
   round 2. Round 2 did not edit the page. The pass stored at `645cfc4` was one reading, and the
   majority of five readings of the same section says fail. There is no worse version to remove,
   so nothing is reverted. The section the judge names is split in round 3.
2. Hill-climbing and its traps: no revert, for the same reason. Its text is the same as in the
   kept version.
3. Self-improving harness research: fixed forward, with a deadline. Criterion 6, the target of
   the round 2 edit, now passes on three of three readings. The two new fails are fixed in
   round 3. If the page read after round 3 does not reach at least 10 of 12, the page goes back
   to its content at `645cfc4`.

Verification, trust and incentives settled after those decisions were made. No decision on it is
recorded here.

## The eight pages round 2 edited

| Page | Before | After | Criteria whose settled verdict changed |
|---|---|---|---|
| Case studies | 2/5 (10 of 12) | 2/5 (10 of 12) | none. 6 and 10 still fail, one reading each |
| Long-running autonomy with a person in the loop | 2/5 (10 of 12) | 2/5 (10 of 12) | none. 6 read pass, fail, fail, fail, pass and still fails |
| The self-improving harness | 2/5 (10 of 12) | 2/5 (10 of 12) | none. 6 and 10 still fail, one reading each |
| Self-improving systems | 2/5 (10 of 12) | 2/5 (10 of 12) | none. 6 and 10 still fail, one reading each |
| How to start on Monday | 2/5 (10 of 12) | 3/5 (12 of 12) | 6 and 10 now pass, three of three each |
| Loop Engineering | 3/5 (10 of 12) | 3/5 (11 of 12) | 12 now passes, three of three. 4 read fail, pass, pass, pass, pass and still passes |
| Self-improving harness research | 2/5 (10 of 12) | 2/5 (9 of 12) | 6 now passes, three of three. 4 and 12 now fail |
| Harness habits in a chat app | 2/5 (8 of 12) | 3/5 (12 of 12) | 9, 10, 11 and 12 now pass, three of three each |

The talk landing page, edited by two other changes since `645cfc4`, goes from 2/5 (3 of 12) to
2/5 (4 of 12): criterion 5 now passes on three of three readings.

## What moved

| | `645cfc4` | `d4eef2e` |
|---|---|---|
| The 18 talk pages at 1/5 | 0 | 0 |
| The 18 talk pages at 2/5 | 7 | 8 |
| The 18 talk pages at 3/5 | 11 | 10 |
| All 26 pages at 1/5 | 0 | 0 |
| All 26 pages at 2/5 | 11 | 10 |
| All 26 pages at 3/5 | 15 | 16 |

Among the 18, How to start on Monday rose to 3/5. From prompts to context to loops and
Hill-climbing and its traps fell to 2/5, on pages round 2 did not edit. Among the eight linked
pages, Harness habits in a chat app and Test tampering and oracle integrity rose to 3/5.

## What the readings showed

| | Count |
|---|---|
| Pages judged again | 26. The shared change above alters every capture, so no verdict was carried |
| Verdicts whose first reading differed from the one stored at `645cfc4` | 19 |
| Of those, three readings that all agree | 11 |
| Of those, three readings that split and went to five | 8 |
| Further readings made | 54 calls, 1.63 US dollars at list price |

Six of the eight splits are on criterion 6 or on a verdict that had already split at `645cfc4`.
On Hill-climbing and its traps the same section text has now been read ten times for criterion 6
across the two commits: five pass, five fail.

## How the rounds were run

The first three comparisons were made while the capture was still running, on the pages judged by
then. Pages not yet judged show as "not judged" in those tables. Rounds 4 and 5 and the last
comparison were made on all 26 pages.

The table for this commit is [d4eef2e.md](d4eef2e.md).

## First comparison

```bash
python3 -I scripts/page_score.py 645cfc4 d4eef2e --needed needed.json
```

Exit code 3, hold.

| Page | Before | After | Criteria that changed |
|---|---|---|---|
| sections-10-orchestration-goals-and-loops | 3/5 (11 of 12) | not judged | |
| sections-10-orchestration-hill-climbing | 2/5 (7 of 12) | not judged | |
| sections-12-testing-oracle-integrity | 2/5 (8 of 12) | not judged | |
| sections-16-logging-and-evaluation-evaluating-changes | 3/5 (11 of 12) | not judged | |
| sections-16-logging-and-evaluation-pass-at-k | 3/5 (11 of 12) | not judged | |
| /sections/17-building-a-harness/self-improving-harnesses.html | 2/5 (10 of 12) | 2/5 (9 of 12) | 4 now fails (1 reading), 6 now passes (1 reading), 12 now fails (1 reading) (3 awaiting more readings) |
| /sections/19-chat-and-desktop-clients/harness-habits-in-a-chat-app.html | 2/5 (8 of 12) | 3/5 (12 of 12) | 9 now passes (1 reading), 10 now passes (1 reading), 11 now passes (1 reading), 12 now passes (1 reading) (4 awaiting more readings) |
| /sections/20-loop-engineering/ | 3/5 (10 of 12) | 2/5 (10 of 12) | 4 now fails (1 reading), 12 now passes (1 reading) (2 awaiting more readings) |
| /sections/20-loop-engineering/anatomy-of-an-eval-loop.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/20-loop-engineering/beginner-on-ramp.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/20-loop-engineering/case-studies.html | 2/5 (10 of 12) | 2/5 (10 of 12) |  |
| /sections/20-loop-engineering/from-prompts-to-loops.html | 3/5 (11 of 12) | 2/5 (10 of 12) | 6 now fails (1 reading) (1 awaiting more readings) |
| sections-20-loop-engineering-hill-climbing-traps | 3/5 (11 of 12) | not judged | |
| /sections/20-loop-engineering/long-running-autonomy.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 6 now passes (1 reading) (1 awaiting more readings) |
| /sections/20-loop-engineering/self-improving-harness.html | 2/5 (10 of 12) | 2/5 (10 of 12) |  |
| /sections/20-loop-engineering/self-improving-systems.html | 2/5 (10 of 12) | 2/5 (10 of 12) |  |
| /sections/20-loop-engineering/start-monday.html | 2/5 (10 of 12) | 3/5 (12 of 12) | 6 now passes (1 reading), 10 now passes (1 reading) (2 awaiting more readings) |
| /sections/20-loop-engineering/the-ratchet.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| sections-21-agent-management-science-verification-and-trust | 3/5 (11 of 12) | not judged | |
| sections-24-evaluations | 3/5 (12 of 12) | not judged | |
| sections-24-evaluations-case-study-green-checks-broken-page | 2/5 (10 of 12) | not judged | |
| sections-24-evaluations-controls-and-ablations | 3/5 (11 of 12) | not judged | |
| /sections/24-evaluations/graders.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/24-evaluations/model-judges.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/24-evaluations/repeated-runs.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /talk/loop-engineering/ | 2/5 (3 of 12) | 2/5 (4 of 12) | 5 now passes (1 reading) (1 awaiting more readings) |

hold: 14 changed verdicts await 28 more readings (page_judge.py reread)

## Readings, round 1

```bash
python3 scripts/page_judge.py reread --captures <captures of d4eef2e> --run evals/quality/runs/d4eef2e --needed needed.json
```

Exit code 0.

```text
sections-19-chat-and-desktop-clients-harness-habits-in-a-chat-app: criterion 9 readings pass, pass, pass
sections-17-building-a-harness-self-improving-harnesses: criterion 12 readings fail, pass, fail
sections-17-building-a-harness-self-improving-harnesses: criterion 6 readings pass, pass, pass
sections-17-building-a-harness-self-improving-harnesses: criterion 4 readings fail, fail, fail
sections-19-chat-and-desktop-clients-harness-habits-in-a-chat-app: criterion 10 readings pass, pass, pass
sections-19-chat-and-desktop-clients-harness-habits-in-a-chat-app: criterion 11 readings pass, pass, pass
sections-19-chat-and-desktop-clients-harness-habits-in-a-chat-app: criterion 12 readings pass, pass, pass
sections-20-loop-engineering: criterion 12 readings pass, pass, pass
sections-20-loop-engineering: criterion 4 readings fail, pass, pass
sections-20-loop-engineering-from-prompts-to-loops: criterion 6 readings fail, fail, pass
sections-20-loop-engineering-start-monday: criterion 6 readings pass, pass, pass
sections-20-loop-engineering-long-running-autonomy: criterion 6 readings pass, fail, fail
talk-loop-engineering: criterion 5 readings pass, pass, pass
sections-20-loop-engineering-start-monday: criterion 10 readings pass, pass, pass
{"calls": 28, "input_tokens": 54368, "output_tokens": 11464, "cache_read_tokens": 165361, "cache_write_tokens": 99789, "cost_usd": 1.076646}
```

## Comparison 2, after the readings

```bash
python3 -I scripts/page_score.py 645cfc4 d4eef2e --needed needed.json
```

Exit code 3, hold.

| Page | Before | After | Criteria that changed |
|---|---|---|---|
| sections-10-orchestration-goals-and-loops | 3/5 (11 of 12) | not judged | |
| sections-10-orchestration-hill-climbing | 2/5 (7 of 12) | not judged | |
| sections-12-testing-oracle-integrity | 2/5 (8 of 12) | not judged | |
| sections-16-logging-and-evaluation-evaluating-changes | 3/5 (11 of 12) | not judged | |
| sections-16-logging-and-evaluation-pass-at-k | 3/5 (11 of 12) | not judged | |
| /sections/17-building-a-harness/self-improving-harnesses.html | 2/5 (10 of 12) | 2/5 (9 of 12) | 4 now fails (3 readings), 6 now passes (3 readings), 12 now fails (3 readings) (1 awaiting more readings) |
| /sections/19-chat-and-desktop-clients/harness-habits-in-a-chat-app.html | 2/5 (8 of 12) | 3/5 (12 of 12) | 9 now passes (3 readings), 10 now passes (3 readings), 11 now passes (3 readings), 12 now passes (3 readings) |
| /sections/20-loop-engineering/ | 3/5 (10 of 12) | 3/5 (11 of 12) | 4 unchanged (3 readings), 12 now passes (3 readings) (1 awaiting more readings) |
| /sections/20-loop-engineering/anatomy-of-an-eval-loop.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/20-loop-engineering/beginner-on-ramp.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/20-loop-engineering/case-studies.html | 2/5 (10 of 12) | 2/5 (10 of 12) |  |
| /sections/20-loop-engineering/from-prompts-to-loops.html | 3/5 (11 of 12) | 2/5 (10 of 12) | 6 now fails (3 readings) (1 awaiting more readings) |
| /sections/20-loop-engineering/hill-climbing-traps.html | 3/5 (11 of 12) | 2/5 (10 of 12) | 6 now fails (1 reading) (1 awaiting more readings) |
| /sections/20-loop-engineering/long-running-autonomy.html | 2/5 (10 of 12) | 2/5 (10 of 12) | 6 unchanged (3 readings) (1 awaiting more readings) |
| /sections/20-loop-engineering/self-improving-harness.html | 2/5 (10 of 12) | 2/5 (10 of 12) |  |
| /sections/20-loop-engineering/self-improving-systems.html | 2/5 (10 of 12) | 2/5 (10 of 12) |  |
| /sections/20-loop-engineering/start-monday.html | 2/5 (10 of 12) | 3/5 (12 of 12) | 6 now passes (3 readings), 10 now passes (3 readings) |
| /sections/20-loop-engineering/the-ratchet.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| sections-21-agent-management-science-verification-and-trust | 3/5 (11 of 12) | not judged | |
| sections-24-evaluations | 3/5 (12 of 12) | not judged | |
| sections-24-evaluations-case-study-green-checks-broken-page | 2/5 (10 of 12) | not judged | |
| sections-24-evaluations-controls-and-ablations | 3/5 (11 of 12) | not judged | |
| /sections/24-evaluations/graders.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/24-evaluations/model-judges.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/24-evaluations/repeated-runs.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /talk/loop-engineering/ | 2/5 (3 of 12) | 2/5 (4 of 12) | 5 now passes (3 readings) |

hold: 5 changed verdicts await 10 more readings (page_judge.py reread)

## Readings, round 2

```bash
python3 scripts/page_judge.py reread --captures <captures of d4eef2e> --run evals/quality/runs/d4eef2e --needed needed.json
```

Exit code 0.

```text
sections-20-loop-engineering-from-prompts-to-loops: criterion 6 readings fail, fail, pass, fail, fail
sections-17-building-a-harness-self-improving-harnesses: criterion 12 readings fail, pass, fail, pass, fail
sections-20-loop-engineering-hill-climbing-traps: criterion 6 readings fail, fail, pass
sections-20-loop-engineering: criterion 4 readings fail, pass, pass, pass, pass
sections-20-loop-engineering-long-running-autonomy: criterion 6 readings pass, fail, fail, fail, pass
{"calls": 10, "input_tokens": 25692, "output_tokens": 3971, "cache_read_tokens": 124788, "cache_write_tokens": 0, "cost_usd": 0.22786}
```

## Comparison 3, after the readings

```bash
python3 -I scripts/page_score.py 645cfc4 d4eef2e --needed needed.json
```

Exit code 3, hold.

| Page | Before | After | Criteria that changed |
|---|---|---|---|
| sections-10-orchestration-goals-and-loops | 3/5 (11 of 12) | not judged | |
| sections-10-orchestration-hill-climbing | 2/5 (7 of 12) | not judged | |
| sections-12-testing-oracle-integrity | 2/5 (8 of 12) | not judged | |
| /sections/16-logging-and-evaluation/evaluating-changes.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/16-logging-and-evaluation/pass-at-k.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/17-building-a-harness/self-improving-harnesses.html | 2/5 (10 of 12) | 2/5 (9 of 12) | 4 now fails (3 readings), 6 now passes (3 readings), 12 now fails (5 readings) (drop) |
| /sections/19-chat-and-desktop-clients/harness-habits-in-a-chat-app.html | 2/5 (8 of 12) | 3/5 (12 of 12) | 9 now passes (3 readings), 10 now passes (3 readings), 11 now passes (3 readings), 12 now passes (3 readings) |
| /sections/20-loop-engineering/ | 3/5 (10 of 12) | 3/5 (11 of 12) | 4 unchanged (5 readings), 12 now passes (3 readings) |
| /sections/20-loop-engineering/anatomy-of-an-eval-loop.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/20-loop-engineering/beginner-on-ramp.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/20-loop-engineering/case-studies.html | 2/5 (10 of 12) | 2/5 (10 of 12) |  |
| /sections/20-loop-engineering/from-prompts-to-loops.html | 3/5 (11 of 12) | 2/5 (10 of 12) | 6 now fails (5 readings) (drop) |
| /sections/20-loop-engineering/hill-climbing-traps.html | 3/5 (11 of 12) | 2/5 (10 of 12) | 6 now fails (3 readings) (1 awaiting more readings) |
| /sections/20-loop-engineering/long-running-autonomy.html | 2/5 (10 of 12) | 2/5 (10 of 12) | 6 unchanged (5 readings) |
| /sections/20-loop-engineering/self-improving-harness.html | 2/5 (10 of 12) | 2/5 (10 of 12) |  |
| /sections/20-loop-engineering/self-improving-systems.html | 2/5 (10 of 12) | 2/5 (10 of 12) |  |
| /sections/20-loop-engineering/start-monday.html | 2/5 (10 of 12) | 3/5 (12 of 12) | 6 now passes (3 readings), 10 now passes (3 readings) |
| /sections/20-loop-engineering/the-ratchet.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| sections-21-agent-management-science-verification-and-trust | 3/5 (11 of 12) | not judged | |
| /sections/24-evaluations/ | 3/5 (12 of 12) | 3/5 (12 of 12) |  |
| /sections/24-evaluations/case-study-green-checks-broken-page.html | 2/5 (10 of 12) | 2/5 (10 of 12) |  |
| /sections/24-evaluations/controls-and-ablations.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/24-evaluations/graders.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/24-evaluations/model-judges.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/24-evaluations/repeated-runs.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /talk/loop-engineering/ | 2/5 (3 of 12) | 2/5 (4 of 12) | 5 now passes (3 readings) |

hold: 1 changed verdicts await 2 more readings (page_judge.py reread)

## Readings, round 3

```bash
python3 scripts/page_judge.py reread --captures <captures of d4eef2e> --run evals/quality/runs/d4eef2e --needed needed.json
```

Exit code 0.

```text
sections-20-loop-engineering-hill-climbing-traps: criterion 6 readings fail, fail, pass, fail, fail
{"calls": 2, "input_tokens": 238, "output_tokens": 891, "cache_read_tokens": 14893, "cache_write_tokens": 14893, "cost_usd": 0.105837}
```

## Comparison 4, after the readings

```bash
python3 -I scripts/page_score.py 645cfc4 d4eef2e --needed needed.json
```

Exit code 3, hold.

| Page | Before | After | Criteria that changed |
|---|---|---|---|
| /sections/10-orchestration/goals-and-loops.html | 3/5 (11 of 12) | 2/5 (10 of 12) | 6 now fails (1 reading) (1 awaiting more readings) |
| /sections/10-orchestration/hill-climbing.html | 2/5 (7 of 12) | 2/5 (7 of 12) |  |
| /sections/12-testing/oracle-integrity.html | 2/5 (8 of 12) | 2/5 (8 of 12) | 5 now fails (1 reading), 6 now passes (1 reading) (2 awaiting more readings) |
| /sections/16-logging-and-evaluation/evaluating-changes.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/16-logging-and-evaluation/pass-at-k.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/17-building-a-harness/self-improving-harnesses.html | 2/5 (10 of 12) | 2/5 (9 of 12) | 4 now fails (3 readings), 6 now passes (3 readings), 12 now fails (5 readings) (drop) |
| /sections/19-chat-and-desktop-clients/harness-habits-in-a-chat-app.html | 2/5 (8 of 12) | 3/5 (12 of 12) | 9 now passes (3 readings), 10 now passes (3 readings), 11 now passes (3 readings), 12 now passes (3 readings) |
| /sections/20-loop-engineering/ | 3/5 (10 of 12) | 3/5 (11 of 12) | 4 unchanged (5 readings), 12 now passes (3 readings) |
| /sections/20-loop-engineering/anatomy-of-an-eval-loop.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/20-loop-engineering/beginner-on-ramp.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/20-loop-engineering/case-studies.html | 2/5 (10 of 12) | 2/5 (10 of 12) |  |
| /sections/20-loop-engineering/from-prompts-to-loops.html | 3/5 (11 of 12) | 2/5 (10 of 12) | 6 now fails (5 readings) (drop) |
| /sections/20-loop-engineering/hill-climbing-traps.html | 3/5 (11 of 12) | 2/5 (10 of 12) | 6 now fails (5 readings) (drop) |
| /sections/20-loop-engineering/long-running-autonomy.html | 2/5 (10 of 12) | 2/5 (10 of 12) | 6 unchanged (5 readings) |
| /sections/20-loop-engineering/self-improving-harness.html | 2/5 (10 of 12) | 2/5 (10 of 12) |  |
| /sections/20-loop-engineering/self-improving-systems.html | 2/5 (10 of 12) | 2/5 (10 of 12) |  |
| /sections/20-loop-engineering/start-monday.html | 2/5 (10 of 12) | 3/5 (12 of 12) | 6 now passes (3 readings), 10 now passes (3 readings) |
| /sections/20-loop-engineering/the-ratchet.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/21-agent-management-science/verification-and-trust.html | 3/5 (11 of 12) | 3/5 (10 of 12) | 11 now fails (1 reading) (1 awaiting more readings) |
| /sections/24-evaluations/ | 3/5 (12 of 12) | 3/5 (12 of 12) |  |
| /sections/24-evaluations/case-study-green-checks-broken-page.html | 2/5 (10 of 12) | 2/5 (10 of 12) |  |
| /sections/24-evaluations/controls-and-ablations.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/24-evaluations/graders.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/24-evaluations/model-judges.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/24-evaluations/repeated-runs.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /talk/loop-engineering/ | 2/5 (3 of 12) | 2/5 (4 of 12) | 5 now passes (3 readings) |

hold: 4 changed verdicts await 8 more readings (page_judge.py reread)

## Readings, round 4

```bash
python3 scripts/page_judge.py reread --captures <captures of d4eef2e> --run evals/quality/runs/d4eef2e --needed needed.json
```

Exit code 0.

```text
sections-12-testing-oracle-integrity: criterion 5 readings fail, pass, pass
sections-21-agent-management-science-verification-and-trust: criterion 11 readings fail, fail, pass
sections-10-orchestration-goals-and-loops: criterion 6 readings fail, pass, pass
sections-12-testing-oracle-integrity: criterion 6 readings pass, pass, pass
{"calls": 8, "input_tokens": 750, "output_tokens": 4074, "cache_read_tokens": 148324, "cache_write_tokens": 0, "cost_usd": 0.125559}
```

## Comparison 5, after the readings

```bash
python3 -I scripts/page_score.py 645cfc4 d4eef2e --needed needed.json
```

Exit code 3, hold.

| Page | Before | After | Criteria that changed |
|---|---|---|---|
| /sections/10-orchestration/goals-and-loops.html | 3/5 (11 of 12) | 3/5 (11 of 12) | 6 unchanged (3 readings) (1 awaiting more readings) |
| /sections/10-orchestration/hill-climbing.html | 2/5 (7 of 12) | 2/5 (7 of 12) |  |
| /sections/12-testing/oracle-integrity.html | 2/5 (8 of 12) | 3/5 (9 of 12) | 5 unchanged (3 readings), 6 now passes (3 readings) (1 awaiting more readings) |
| /sections/16-logging-and-evaluation/evaluating-changes.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/16-logging-and-evaluation/pass-at-k.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/17-building-a-harness/self-improving-harnesses.html | 2/5 (10 of 12) | 2/5 (9 of 12) | 4 now fails (3 readings), 6 now passes (3 readings), 12 now fails (5 readings) (drop) |
| /sections/19-chat-and-desktop-clients/harness-habits-in-a-chat-app.html | 2/5 (8 of 12) | 3/5 (12 of 12) | 9 now passes (3 readings), 10 now passes (3 readings), 11 now passes (3 readings), 12 now passes (3 readings) |
| /sections/20-loop-engineering/ | 3/5 (10 of 12) | 3/5 (11 of 12) | 4 unchanged (5 readings), 12 now passes (3 readings) |
| /sections/20-loop-engineering/anatomy-of-an-eval-loop.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/20-loop-engineering/beginner-on-ramp.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/20-loop-engineering/case-studies.html | 2/5 (10 of 12) | 2/5 (10 of 12) |  |
| /sections/20-loop-engineering/from-prompts-to-loops.html | 3/5 (11 of 12) | 2/5 (10 of 12) | 6 now fails (5 readings) (drop) |
| /sections/20-loop-engineering/hill-climbing-traps.html | 3/5 (11 of 12) | 2/5 (10 of 12) | 6 now fails (5 readings) (drop) |
| /sections/20-loop-engineering/long-running-autonomy.html | 2/5 (10 of 12) | 2/5 (10 of 12) | 6 unchanged (5 readings) |
| /sections/20-loop-engineering/self-improving-harness.html | 2/5 (10 of 12) | 2/5 (10 of 12) |  |
| /sections/20-loop-engineering/self-improving-systems.html | 2/5 (10 of 12) | 2/5 (10 of 12) |  |
| /sections/20-loop-engineering/start-monday.html | 2/5 (10 of 12) | 3/5 (12 of 12) | 6 now passes (3 readings), 10 now passes (3 readings) |
| /sections/20-loop-engineering/the-ratchet.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/21-agent-management-science/verification-and-trust.html | 3/5 (11 of 12) | 3/5 (10 of 12) | 11 now fails (3 readings) (1 awaiting more readings) |
| /sections/24-evaluations/ | 3/5 (12 of 12) | 3/5 (12 of 12) |  |
| /sections/24-evaluations/case-study-green-checks-broken-page.html | 2/5 (10 of 12) | 2/5 (10 of 12) |  |
| /sections/24-evaluations/controls-and-ablations.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/24-evaluations/graders.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/24-evaluations/model-judges.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/24-evaluations/repeated-runs.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /talk/loop-engineering/ | 2/5 (3 of 12) | 2/5 (4 of 12) | 5 now passes (3 readings) |

hold: 3 changed verdicts await 6 more readings (page_judge.py reread)

## Readings, round 5

```bash
python3 scripts/page_judge.py reread --captures <captures of d4eef2e> --run evals/quality/runs/d4eef2e --needed needed.json
```

Exit code 0.

```text
sections-12-testing-oracle-integrity: criterion 5 readings fail, pass, pass, pass, pass
sections-21-agent-management-science-verification-and-trust: criterion 11 readings fail, fail, pass, fail, fail
sections-10-orchestration-goals-and-loops: criterion 6 readings fail, pass, pass, pass, fail
{"calls": 6, "input_tokens": 512, "output_tokens": 3027, "cache_read_tokens": 98260, "cache_write_tokens": 0, "cost_usd": 0.090464}
```

## Comparison 6, after the readings

```bash
python3 -I scripts/page_score.py 645cfc4 d4eef2e --needed needed.json
```

Exit code 4, revert.

| Page | Before | After | Criteria that changed |
|---|---|---|---|
| /sections/10-orchestration/goals-and-loops.html | 3/5 (11 of 12) | 3/5 (11 of 12) | 6 unchanged (5 readings) |
| /sections/10-orchestration/hill-climbing.html | 2/5 (7 of 12) | 2/5 (7 of 12) |  |
| /sections/12-testing/oracle-integrity.html | 2/5 (8 of 12) | 3/5 (9 of 12) | 5 unchanged (5 readings), 6 now passes (3 readings) |
| /sections/16-logging-and-evaluation/evaluating-changes.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/16-logging-and-evaluation/pass-at-k.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/17-building-a-harness/self-improving-harnesses.html | 2/5 (10 of 12) | 2/5 (9 of 12) | 4 now fails (3 readings), 6 now passes (3 readings), 12 now fails (5 readings) (drop) |
| /sections/19-chat-and-desktop-clients/harness-habits-in-a-chat-app.html | 2/5 (8 of 12) | 3/5 (12 of 12) | 9 now passes (3 readings), 10 now passes (3 readings), 11 now passes (3 readings), 12 now passes (3 readings) |
| /sections/20-loop-engineering/ | 3/5 (10 of 12) | 3/5 (11 of 12) | 4 unchanged (5 readings), 12 now passes (3 readings) |
| /sections/20-loop-engineering/anatomy-of-an-eval-loop.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/20-loop-engineering/beginner-on-ramp.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/20-loop-engineering/case-studies.html | 2/5 (10 of 12) | 2/5 (10 of 12) |  |
| /sections/20-loop-engineering/from-prompts-to-loops.html | 3/5 (11 of 12) | 2/5 (10 of 12) | 6 now fails (5 readings) (drop) |
| /sections/20-loop-engineering/hill-climbing-traps.html | 3/5 (11 of 12) | 2/5 (10 of 12) | 6 now fails (5 readings) (drop) |
| /sections/20-loop-engineering/long-running-autonomy.html | 2/5 (10 of 12) | 2/5 (10 of 12) | 6 unchanged (5 readings) |
| /sections/20-loop-engineering/self-improving-harness.html | 2/5 (10 of 12) | 2/5 (10 of 12) |  |
| /sections/20-loop-engineering/self-improving-systems.html | 2/5 (10 of 12) | 2/5 (10 of 12) |  |
| /sections/20-loop-engineering/start-monday.html | 2/5 (10 of 12) | 3/5 (12 of 12) | 6 now passes (3 readings), 10 now passes (3 readings) |
| /sections/20-loop-engineering/the-ratchet.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/21-agent-management-science/verification-and-trust.html | 3/5 (11 of 12) | 3/5 (10 of 12) | 11 now fails (5 readings) (drop) |
| /sections/24-evaluations/ | 3/5 (12 of 12) | 3/5 (12 of 12) |  |
| /sections/24-evaluations/case-study-green-checks-broken-page.html | 2/5 (10 of 12) | 2/5 (10 of 12) |  |
| /sections/24-evaluations/controls-and-ablations.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/24-evaluations/graders.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/24-evaluations/model-judges.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /sections/24-evaluations/repeated-runs.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| /talk/loop-engineering/ | 2/5 (3 of 12) | 2/5 (4 of 12) | 5 now passes (3 readings) |

revert: 4 page(s) score lower than the kept version
