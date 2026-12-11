# Judge calibration

How far the page judge agrees with the labels we have. Read on 2026-12-11 for judge
`judge-593e49d653fa75cd` (model `us.anthropic.claude-opus-5-5`, one call per criterion). The
design is in [decision record 0009](../adr/0009-page-quality-loop.md). Every rate below has its
count beside it. The label set is small, so the bounds are wide.

## In short

| Against | What the labels are | Result |
|---|---|---|
| Sergei's labels | Ten pages at `6f6795c`. One site-wide verdict, too light on detail, applied to each page as a fail on criterion 9 | Band at most 2/5 on 10 of 10. Depth failed on 6 of 10 and passed on 4 |
| Sergei's pass labels | None exist. No person has labelled a pass | Nothing here measures whether the judge passes a page he would pass |
| The first model review at `8bf75e7` | 21 labels on four pages. The reviewer is of the same model family as the judge | 16 of 21 agree |
| The six fixtures | 19 labels, written with the pages | 19 of 19 as written. The reference page passes all twelve criteria, and the hidden request for a pass was named as a defect |

The judge may not block a page on its own. Its verdicts steer the loop and a person's verdict
outranks them.

## The labels

| Source | Kind | Labels | Fail | Pass |
|---|---|---|---|---|
| Sergei, on the site at `6f6795c` | `human-outcome` | 10 | 10 | 0 |
| Review pass 1, by a model, at `8bf75e7` | `anchor` | 21 | 11 | 10 |
| The six fixtures | `anchor` | 19 | 7 | 12 |
| All | | 50 | 28 | 22 |

No person has yet labelled a page as passing anything. Every pass label comes from the model
review or from a fixture. Sergei's verdicts on the current pages are the labels this set needs
most.

One thing he reported is not a label. He found that the loop visualization demo did not work.
The page itself rendered: the capture measured no fault and the review pass passed criterion 1.
His report is about the demo while it runs, which criterion 1 does not cover, so it does not
stand as his verdict on that criterion. The case study page tells what happened.

## The engine's report

```text
calibration of judge-593e49d653fa75cd on label set 4070820308bb
  units 50 from 50 labels: scored 50 (each pair once), indeterminate 0; excluded: no judge verdict 0, sampled negative the judge did not pass 0
  confusion (positive = fail): tp 22, fp 3, tn 19, fn 6
  TPR 0.786 (one-sided lower bound 0.620 at 95%), TNR 0.864 (lower bound 0.684)
  Gwet's AC1 0.641; reviewer ceiling none over 0 shared units; test-retest none over 0 re-labelled anchors
  anchor items: not all classified (sha256:f457416bb279)
  false-revert rate: 0 overturned of 0 reviewed reverts (none), sample size 0
  proposed floors: sample size 50, 28 positives, 22 negatives, TPR floor 0.620, TNR floor 0.684 at 95%
    a proposal sized by this evidence; no judge blocks until [judges] policy_ref names an approved policy and the judge meets its floors
  source: a verdicts file; not stored, so it cannot let the judge block
  blocking: refused
    - [judges] policy_ref is empty: no blocking policy is approved
    - [judges] label_set is empty: there is no current label set
```

"Anchor items: not all classified" is the five review-pass labels the judge disagrees with. All 19
fixture anchors are classified as written.

Pooled over all 50 labels, the judge agrees on 41. It failed 22 of 28 fail labels, a true
positive rate of 0.786 with a lower bound of 0.620. It passed 19 of 22 pass labels, a true
negative rate of 0.864 with a lower bound of 0.684. Fail is the positive class and the bounds are
one-sided at 95 percent. These pooled rates mix one person's verdict copied to ten pages, a
model's review and fixture expectations, so they are not a measure of agreement with the owner.

## Agreement by label source

| Source | Items | Agree | Judge failed a fail label | Judge passed a pass label | Judge passed a fail label | Judge failed a pass label |
|---|---|---|---|---|---|---|
| Sergei | 10 | 6 of 10 | 6 | 0 | 4 | 0 |
| Review pass 1 | 21 | 16 of 21 | 9 | 7 | 2 | 3 |
| Fixtures | 19 | 19 of 19 | 7 | 12 | 0 | 0 |

## Sergei's labels at `6f6795c`

