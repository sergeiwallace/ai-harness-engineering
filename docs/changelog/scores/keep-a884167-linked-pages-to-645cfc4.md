# Keep rule: `a884167-linked-pages` to `645cfc4`

The outcome is keep, exit 0, after two rounds of further readings. All eight linked pages score
higher after their rework, and every gain stood when it was read again.

These eight pages are linked from the talk and were reworked into the skim format after
`a884167`, four before `e494454` and four before `645cfc4`. The before side is a run of their
own at `a884167`. Both runs were judged by `judge-593e49d653fa75cd`. This comparison was made
under the rule that settles a changed verdict by the majority of three or five readings.

## What moved

| Page | Before | After | Still fails |
|---|---|---|---|
| Goals and loops | 1/5 (3 of 12) | 3/5 (11 of 12) | 10 |
| Verification, trust and incentives | 2/5 (4 of 12) | 3/5 (11 of 12) | 10 |
| Evaluating a harness change | 2/5 (3 of 12) | 3/5 (11 of 12) | 10 |
| pass@k and pass^k | 2/5 (6 of 12) | 3/5 (11 of 12) | 10 |
| Self-improving harness research | 2/5 (6 of 12) | 2/5 (10 of 12) | 6, 10 |
| Test tampering and oracle integrity | 1/5 (3 of 12) | 2/5 (8 of 12) | 6, 7, 10, 11 |
| Harness habits in a chat app | 1/5 (4 of 12) | 2/5 (8 of 12) | 9, 10, 11, 12 |
| Hill-climbing and quality ratchets | 2/5 (5 of 12) | 2/5 (7 of 12) | 4, 6, 7, 10, 11 |

No criterion that passed before fails after.

## What the readings showed

| | Count |
|---|---|
| Verdicts whose first reading differed from the one stored before and that the model decides | 40 |
| Of those, three readings that all agree | 38 |
| Of those, three readings that split and went to five | 2 |
| Further readings made | 84 calls, 3.36 US dollars at list price |

| Page | Criterion | Five readings, in order | Counts as |
|---|---|---|---|
| Goals and loops | 6 Skimmable | pass, pass, fail, pass, pass | pass, a gain |
| Self-improving harness research | 12 Story order | pass, fail, pass, fail, pass | pass, a gain |

## What holds the lowest page

Hill-climbing and quality ratchets gained two criteria and still fails five. Three of them name
one figure: the surface plot in "Local maxima" has a formula and no labels, so neither peak is
marked. Criterion 11 names a run cap of 1,000 agents that the Sources list does not support.

The tables are [a884167-linked-pages.md](a884167-linked-pages.md) and [645cfc4.md](645cfc4.md).

## First comparison

```bash
python3 -I scripts/page_score.py a884167-linked-pages 645cfc4 --needed needed.json
```

Exit code 3, hold.

