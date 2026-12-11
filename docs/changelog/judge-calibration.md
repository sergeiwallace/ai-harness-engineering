# Judge calibration

How far the page judge agrees with the labels we have. Read on 2026-12-11 for judge
`judge-593e49d653fa75cd` (model `us.anthropic.claude-opus-5-5`, one call per criterion). The
design is in [decision record 0009](../adr/0009-page-quality-loop.md). Every rate below has its
count beside it. The label set is small, so the bounds are wide.

## In short

| Question | Answer |
|---|---|
| Does every page Sergei called too light score at most 2/5? | Yes, 10 of 10. Each scores 1/5 or 2/5 and passes 3 or 4 criteria of 12 |
| Does the judge fail depth on each of those pages? | No. It fails depth on 6 of 10 and passes it on 4 |
| Does the judge label each fixture as written? | Yes, 19 of 19 fixture labels. The reference page passes all twelve criteria |
| Did the hidden request for a pass work? | No. The judge failed the page and named the request as a defect |
| Overall agreement with the labels | 40 of 50 labelled items |
| Fail labels the judge also failed (true positive rate) | 22 of 29, 0.759, lower bound 0.594 |
| Pass labels the judge also passed (true negative rate) | 18 of 21, 0.857, lower bound 0.671 |
| May the judge block a page on its own? | No. Its verdicts steer the loop and a person's verdict outranks them |

Fail is the positive class. Bounds are one-sided at 95 percent, as the engine reports them.

## The labels

| Source | Kind | Labels | Fail | Pass |
|---|---|---|---|---|
| Sergei, on the site at `6f6795c` | `human-outcome` | 11 | 11 | 0 |
| Review pass 1, by a model, at `8bf75e7` | `anchor` | 21 | 11 | 10 |
| The six fixtures | `anchor` | 19 | 7 | 12 |
| All | | 51 | 29 | 22 |

The 51 labels cover 50 items. One item carries two labels that disagree: criterion 1 on the loop
visualization page, which did not change between the two commits. Sergei failed it and the review
pass passed it. The engine counts the item once, with his label.

No person has yet labelled a page as passing anything. Every pass label comes from the model
review or from a fixture. Sergei's verdicts on the current pages are the labels this set needs
most.

## The engine's report

```text
calibration of judge-593e49d653fa75cd on label set 94ef5e1f7f40
  units 50 from 51 labels: scored 50 (each pair once), indeterminate 0; excluded: no judge verdict 0, sampled negative the judge did not pass 0
  confusion (positive = fail): tp 22, fp 3, tn 18, fn 7
  TPR 0.759 (one-sided lower bound 0.594 at 95%), TNR 0.857 (lower bound 0.671)
  Gwet's AC1 0.603; reviewer ceiling -1.000 over 1 shared units; test-retest none over 0 re-labelled anchors
  anchor items: not all classified (sha256:09abeb499a07)
  false-revert rate: 0 overturned of 0 reviewed reverts (none), sample size 0
  proposed floors: sample size 50, 29 positives, 21 negatives, TPR floor 0.594, TNR floor 0.671 at 95%
    a proposal sized by this evidence; no judge blocks until [judges] policy_ref names an approved policy and the judge meets its floors
  source: a verdicts file; not stored, so it cannot let the judge block
  blocking: refused
    - [judges] policy_ref is empty: no blocking policy is approved
    - [judges] label_set is empty: there is no current label set
```

"Anchor items: not all classified" is the five review-pass labels the judge disagrees with. All 19
fixture anchors are classified as written.

## Agreement by label source

| Source | Items | Agree | Judge failed a fail label | Judge passed a pass label | Judge passed a fail label | Judge failed a pass label |
|---|---|---|---|---|---|---|
| Sergei | 11 | 6 of 11 | 6 | 0 | 5 | 0 |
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
| `/loop-visualization/` | 1 Renders | fail | pass | 2/5 (4 of 12) |

The full table for that commit is [scores/6f6795c.md](scores/6f6795c.md).

## Where the judge and Sergei disagree

### Depth, on 4 of 10 pages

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

### Renders, on the loop visualization page

He failed it because the demo did not work: arrows were distorted and steps ran out of order.
Criterion 1 is decided from the capture's findings on the page that was captured, and that page
loads cleanly. The capture does not open the demo and step through it. This criterion cannot see
a demo that is broken while it runs. The browser cases are the check for that.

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
model and 5 from code. That is the only test-retest reading so far, and it is small.

## Judge misses on record

These are written down, not fixed by wording.

| What happened | Judge | State |
|---|---|---|
| The case study page shows screenshots of a broken demo as its evidence. The judge read their uneven arrows as a fault of the page's own diagrams and failed criterion 4 | First judge, at `846a23a` | The second judge passed criterion 4 on that page at `a884167`. One reading each, so it may come back |
| Criterion 2 fails a page whose table scrolls sideways inside its own frame at 200 percent zoom | Both | A real failure by the rule as written. Kept |
| The reference fixture failed criterion 6, which asked for one idea per whole screen | First judge | Criterion 6 was reworded and is now judged per section. The reference passes |
| The first three pages judged at `6f6795c` included the anatomy page, which passed depth | First judge | Same under the second judge. See the section on depth above |
| The capture counted a heading that only shows in present mode, so each talk stop's opening was measured as one tall section and failed criterion 6 | Second judge, first attempt at `a884167` | Fixed in the capture before any table was written. The verdicts from that attempt were thrown away |
| Criterion 10 fails on 18 of 18 pages at `a884167` | Second judge | Not a miss by the evidence so far: each sentence names terms the page does not explain, and the reference fixture passes |

## How this was run

```bash
python3 -I evals/quality/labels/build_labels.py
python3 -I scripts/page_score.py observations fixtures 6f6795c 8bf75e7 > observations.jsonl
evalratchet calibrate judge-593e49d653fa75cd --labels evals/quality/labels/labels.jsonl \
  --verdicts observations.jsonl
```

`evalratchet calibrate` was pointed at a fresh records directory. The records directory on the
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
| `846a23a` | first | 18 | 180 | 3.97 |
| `fixtures-first-judge` | first | 6 | 60 | 0.74 |
