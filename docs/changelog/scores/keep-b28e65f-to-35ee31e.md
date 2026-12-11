# Keep rule: `b28e65f` to `35ee31e`

The outcome is keep, exit 0, after one round of further readings. Both pages score higher than
at `b28e65f`.

This is a short follow-on to [keep-d4eef2e-to-b28e65f.md](keep-d4eef2e-to-b28e65f.md). `35ee31e`
is main after round 4 of the climb, which edited two pages only. Just those two pages were
captured and judged at `35ee31e`. The other 24 pages show as "not judged" below. Their scores at
`b28e65f` stand. Both runs were judged by `judge-593e49d653fa75cd`.

## The two pages

| Page | At `d4eef2e` | At `b28e65f` | At `35ee31e` | Criterion round 4 aimed at | Readings, in order |
|---|---|---|---|---|---|
| Hill-climbing and its traps | 2/5 (10 of 12) | 2/5 (10 of 12) | 3/5 (11 of 12) | 6 Skimmable, now passes | pass, pass, pass |
| Verification, trust and incentives | 3/5 (10 of 12) | 3/5 (10 of 12) | 3/5 (11 of 12) | 11 Source support, now passes | pass, pass, pass |

These are the two pages that settled late in the step to `d4eef2e` and were fixed forward
without a revert. Each now passes the criterion that had dropped.

Criterion 10 still fails on both, on one reading each. The judge's sentences:

| Page | Sentence |
|---|---|
| Hill-climbing and its traps | The Reward hacking worked example uses 'overloading comparison operators' and 'recording extra state' without explanation, and 'binomial', 'preprint' and 'blocklist' also appear unexplained for chat-app users. |
| Verification, trust and incentives | The word list omits terms a chat-only user would not know: "agent loop" in Incentives, and "acceptance sampling" and "acceptance number" in the Sampling section's expandable block. |

## Bands with these two pages at `35ee31e` and the rest at `b28e65f`

| | Pages at 1/5 | Pages at 2/5 | Pages at 3/5 |
|---|---|---|---|
| The 18 talk pages | 0 | 2 | 16 |
| All 26 pages | 0 | 4 | 22 |

The table for these two pages is [35ee31e.md](35ee31e.md).

## First comparison

```bash
python3 -I scripts/page_score.py b28e65f 35ee31e --needed needed.json
```

Exit code 3, hold.

| Page | Before | After | Criteria that changed |
|---|---|---|---|
| sections-10-orchestration-goals-and-loops | 3/5 (11 of 12) | not judged | |
| sections-10-orchestration-hill-climbing | 2/5 (7 of 12) | not judged | |
| sections-12-testing-oracle-integrity | 3/5 (9 of 12) | not judged | |
| sections-16-logging-and-evaluation-evaluating-changes | 3/5 (11 of 12) | not judged | |
| sections-16-logging-and-evaluation-pass-at-k | 3/5 (11 of 12) | not judged | |
| sections-17-building-a-harness-self-improving-harnesses | 2/5 (10 of 12) | not judged | |
| sections-19-chat-and-desktop-clients-harness-habits-in-a-chat-app | 3/5 (12 of 12) | not judged | |
| sections-20-loop-engineering | 3/5 (11 of 12) | not judged | |
| sections-20-loop-engineering-anatomy-of-an-eval-loop | 3/5 (11 of 12) | not judged | |
| sections-20-loop-engineering-beginner-on-ramp | 3/5 (11 of 12) | not judged | |
| sections-20-loop-engineering-case-studies | 3/5 (11 of 12) | not judged | |
| sections-20-loop-engineering-from-prompts-to-loops | 3/5 (11 of 12) | not judged | |
| /sections/20-loop-engineering/hill-climbing-traps.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 6 now passes (1 reading) (1 awaiting more readings) |
| sections-20-loop-engineering-long-running-autonomy | 3/5 (11 of 12) | not judged | |
| sections-20-loop-engineering-self-improving-harness | 3/5 (11 of 12) | not judged | |
| sections-20-loop-engineering-self-improving-systems | 3/5 (11 of 12) | not judged | |
| sections-20-loop-engineering-start-monday | 3/5 (12 of 12) | not judged | |
| sections-20-loop-engineering-the-ratchet | 3/5 (11 of 12) | not judged | |
| /sections/21-agent-management-science/verification-and-trust.html | 3/5 (10 of 12) | 3/5 (11 of 12) | 11 now passes (1 reading) (1 awaiting more readings) |
| sections-24-evaluations | 3/5 (12 of 12) | not judged | |
| sections-24-evaluations-case-study-green-checks-broken-page | 2/5 (10 of 12) | not judged | |
| sections-24-evaluations-controls-and-ablations | 3/5 (12 of 12) | not judged | |
| sections-24-evaluations-graders | 3/5 (11 of 12) | not judged | |
| sections-24-evaluations-model-judges | 3/5 (12 of 12) | not judged | |
| sections-24-evaluations-repeated-runs | 3/5 (11 of 12) | not judged | |
| talk-loop-engineering | 2/5 (7 of 12) | not judged | |

