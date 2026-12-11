# Keep rule: `b28e65f` to `b2311b4`

The outcome is keep, exit 0, after one round of further readings. One page scores higher than at
`b28e65f` and one is unchanged.

This is a short follow-on to [keep-d4eef2e-to-b28e65f.md](keep-d4eef2e-to-b28e65f.md). `b2311b4`
is main after round 5 of the climb, which edited two scored pages: the talk landing page, for
criteria 6, 7 and 10, and Self-improving harness research, for criteria 6 and 10. Just those two
pages were captured and judged at `b2311b4`. The other 24 pages show as "not judged" below. Their
scores at `b28e65f` stand, and for the two round 4 pages their scores at `35ee31e`. Both runs
were judged by `judge-593e49d653fa75cd`.

## The two pages

| Page | At `b28e65f` | At `b2311b4` | Criteria whose settled verdict changed | Readings, in order |
|---|---|---|---|---|
| Self-improving harness research | 2/5 (10 of 12) | 3/5 (11 of 12) | 6 Skimmable, now passes | pass, pass, pass |
| Self-Improving AI Loops: Hill-Climbing with Evals (the talk landing page) | 2/5 (7 of 12) | 2/5 (7 of 12) | none | 6, 7, 9, 10 and 12 still fail, one reading each |

On the research page criterion 6 failed three of five readings at `b28e65f` and passes three of
three here. Criterion 10 still fails.

On the talk landing page the three criteria round 5 aimed at still fail, and the judge now names
other sections than it did at `b28e65f`. Criteria 9 and 12 are declared exceptions for this page
and stay in the score as the judge wrote them.

## The judge's sentences for the criteria that still fail

| Page | Criterion | Sentence |
|---|---|---|
| Self-improving harness research | 10 | The 'Protect the evaluator' section uses 'repository', and other sections use 'merge' and 'benchmark', none explained at first use or in the word list. |
| The talk landing page | 6 | The Slides section shows only two closed expandable blocks and a link, with no visible figure, table or list, so it gives the viewer no point to take away. |
| The talk landing page | 7 | The "Sources" section opens with two sentences, then only a closed block. The "Slides" section shows just two closed blocks, so neither has a visible figure, table or list. |
| The talk landing page | 9 | The Key points section only links to a worked example and to what goes wrong; the page's tables are a glossary, presenter keys and slide lists. |
| The talk landing page | 10 | Terms like harness, agent loop, pass@k, ablations and deterministic appear in the opening and stop list unexplained; the word list sits after the long stop list. |
| The talk landing page | 12 | The page moves from intro and loop diagram straight to a stop list, glossary, presenting keys and slide lists; 'what goes wrong' and 'try it' appear only as links. |

## Bands with each page at its latest reading

| | Pages at 1/5 | Pages at 2/5 | Pages at 3/5 |
|---|---|---|---|
| The 18 talk pages | 0 | 2 | 16 |
| All 26 pages | 0 | 3 | 23 |

The latest reading is at `b2311b4` for these two pages, at `35ee31e` for Hill-climbing and its
traps and Verification, trust and incentives, and at `b28e65f` for the other 22.

The three pages still at 2/5 are the talk landing page (7 of 12), Hill-climbing and quality
ratchets (7 of 12) and Case study: green checks, broken page (10 of 12).

The table for these two pages is [b2311b4.md](b2311b4.md).

## First comparison

```bash
python3 -I scripts/page_score.py b28e65f b2311b4 --needed needed.json
```

Exit code 3, hold.