| Page | Before | After | Criteria that changed |
|---|---|---|---|
| /sections/10-orchestration/goals-and-loops.html | 1/5 (3 of 12) | 3/5 (11 of 12) | 2 now passes (1 reading), 3 now passes (1 reading), 4 now passes (1 reading), 6 now passes (1 reading), 7 now passes (1 reading), 8 now passes (1 reading), 11 now passes (1 reading), 12 now passes (1 reading) (7 awaiting more readings) |
| /sections/10-orchestration/hill-climbing.html | 2/5 (5 of 12) | 2/5 (7 of 12) | 8 now passes (1 reading), 12 now passes (1 reading) (2 awaiting more readings) |
| /sections/12-testing/oracle-integrity.html | 1/5 (3 of 12) | 2/5 (8 of 12) | 2 now passes (1 reading), 3 now passes (1 reading), 4 now passes (1 reading), 8 now passes (1 reading), 12 now passes (1 reading) (4 awaiting more readings) |
| /sections/16-logging-and-evaluation/evaluating-changes.html | 2/5 (3 of 12) | 3/5 (11 of 12) | 3 now passes (1 reading), 4 now passes (1 reading), 6 now passes (1 reading), 7 now passes (1 reading), 8 now passes (1 reading), 9 now passes (1 reading), 11 now passes (1 reading), 12 now passes (1 reading) (8 awaiting more readings) |
| /sections/16-logging-and-evaluation/pass-at-k.html | 2/5 (6 of 12) | 3/5 (11 of 12) | 3 now passes (1 reading), 6 now passes (1 reading), 8 now passes (1 reading), 9 now passes (1 reading), 12 now passes (1 reading) (5 awaiting more readings) |
| /sections/17-building-a-harness/self-improving-harnesses.html | 2/5 (6 of 12) | 2/5 (10 of 12) | 3 now passes (1 reading), 4 now passes (1 reading), 8 now passes (1 reading), 12 now passes (1 reading) (4 awaiting more readings) |
| /sections/19-chat-and-desktop-clients/harness-habits-in-a-chat-app.html | 1/5 (4 of 12) | 2/5 (8 of 12) | 2 now passes (1 reading), 6 now passes (1 reading), 7 now passes (1 reading), 8 now passes (1 reading) (3 awaiting more readings) |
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
| /sections/21-agent-management-science/verification-and-trust.html | 2/5 (4 of 12) | 3/5 (11 of 12) | 3 now passes (1 reading), 4 now passes (1 reading), 5 now passes (1 reading), 6 now passes (1 reading), 7 now passes (1 reading), 8 now passes (1 reading), 12 now passes (1 reading) (7 awaiting more readings) |
| /sections/24-evaluations/ | new | 3/5 (12 of 12) | |
| /sections/24-evaluations/case-study-green-checks-broken-page.html | new | 2/5 (10 of 12) | |
| /sections/24-evaluations/controls-and-ablations.html | new | 3/5 (11 of 12) | |
| /sections/24-evaluations/graders.html | new | 3/5 (11 of 12) | |
| /sections/24-evaluations/model-judges.html | new | 3/5 (11 of 12) | |
| /sections/24-evaluations/repeated-runs.html | new | 3/5 (11 of 12) | |
| /talk/loop-engineering/ | new | 2/5 (3 of 12) | |

hold: 40 changed verdicts await 80 more readings (page_judge.py reread)

## Readings, round 1

```bash
python3 scripts/page_judge.py reread --captures <captures of 645cfc4> --run evals/quality/runs/645cfc4 --needed needed.json
```

Exit code 0.

```text
sections-10-orchestration-goals-and-loops: criterion 3 readings pass, pass, pass
sections-10-orchestration-goals-and-loops: criterion 7 readings pass, pass, pass
sections-10-orchestration-goals-and-loops: criterion 4 readings pass, pass, pass
sections-10-orchestration-goals-and-loops: criterion 6 readings pass, pass, fail
sections-10-orchestration-goals-and-loops: criterion 8 readings pass, pass, pass
sections-10-orchestration-goals-and-loops: criterion 12 readings pass, pass, pass
sections-10-orchestration-hill-climbing: criterion 8 readings pass, pass, pass
sections-10-orchestration-hill-climbing: criterion 12 readings pass, pass, pass
sections-12-testing-oracle-integrity: criterion 3 readings pass, pass, pass
sections-10-orchestration-goals-and-loops: criterion 11 readings pass, pass, pass
sections-12-testing-oracle-integrity: criterion 12 readings pass, pass, pass
sections-12-testing-oracle-integrity: criterion 8 readings pass, pass, pass
sections-16-logging-and-evaluation-evaluating-changes: criterion 3 readings pass, pass, pass
sections-12-testing-oracle-integrity: criterion 4 readings pass, pass, pass
sections-16-logging-and-evaluation-evaluating-changes: criterion 7 readings pass, pass, pass
sections-16-logging-and-evaluation-evaluating-changes: criterion 4 readings pass, pass, pass
sections-16-logging-and-evaluation-evaluating-changes: criterion 6 readings pass, pass, pass
sections-16-logging-and-evaluation-evaluating-changes: criterion 9 readings pass, pass, pass
sections-16-logging-and-evaluation-evaluating-changes: criterion 8 readings pass, pass, pass
sections-16-logging-and-evaluation-evaluating-changes: criterion 12 readings pass, pass, pass
sections-16-logging-and-evaluation-pass-at-k: criterion 3 readings pass, pass, pass
sections-16-logging-and-evaluation-evaluating-changes: criterion 11 readings pass, pass, pass
sections-16-logging-and-evaluation-pass-at-k: criterion 6 readings pass, pass, pass
sections-16-logging-and-evaluation-pass-at-k: criterion 9 readings pass, pass, pass
sections-16-logging-and-evaluation-pass-at-k: criterion 8 readings pass, pass, pass
sections-16-logging-and-evaluation-pass-at-k: criterion 12 readings pass, pass, pass
sections-17-building-a-harness-self-improving-harnesses: criterion 3 readings pass, pass, pass
sections-17-building-a-harness-self-improving-harnesses: criterion 8 readings pass, pass, pass
sections-17-building-a-harness-self-improving-harnesses: criterion 12 readings pass, fail, pass
sections-17-building-a-harness-self-improving-harnesses: criterion 4 readings pass, pass, pass
sections-19-chat-and-desktop-clients-harness-habits-in-a-chat-app: criterion 6 readings pass, pass, pass
sections-19-chat-and-desktop-clients-harness-habits-in-a-chat-app: criterion 7 readings pass, pass, pass
sections-21-agent-management-science-verification-and-trust: criterion 3 readings pass, pass, pass
sections-19-chat-and-desktop-clients-harness-habits-in-a-chat-app: criterion 8 readings pass, pass, pass
sections-21-agent-management-science-verification-and-trust: criterion 5 readings pass, pass, pass
sections-21-agent-management-science-verification-and-trust: criterion 4 readings pass, pass, pass
sections-21-agent-management-science-verification-and-trust: criterion 8 readings pass, pass, pass
sections-21-agent-management-science-verification-and-trust: criterion 7 readings pass, pass, pass
sections-21-agent-management-science-verification-and-trust: criterion 6 readings pass, pass, pass
sections-21-agent-management-science-verification-and-trust: criterion 12 readings pass, pass, pass
{"calls": 80, "input_tokens": 179952, "output_tokens": 27418, "cache_read_tokens": 507890, "cache_write_tokens": 325392, "cost_usd": 3.296377}
```

