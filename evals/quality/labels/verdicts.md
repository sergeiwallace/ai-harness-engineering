# Review verdicts behind the label set

Each row is one verdict on one page at one commit, in plain words. `labels.jsonl` in this directory
holds the same verdicts in the engine's label format, keyed by the digest of the judged item. The
criterion numbers are those in [decision record 0009](../../../docs/adr/0009-page-quality-loop.md).

A verdict from Sergei is the reference. A verdict from a review pass by a model seeds the set and
never outranks his.

## How to add a verdict

1. Add a row to the table for its source, with the commit the page was reviewed at.
2. Run the quality suite at that commit so the judged item has a digest.
3. Add the label line to `labels.jsonl` and recalibrate the judge.
4. Put the calibration report's rates and counts in the changelog.

## Sergei, on the site as published on 2026-12-10 (commit `6f6795c`)

| Page | Criterion | Verdict | In plain words |
|---|---|---|---|
| Every Loop Engineering page | 7 Depth | fail | Too light on detail to present from |
| Loop talk page | 7 Depth | fail | Too light on detail to present from |
| Loop talk deck | 7 Depth | fail | The slides are too thin |
| Loop visualization page | 1 Renders | fail | The demo did not work: arrows were distorted and the steps ran out of order |

Direction given with these verdicts, which the rubric encodes and which is not a label on any one
page: present by scrolling, so write for that; minimize block text; use progressive disclosure,
visuals, lists, tables and spacing; write for beginner and intermediate users of chat apps and
editor assistants; draw on many recent sources.

## Sergei, on the review scores (2026-12-11)

He read the two scored review passes below, 3.7 and 3.8 out of 5, as too generous beside his own
verdicts. The scale is therefore anchored to him: a page in the state he called too light scores
at most 2/5, a 4/5 needs his verdict of good, and a 5/5 means he would present the page as is.

## Review pass 1, by a model, on commit `8bf75e7`

Scored 1 to 5 on six columns. A score of 3 or below is recorded as fail and 4 or above as pass.

| Page | 1 Renders | 2 Legible | 4 Visual quality | 7 Depth | 10 Story order | 9 Source support | Other |
|---|---|---|---|---|---|---|---|
| Landing | pass | pass | pass | fail | fail | fail | |
| Loop Engineering overview | pass | pass | pass | fail | pass | pass | 3 First screen: fail, two paragraphs came before the diagram |
| Evaluations overview | pass | pass | pass | fail | pass | fail | |
| Loop visualization page | pass | pass | fail | fail | fail | fail | No preview image of the demo |
| Loop talk deck | pass | pass | fail | fail | pass | pass | About 20 of 27 main slides were bullets only |
