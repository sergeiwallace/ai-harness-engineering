# Page versions

One row per page per landed version, newest first. Scores use the bands in
[decision record 0009](../adr/0009-page-quality-loop.md) and are written with their scale, for
example "2/5 (8 of 12)". A band of 4/5 or 5/5 appears only with Sergei's verdict on that version.
"Not judged" means the judge has not scored that version yet.

## Rulings that shape this log

| When (UTC) | Ruling | Effect |
|---|---|---|
| 2026-12-11 07:25 | Sergei: the wiki pages come first, then the slide deck, then the demo app. The app moves out of the way until he deems it ready | Talk-path pages are reworked before slide bodies. No page or slide links the demo app. The ratchet and hill-climbing pages absorb the demo's time |
| 2026-12-11 07:27 | Sergei: the first review scores read too generous beside his own verdicts | Scores are anchored to his verdicts. A page in the state he called too light scores at most 2/5, and the judge alone never awards more than 3/5 |
| 2026-12-11 07:32 | Sergei: font size matters little because he zooms the browser. A page must be easy to take in when skimmed, with detail on linked pages | No criterion scores text size. Reflow under zoom is a gate. Talk-path pages are skim pages whose sections end with "Read more" links to depth pages. The rubric has twelve criteria |

## Judge calibration

No calibration has been recorded yet. Each entry will give the date, the judge id, the label
count, agreement, true positive rate and true negative rate with their lower bounds, and whether
every labelled-light page scored at most 2/5.

## Versions

| Landed (UTC) | Pull request | Merge commit | Page | Score before | Score after | Criteria that changed | What changed | Live page | Source |
|---|---|---|---|---|---|---|---|---|---|