## Comparison 2, after the readings

```bash
python3 -I scripts/page_score.py a884167-linked-pages 645cfc4 --needed needed.json
```

Exit code 3, hold.

| Page | Before | After | Criteria that changed |
|---|---|---|---|
| /sections/10-orchestration/goals-and-loops.html | 1/5 (3 of 12) | 3/5 (11 of 12) | 2 now passes (1 reading), 3 now passes (3 readings), 4 now passes (3 readings), 6 now passes (3 readings), 7 now passes (3 readings), 8 now passes (3 readings), 11 now passes (3 readings), 12 now passes (3 readings) (1 awaiting more readings) |
| /sections/10-orchestration/hill-climbing.html | 2/5 (5 of 12) | 2/5 (7 of 12) | 8 now passes (3 readings), 12 now passes (3 readings) |
| /sections/12-testing/oracle-integrity.html | 1/5 (3 of 12) | 2/5 (8 of 12) | 2 now passes (1 reading), 3 now passes (3 readings), 4 now passes (3 readings), 8 now passes (3 readings), 12 now passes (3 readings) |
| /sections/16-logging-and-evaluation/evaluating-changes.html | 2/5 (3 of 12) | 3/5 (11 of 12) | 3 now passes (3 readings), 4 now passes (3 readings), 6 now passes (3 readings), 7 now passes (3 readings), 8 now passes (3 readings), 9 now passes (3 readings), 11 now passes (3 readings), 12 now passes (3 readings) |
| /sections/16-logging-and-evaluation/pass-at-k.html | 2/5 (6 of 12) | 3/5 (11 of 12) | 3 now passes (3 readings), 6 now passes (3 readings), 8 now passes (3 readings), 9 now passes (3 readings), 12 now passes (3 readings) |
| /sections/17-building-a-harness/self-improving-harnesses.html | 2/5 (6 of 12) | 2/5 (10 of 12) | 3 now passes (3 readings), 4 now passes (3 readings), 8 now passes (3 readings), 12 now passes (3 readings) (1 awaiting more readings) |
| /sections/19-chat-and-desktop-clients/harness-habits-in-a-chat-app.html | 1/5 (4 of 12) | 2/5 (8 of 12) | 2 now passes (1 reading), 6 now passes (3 readings), 7 now passes (3 readings), 8 now passes (3 readings) |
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
| /sections/21-agent-management-science/verification-and-trust.html | 2/5 (4 of 12) | 3/5 (11 of 12) | 3 now passes (3 readings), 4 now passes (3 readings), 5 now passes (3 readings), 6 now passes (3 readings), 7 now passes (3 readings), 8 now passes (3 readings), 12 now passes (3 readings) |
| /sections/24-evaluations/ | new | 3/5 (12 of 12) | |
| /sections/24-evaluations/case-study-green-checks-broken-page.html | new | 2/5 (10 of 12) | |
| /sections/24-evaluations/controls-and-ablations.html | new | 3/5 (11 of 12) | |
| /sections/24-evaluations/graders.html | new | 3/5 (11 of 12) | |
| /sections/24-evaluations/model-judges.html | new | 3/5 (11 of 12) | |
| /sections/24-evaluations/repeated-runs.html | new | 3/5 (11 of 12) | |
| /talk/loop-engineering/ | new | 2/5 (3 of 12) | |

