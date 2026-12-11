# Keep rule: `b2311b4` to `04fe54d`

The outcome is keep, exit 0, on the first comparison. No verdict changed, so the rule asked for no
further readings.

`04fe54d` is main after round 6 of the climb, which changed one figure on one scored page: the
sequence diagram on Self-improving harness research is now the full width of the column, with
larger labels. Just that page was captured and judged at `04fe54d`. The talk landing page, the
other page read at `b2311b4`, shows as "not judged" below. Both runs were judged by
`judge-593e49d653fa75cd`.

| Page | At `b2311b4` | At `04fe54d` | Criteria that fail |
|---|---|---|---|
| Self-improving harness research | 3/5 (11 of 12) | 3/5 (11 of 12) | 10, one reading |

Criterion 4, which is about the page's diagrams, passes as it did at `b2311b4`. The judge's sentence
for it at `04fe54d`: The interval chart (screen 1) and the loop sequence diagram (screen 3) are undistorted and fully labelled, with matching arrowheads, a legend, and each explains an idea.

The judge's sentence for criterion 10: Terms a chat-app user would not know go unexplained at first use: 'normal approximation' in the first-screen figure caption and 'mean resolve rate' in the context-files table.

The bands are as in [keep-b28e65f-to-b2311b4.md](keep-b28e65f-to-b2311b4.md): of the 26 scored
pages, each at its latest reading, 0 are at 1/5, 3 at 2/5 and 23 at 3/5.

The table for this page is [04fe54d.md](04fe54d.md).

## First comparison

```bash
python3 -I scripts/page_score.py b2311b4 04fe54d --needed needed.json
```

Exit code 0, keep.

| Page | Before | After | Criteria that changed |
|---|---|---|---|
| /sections/17-building-a-harness/self-improving-harnesses.html | 3/5 (11 of 12) | 3/5 (11 of 12) |  |
| talk-loop-engineering | 2/5 (7 of 12) | not judged | |

keep: no page scores lower than the kept version