| Page | Before | After | Criteria that changed |
|---|---|---|---|
| sections-10-orchestration-goals-and-loops | 3/5 (11 of 12) | not judged | |
| sections-10-orchestration-hill-climbing | 2/5 (7 of 12) | not judged | |
| sections-12-testing-oracle-integrity | 3/5 (9 of 12) | not judged | |
| sections-16-logging-and-evaluation-evaluating-changes | 3/5 (11 of 12) | not judged | |
| sections-16-logging-and-evaluation-pass-at-k | 3/5 (11 of 12) | not judged | |
| /sections/17-building-a-harness/self-improving-harnesses.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 6 now passes (1 reading) (1 awaiting more readings) |
| sections-19-chat-and-desktop-clients-harness-habits-in-a-chat-app | 3/5 (12 of 12) | not judged | |
| sections-20-loop-engineering | 3/5 (11 of 12) | not judged | |
| sections-20-loop-engineering-anatomy-of-an-eval-loop | 3/5 (11 of 12) | not judged | |
| sections-20-loop-engineering-beginner-on-ramp | 3/5 (11 of 12) | not judged | |
| sections-20-loop-engineering-case-studies | 3/5 (11 of 12) | not judged | |
| sections-20-loop-engineering-from-prompts-to-loops | 3/5 (11 of 12) | not judged | |
| sections-20-loop-engineering-hill-climbing-traps | 2/5 (10 of 12) | not judged | |
| sections-20-loop-engineering-long-running-autonomy | 3/5 (11 of 12) | not judged | |
| sections-20-loop-engineering-self-improving-harness | 3/5 (11 of 12) | not judged | |
| sections-20-loop-engineering-self-improving-systems | 3/5 (11 of 12) | not judged | |
| sections-20-loop-engineering-start-monday | 3/5 (12 of 12) | not judged | |
| sections-20-loop-engineering-the-ratchet | 3/5 (11 of 12) | not judged | |
| sections-21-agent-management-science-verification-and-trust | 3/5 (10 of 12) | not judged | |
| sections-24-evaluations | 3/5 (12 of 12) | not judged | |
| sections-24-evaluations-case-study-green-checks-broken-page | 2/5 (10 of 12) | not judged | |
| sections-24-evaluations-controls-and-ablations | 3/5 (12 of 12) | not judged | |
| sections-24-evaluations-graders | 3/5 (11 of 12) | not judged | |
| sections-24-evaluations-model-judges | 3/5 (12 of 12) | not judged | |
| sections-24-evaluations-repeated-runs | 3/5 (11 of 12) | not judged | |
| /talk/loop-engineering/ | 2/5 (7 of 12) | 2/5 (7 of 12) |  |

hold: 1 changed verdicts await 2 more readings (page_judge.py reread)

## Readings, round 1

```bash
python3 scripts/page_judge.py reread --captures <captures of b2311b4> --run evals/quality/runs/b2311b4 --needed needed.json
```

Exit code 0.

```text
sections-17-building-a-harness-self-improving-harnesses: criterion 6 readings pass, pass, pass
{"calls": 2, "input_tokens": 238, "output_tokens": 1390, "cache_read_tokens": 42362, "cache_write_tokens": 0, "cost_usd": 0.040947}
```

## Comparison 2, after the readings

```bash
python3 -I scripts/page_score.py b28e65f b2311b4 --needed needed.json
```

Exit code 0, keep.

| Page | Before | After | Criteria that changed |
|---|---|---|---|
| sections-10-orchestration-goals-and-loops | 3/5 (11 of 12) | not judged | |
| sections-10-orchestration-hill-climbing | 2/5 (7 of 12) | not judged | |
| sections-12-testing-oracle-integrity | 3/5 (9 of 12) | not judged | |
| sections-16-logging-and-evaluation-evaluating-changes | 3/5 (11 of 12) | not judged | |
| sections-16-logging-and-evaluation-pass-at-k | 3/5 (11 of 12) | not judged | |
| /sections/17-building-a-harness/self-improving-harnesses.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 6 now passes (3 readings) |
| sections-19-chat-and-desktop-clients-harness-habits-in-a-chat-app | 3/5 (12 of 12) | not judged | |
| sections-20-loop-engineering | 3/5 (11 of 12) | not judged | |
| sections-20-loop-engineering-anatomy-of-an-eval-loop | 3/5 (11 of 12) | not judged | |
| sections-20-loop-engineering-beginner-on-ramp | 3/5 (11 of 12) | not judged | |
| sections-20-loop-engineering-case-studies | 3/5 (11 of 12) | not judged | |
| sections-20-loop-engineering-from-prompts-to-loops | 3/5 (11 of 12) | not judged | |
| sections-20-loop-engineering-hill-climbing-traps | 2/5 (10 of 12) | not judged | |
| sections-20-loop-engineering-long-running-autonomy | 3/5 (11 of 12) | not judged | |
| sections-20-loop-engineering-self-improving-harness | 3/5 (11 of 12) | not judged | |
| sections-20-loop-engineering-self-improving-systems | 3/5 (11 of 12) | not judged | |
| sections-20-loop-engineering-start-monday | 3/5 (12 of 12) | not judged | |
| sections-20-loop-engineering-the-ratchet | 3/5 (11 of 12) | not judged | |
| sections-21-agent-management-science-verification-and-trust | 3/5 (10 of 12) | not judged | |
| sections-24-evaluations | 3/5 (12 of 12) | not judged | |
| sections-24-evaluations-case-study-green-checks-broken-page | 2/5 (10 of 12) | not judged | |
| sections-24-evaluations-controls-and-ablations | 3/5 (12 of 12) | not judged | |
| sections-24-evaluations-graders | 3/5 (11 of 12) | not judged | |
| sections-24-evaluations-model-judges | 3/5 (12 of 12) | not judged | |
| sections-24-evaluations-repeated-runs | 3/5 (11 of 12) | not judged | |
| /talk/loop-engineering/ | 2/5 (7 of 12) | 2/5 (7 of 12) |  |

keep: no page scores lower than the kept version