hold: 2 changed verdicts await 4 more readings (page_judge.py reread)

## Readings, round 1

```bash
python3 scripts/page_judge.py reread --captures <captures of 35ee31e> --run evals/quality/runs/35ee31e --needed needed.json
```

Exit code 0.

```text
sections-21-agent-management-science-verification-and-trust: criterion 11 readings pass, pass, pass
sections-20-loop-engineering-hill-climbing-traps: criterion 6 readings pass, pass, pass
{"calls": 4, "input_tokens": 374, "output_tokens": 1661, "cache_read_tokens": 49326, "cache_write_tokens": 0, "cost_usd": 0.049039}
```

## Comparison 2, after the readings

```bash
python3 -I scripts/page_score.py b28e65f 35ee31e --needed needed.json
```

Exit code 0, keep.

| Page | Before | After | Criteria that changed |
|---|---|---|---|
| sections-10-orchestration-goals-and-loops | 3/5 (11 of 12) | not judged | |
| sections-10-orchestration-hill-climbing | 2/5 (7 of 12) | not judged | |
| sections-12-testing-oracle-integrity | 3/5 (9 of 12) | not judged | |
| sections-16-logging-and-evaluation-evaluating-changes | 3/5 (11 of 12) | not judged | |
| sections-16-logging-and-evaluation-pass-at-k | 3/5 (11 of 12) | not judged | |
| sections-17-building-a-harness-self-improving-harnesses | 2/5 (10 of 12) | not judged | |
| sections-19-chat-and-desktop-clients-harness-habits-in-a-chat-app | 3/5 (12 of 12) | not judged | |
| sections-20-loop-engineering | 3/5 (11 of 12) | not judged | |
| sections-20-loop-engineering-anatomy-of-an-eval-loop | 3/5 (11 of 12) | not judged | |
| sections-20-loop-engineering-beginner-on-ramp | 3/5 (11 of 12) | not judged | |
| sections-20-loop-engineering-case-studies | 3/5 (11 of 12) | not judged | |
| sections-20-loop-engineering-from-prompts-to-loops | 3/5 (11 of 12) | not judged | |
| /sections/20-loop-engineering/hill-climbing-traps.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 6 now passes (3 readings) |
| sections-20-loop-engineering-long-running-autonomy | 3/5 (11 of 12) | not judged | |
| sections-20-loop-engineering-self-improving-harness | 3/5 (11 of 12) | not judged | |
| sections-20-loop-engineering-self-improving-systems | 3/5 (11 of 12) | not judged | |
| sections-20-loop-engineering-start-monday | 3/5 (12 of 12) | not judged | |
| sections-20-loop-engineering-the-ratchet | 3/5 (11 of 12) | not judged | |
| /sections/21-agent-management-science/verification-and-trust.html | 3/5 (10 of 12) | 3/5 (11 of 12) | 11 now passes (3 readings) |
| sections-24-evaluations | 3/5 (12 of 12) | not judged | |
| sections-24-evaluations-case-study-green-checks-broken-page | 2/5 (10 of 12) | not judged | |
| sections-24-evaluations-controls-and-ablations | 3/5 (12 of 12) | not judged | |
| sections-24-evaluations-graders | 3/5 (11 of 12) | not judged | |
| sections-24-evaluations-model-judges | 3/5 (12 of 12) | not judged | |
| sections-24-evaluations-repeated-runs | 3/5 (11 of 12) | not judged | |
| talk-loop-engineering | 2/5 (7 of 12) | not judged | |

keep: no page scores lower than the kept version