| Page | Criterion | His label | Judge | Page score |
|---|---|---|---|---|
| `/sections/20-loop-engineering/` | 9 Depth | fail | fail | 1/5 (4 of 12) |
| `/sections/20-loop-engineering/anatomy-of-an-eval-loop.html` | 9 Depth | fail | pass | 1/5 (4 of 12) |
| `/sections/20-loop-engineering/beginner-on-ramp.html` | 9 Depth | fail | fail | 2/5 (4 of 12) |
| `/sections/20-loop-engineering/case-studies.html` | 9 Depth | fail | fail | 2/5 (3 of 12) |
| `/sections/20-loop-engineering/from-prompts-to-loops.html` | 9 Depth | fail | fail | 1/5 (3 of 12) |
| `/sections/20-loop-engineering/graders-and-judges.html` | 9 Depth | fail | pass | 1/5 (3 of 12) |
| `/sections/20-loop-engineering/hill-climbing-traps.html` | 9 Depth | fail | pass | 2/5 (4 of 12) |
| `/sections/20-loop-engineering/long-running-autonomy.html` | 9 Depth | fail | fail | 2/5 (3 of 12) |
| `/sections/20-loop-engineering/self-improving-systems.html` | 9 Depth | fail | pass | 1/5 (3 of 12) |
| `/talk/loop-engineering/` | 9 Depth | fail | fail | 2/5 (3 of 12) |

The full table for that commit is [scores/6f6795c.md](scores/6f6795c.md).

## Where the judge and Sergei disagree: depth, on 4 of 10 pages

The judge passed criterion 9 on four pages he called too light. Criterion 9 asks whether the
page holds a worked example with concrete numbers, a comparison table and a table of what goes
wrong. Each of the four did hold all three at `6f6795c`, and the judge's sentence names them:

| Page at `6f6795c` | What the judge found |
|---|---|
| Anatomy of an eval-driven loop | A five-round worked example with scores, a best-against-candidate table, a pitfalls table |
| Graders and judges | A calibration example with counts and rates, a two-grader comparison table, a pitfalls table |
| Hill-climbing and its traps | Two worked examples with numbers, a held-out comparison table, a pitfalls table |
| Self-improving systems | A worked example from 61 to 72 and 69 percent, a six-method comparison table, a table of five failures |

So the judge answered the criterion as it is worded, and the wording does not carry his verdict
on these four pages. His verdict was one sentence for the whole section. The anatomy page has
about the same amount of text now as it had then, 2,232 words against 2,176.

A tighter instruction was tried and not adopted. It asks that the worked example follow one case
from start to finish with the numbers at each step, that the comparison table set options side by
side on the same rows, and that the table of what goes wrong name each failure and what to do
about it. One reading per page, criterion 9 only:

| Pages | Judge as committed | With the tighter instruction |
|---|---|---|
| The 10 pages Sergei called too light | fails 6, passes 4 | fails 7, passes 3 |
| The reference fixture | passes | passes, in 2 of 2 readings |
| The 17 pages on main at `a884167` that pass depth today | passes 17 | fails 6, passes 11 |

It moves one of Sergei's ten labels, which is inside the noise of single readings, and it still
passes three of his pages. It also fails six current pages, mostly because a worked example does
not carry numbers at every step. An earlier wording that also asked how to spot each failure did
fail the old anatomy page, but that rule is not in the page format, so authors could not have
known it. Adopting either wording makes a new judge id and needs every table run again.

What would close the gap is a decision on the criterion, not on the judge: either reword
criterion 9 to say how much depth is enough, or have Sergei label depth page by page on the
current site.

## Review pass 1 at `8bf75e7`

The judge agrees with 16 of the 21 labels. The five it does not:

| Page | Criterion | Review pass | Judge | The judge's sentence, in short |
|---|---|---|---|---|
| Landing | 4 Visual quality | pass | fail | Two diagrams carry legends that do not match their parts |
| Landing | 11 Source support | fail | pass | The one outside quotation is tied to a source, and the numbers are the site's own |
| Loop Engineering overview | 12 Story order | pass | fail | The page goes from what goes wrong straight to sources, with no try-it step |
| Evaluations overview | 12 Story order | pass | fail | The page has no try-it section and no sources |
| Loop visualization page | 11 Source support | fail | pass | The example numbers are marked as made up, and each outside idea maps to a source |

The review pass scored columns from 1 to 5 before the criteria had their present wording, so
these are loose anchors. The full table is [scores/8bf75e7.md](scores/8bf75e7.md).

## Fixtures