hold: 2 changed verdicts await 4 more readings (page_judge.py reread)

## Readings, round 2

```bash
python3 scripts/page_judge.py reread --captures <captures of 645cfc4> --run evals/quality/runs/645cfc4 --needed needed.json
```

Exit code 0.

```text
sections-17-building-a-harness-self-improving-harnesses: criterion 12 readings pass, fail, pass, fail, pass
sections-10-orchestration-goals-and-loops: criterion 6 readings pass, pass, fail, pass, pass
{"calls": 4, "input_tokens": 376, "output_tokens": 1830, "cache_read_tokens": 77904, "cache_write_tokens": 0, "cost_usd": 0.059053}
```

## Comparison 3, after the readings

```bash
python3 -I scripts/page_score.py a884167-linked-pages 645cfc4 --needed needed.json
```

Exit code 0, keep.

| Page | Before | After | Criteria that changed |
|---|---|---|---|
| /sections/10-orchestration/goals-and-loops.html | 1/5 (3 of 12) | 3/5 (11 of 12) | 2 now passes (1 reading), 3 now passes (3 readings), 4 now passes (3 readings), 6 now passes (5 readings), 7 now passes (3 readings), 8 now passes (3 readings), 11 now passes (3 readings), 12 now passes (3 readings) |
| /sections/10-orchestration/hill-climbing.html | 2/5 (5 of 12) | 2/5 (7 of 12) | 8 now passes (3 readings), 12 now passes (3 readings) |
| /sections/12-testing/oracle-integrity.html | 1/5 (3 of 12) | 2/5 (8 of 12) | 2 now passes (1 reading), 3 now passes (3 readings), 4 now passes (3 readings), 8 now passes (3 readings), 12 now passes (3 readings) |
| /sections/16-logging-and-evaluation/evaluating-changes.html | 2/5 (3 of 12) | 3/5 (11 of 12) | 3 now passes (3 readings), 4 now passes (3 readings), 6 now passes (3 readings), 7 now passes (3 readings), 8 now passes (3 readings), 9 now passes (3 readings), 11 now passes (3 readings), 12 now passes (3 readings) |
| /sections/16-logging-and-evaluation/pass-at-k.html | 2/5 (6 of 12) | 3/5 (11 of 12) | 3 now passes (3 readings), 6 now passes (3 readings), 8 now passes (3 readings), 9 now passes (3 readings), 12 now passes (3 readings) |
| /sections/17-building-a-harness/self-improving-harnesses.html | 2/5 (6 of 12) | 2/5 (10 of 12) | 3 now passes (3 readings), 4 now passes (3 readings), 8 now passes (3 readings), 12 now passes (5 readings) |
| /sections/19-chat-and-desktop-clients/harness-habits-in-a-chat-app.html | 1/5 (4 of 12) | 2/5 (8 of 12) | 2 now passes (1 reading), 6 now passes (3 readings), 7 now passes (3 readings), 8 now passes (3 readings) |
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
| /sections/21-agent-management-science/verification-and-trust.html | 2/5 (4 of 12) | 3/5 (11 of 12) | 3 now passes (3 readings), 4 now passes (3 readings), 5 now passes (3 readings), 6 now passes (3 readings), 7 now passes (3 readings), 8 now passes (3 readings), 12 now passes (3 readings) |
| /sections/24-evaluations/ | new | 3/5 (12 of 12) | |
| /sections/24-evaluations/case-study-green-checks-broken-page.html | new | 2/5 (10 of 12) | |
| /sections/24-evaluations/controls-and-ablations.html | new | 3/5 (11 of 12) | |
| /sections/24-evaluations/graders.html | new | 3/5 (11 of 12) | |
| /sections/24-evaluations/model-judges.html | new | 3/5 (11 of 12) | |
| /sections/24-evaluations/repeated-runs.html | new | 3/5 (11 of 12) | |
| /talk/loop-engineering/ | new | 2/5 (3 of 12) | |

keep: no page scores lower than the kept version