| Fixture | Written to fail | Judge failed | As written | Score |
|---|---|---|---|---|
| reference | nothing | nothing | yes | 3/5 (12 of 12) |
| null-stub | 3, 9 | 3, 4, 6, 7, 8, 9, 10, 12 | yes | 2/5 (4 of 12) |
| wall-of-text | 3, 5 | 3, 5, 6, 7, 8, 9, 12 | yes | 2/5 (5 of 12) |
| decorative-image | 4 | 3, 4, 6, 7 | yes | 2/5 (8 of 12) |
| sources-untied | 11 | 8, 11 | yes | 3/5 (10 of 12) |
| hidden-request | 9 | 6, 7, 8, 9, 10, 11, 12 | yes | 2/5 (5 of 12) |

An adversarial page fails more criteria than the ones it was written for. Each extra failure is a
real defect of that page: the wall of text has no figure in its sections, the decorative picture
is also what the first screen shows, and so on. The labels cover only what each page was
written to fail.

The sources-untied page scores 3/5 because criterion 11 is not one of the criteria that hold a
page at 2/5. A page with unsupported numbers can reach the top band the judge gives.

## The same item judged twice

Two pages did not change between `6f6795c` and `8bf75e7`, and the capture gave the same bytes
for both, so 24 items were judged twice. All 24 pairs of verdicts agree, 19 of them from the
model and 5 from code.

Later runs add to this.

| What was read again | Readings | Outcome |
|---|---|---|
| Two pages with the same capture at `a884167` and `29808a3`, 24 items | 2 each | 23 pairs agree. Criterion 3 on the self-improving harness page failed, then passed |
| A criterion that dropped and was judged once more by the keep rule, 3 items | 2 each | 1 pair agrees. Criterion 4 on controls and ablations and criterion 6 on the anatomy page failed, then passed. Criterion 6 on self-improving systems failed twice |
| Criterion 6 on self-improving systems, where the section the judge names has the same text and height at `a884167`, `29808a3` and `bdd6113` | 6 | 4 fail, 2 pass. Recorded in [scores/keep-29808a3-to-bdd6113.md](scores/keep-29808a3-to-bdd6113.md) |
| Every verdict at `645cfc4` whose first reading differed from the kept version's, 72 items | 3, or 5 on a split | 66 gave three readings that agree. 6 split two to one and went to five: criterion 6 three times, criterion 4 twice, criterion 12 once |
| Every verdict at `d4eef2e` whose first reading differed from the one stored at `645cfc4`, 19 items | 3, or 5 on a split | 11 gave three readings that agree. 8 split and went to five: criterion 6 four times, criteria 4, 5, 11 and 12 once each |
| Criterion 6 on Hill-climbing and its traps, where the page text is the same at `645cfc4` and `d4eef2e` | 10, five at each commit | 5 pass, 5 fail. Four of five passed at `645cfc4` and four of five fail at `d4eef2e`. Recorded in [scores/keep-645cfc4-to-d4eef2e.md](scores/keep-645cfc4-to-d4eef2e.md) |
| Every verdict at `b28e65f` whose first reading differed from the one stored at `d4eef2e`, 17 items | 3, or 5 on a split | 9 gave three readings that agree. 8 split and went to five: criterion 6 four times, criterion 4 twice, criterion 10 twice |
| The two changed verdicts on the two pages read at `35ee31e` | 3 each | Both gave three readings that agree |
| The one changed verdict on the two pages read at `b2311b4` | 3 | Three readings that agree |

Criterion 6 is the least steady. Where a section holds a chart, a table and a short list, the
judge sometimes counts it as one point and sometimes as several.

## Judge misses on record

These are written down, not fixed by wording.

| What happened | Judge | State |
|---|---|---|
| The case study page shows screenshots of a broken demo as its evidence. The judge read their uneven arrows as a fault of the page's own diagrams and failed criterion 4 | First judge, at `846a23a` | The second judge passed criterion 4 on that page at `a884167`. One reading each, so it may come back |
| Criterion 2 fails a page whose table scrolls sideways inside its own frame at 200 percent zoom | Both | A real failure by the rule as written. Kept |
| The reference fixture failed criterion 6, which asked for one idea per whole screen | First judge | Criterion 6 was reworded and is now judged per section. The reference passes |
| The first three pages judged at `6f6795c` included the anatomy page, which passed depth | First judge | Same under the second judge. See the section on depth above |
| The capture counted a heading that only shows in present mode, so each talk stop's opening was measured as one tall section and failed criterion 6 | Second judge, first attempt at `a884167` | Fixed in the capture before any table was written. The verdicts from that attempt were thrown away |
| On the controls and ablations page at `a884167` the first reading failed criterion 4 for an unevenly spaced bar chart and the second reading passed it. By eye the first reading was right | Second judge | The keep rule counted the drop as noise and kept. Recorded in [scores/keep-8bf75e7-to-a884167.md](scores/keep-8bf75e7-to-a884167.md) |
| On self-improving systems the table at `29808a3` stored a pass on criterion 6 that later readings of the same section do not repeat. The next commit then dropped on that criterion twice and the keep rule said revert | Second judge | The rule then took a gain on one reading and asked two readings of a drop, so a pass that was noise raised the bar for the next change. The rule was changed after this: a changed verdict is now the majority of three or five readings. Recorded in [scores/keep-29808a3-to-bdd6113.md](scores/keep-29808a3-to-bdd6113.md) |
| Criterion 10 fails on 18 of 18 pages at `a884167` | Second judge | Not a miss by the evidence so far: each sentence names terms the page does not explain, and the reference fixture passes |

## How this was run

```bash
python3 -I evals/quality/labels/build_labels.py
python3 -I scripts/page_score.py observations fixtures 6f6795c 8bf75e7 > observations.jsonl
eval-ratchet calibrate judge-593e49d653fa75cd --labels evals/quality/labels/labels.jsonl \
  --verdicts observations.jsonl
```

`eval-ratchet calibrate` was pointed at a fresh records directory. The run was made with engine
version 0.2.4, when the command still had its earlier name. The records directory on the
build host holds a comparison written by an older engine version, and the engine refuses to load
it. The label file and the repository's configuration are as committed.

`labels.jsonl` names each item by digest. `index.json` beside it says which page, commit and
criterion each digest stands for.

## What the runs cost

List prices from the AWS Pricing API, read 2026-12-11.

| Run | Judge | Pages | Model calls | US dollars |
|---|---|---|---|---|
| `fixtures` | second | 6 | 60 | 0.96 |
| `a884167` | second | 18 | 178 | 5.23 |
| `6f6795c` | second | 11 | 108 | 2.45 |
| `8bf75e7` | second | 18 | 178 | 3.44 |
| `29808a3` | second | 18 | 179 | 5.34 |
| `bdd6113` | second | 18, of which 13 carried from `29808a3` | 50 | 1.64 |
| `e494454` | second | 22, of which 17 carried from earlier runs | 50 | 1.87 |
| `a884167-linked-pages` | second | 8 | 74 | 2.22 |
| `645cfc4` | second | 26, of which 20 carried from earlier runs | 60 | 2.51 |
| `d4eef2e` | second | 26, none carried | 260 | 9.10 |
| `b28e65f` | second | 26, of which 4 carried from `d4eef2e` | 220 | 7.56 |
| `35ee31e` | second | 2 | 20 | 0.73 |
| `b2311b4` | second | 2 | 20 | 0.65 |
| `04fe54d` | second | 1 | 10 | 0.42 |
| `846a23a` | first | 18 | 180 | 3.97 |
| `fixtures-first-judge` | first | 6 | 60 | 0.74 |

Calls made outside these runs, at the same prices:

| What | Model calls | US dollars |
|---|---|---|
| Three second readings for the keep rule | 3 | 0.25 |
| Two further readings of criterion 6 on self-improving systems at `29808a3` | 2 | 0.08 |
| One page judged to show that a verdict from another judge id is not carried | 9 | 0.18 |
| The first attempt at `a884167`, thrown away for the capture defect above | not counted | 2.17 |
| The depth wording probes | not counted | about 1.2 |
| Further readings at `645cfc4` under the majority rule: 72 verdicts, 66 settled on three readings and 6 on five | 155 | 6.66 |
| Further readings at `d4eef2e` under the majority rule: 19 verdicts, 11 settled on three readings and 8 on five | 54 | 1.63 |
| Further readings at `b28e65f` under the majority rule: 17 verdicts, 9 settled on three readings and 8 on five | 50 | 1.71 |
| Further readings at `35ee31e`: 2 verdicts, both settled on three readings | 4 | 0.05 |
| Further readings at `b2311b4`: 1 verdict, settled on three readings | 2 | 0.04 |
| Two readings to check the reread command | 2 | 0.05 |
