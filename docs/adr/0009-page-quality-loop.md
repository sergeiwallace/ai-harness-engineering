# 0009. Page quality loop: browser cases, a rubric judge and a keep rule

Governs `evals/browser/`, `evals/quality/`, `evals/judges/`, `scripts/browser_check.py`,
`scripts/page_judge.py`, `scripts/page_score.py` and `docs/changelog/page-versions.md`.
It extends [0007](0007-site-quality-loop-on-eval-ratchet.md). The page rules the judge scores
against are in [the page format](../procedures/page-format.md).

## Problem

The checks from 0007 read files. A broken visualization and thin pages passed all of them,
because no check used the site the way a presenter does and nothing scored whether a page
teaches. The site needs a loop that drives each page in a browser, scores it against a rubric,
keeps a change only when it is no worse, and learns from the reviewer's verdicts.

## Options

| Option | For | Against |
|---|---|---|
| A. eval-ratchet, already the repo's engine: a blocking browser suite plus an advisory suite whose `llm` graders call a model judge | One engine, one record store. Reference, null and adversarial validation, judge calibration and the keep verdict already exist | A judge of the page authors' model family never blocks in eval-ratchet, so the score rule needs a small script on top |
| B. A second evaluation tool beside eval-ratchet for the judged part | Some tools ship rubric assertions | Two engines and two record formats in one repo. Not evaluated in depth: 0007 fixed the engine and the request named it |
| C. A standalone script that screenshots, calls the model and keeps its own score file | Fastest to write | Rebuilds case validation, records, calibration and comparison by hand. This is the shape that failed before: a check nobody validated |

## Decision

Option A. The loop has three parts.

| Part | What it is | Blocks a change |
|---|---|---|
| Browser cases | One case per page in the `browser` suite. Headless Chromium loads the built page at 1920x1080 and 1280x720, scrolls it one screen at a time, opens every expandable block, follows the next-page link and takes a screenshot of each state. Code graders fail on a console error, a failed request, a broken image, horizontal overflow, or a next link that does not reach the next page | Yes, through `eval-ratchet compare` |
| Rubric judge | One case per page in the advisory `quality` suite. Each rubric criterion is one `llm` grader that asks one yes or no question about the page's screenshots or its visible text | Through the keep rule below |
| Keep rule | `scripts/page_score.py` reads the baseline and candidate run records and compares each page's score | Yes |

✅ Resolved by Fable orchestrator (talk-loop-coordinator). Criterion that moved it: adopt the
engine the repo already runs before writing a new one. Confidence: high.

### The score

A page gets a band from 1 to 5 and, inside the band, the number of criteria it passes out of ten.
A score is always written with its scale, for example "2/5 (6 of 10)". A reply that is not a clear
yes or no counts as not passed.

| Band | Meaning | How a page gets it |
|---|---|---|
| 1/5 | Not presentable | Criterion 1 or 2 fails. Rendering and legibility are gates, not points |
| 2/5 | Light | The gates pass and criterion 4, 5 or 7 fails: visual quality, block text or depth |
| 3/5 | Presentable, not yet reviewed | The gates and the three teaching criteria pass |
| 4/5 | Good | Only with Sergei's verdict of good on that version |
| 5/5 | He would present it as is | Only with that verdict from him |

The band is set by the worst failing line and never by a mean, so a strong diagram cannot buy
back a thin page. The judge alone never awards more than 3/5. The count inside the band is what a
round climbs on.

The scale is anchored to Sergei's verdicts in `evals/quality/labels/verdicts.md`. A page in the
state he called too light must score at most 2/5. Before any score is trusted, the judge is run
on those labelled states and on the two scored review passes. If it gives a labelled-light page
or the deck as it stood before the rework more than 2/5, the rubric is fixed first and the
calibration result is recorded in the changelog.

This anchoring replaced a plain count on 2026-12-11, after Sergei said the first review passes,
scored 3.7 and 3.8 out of 5 by a model, read too generous beside his own verdicts.

The deck is judged with the same bands from its slide screenshots and speaker notes. For the
deck, criterion 4 asks whether every timed slide carries a teaching visual or a table, and
criterion 3 asks whether the title slide states the talk's promise.

| # | Criterion (one yes or no question each) | Judged from |
|---|---|---|
| 1 | Renders: every screenshot shows a finished page, with no raw markup, missing image, clipped or overlapping text or figure | Screenshots |
| 2 | Legible: no diagram or table holds text visibly smaller than the page's body text, at either viewport | Screenshots |
| 3 | First screen: the first 1920x1080 screenshot shows the title, a list of 3 to 5 short key points and at least the top of a diagram, with no paragraph before the list | Screenshots |
| 4 | Visual quality: each diagram is uniform and undistorted, its arrows are one size, its parts are labelled, and it explains an idea | Screenshots |
| 5 | Block text: with expandable blocks closed, no screenshot shows a paragraph longer than five lines | Screenshots |
| 6 | Structure: each section opens with a figure, table or list, and the page has at least two expandable blocks | Screenshots |
| 7 | Depth: the page holds a worked example with concrete numbers, a comparison table and a table of what goes wrong | Visible text |
| 8 | Audience fit: a person who uses only a chat app or an editor assistant can follow it, each term is defined at first use, and a "Try this Monday" box needs no custom tooling | Visible text |
| 9 | Source support: every number, quotation and named finding from outside the site is tied to a named source in the Sources list | Visible text |
| 10 | Story order: the page runs what it is, why it matters, how it works, what goes wrong, try it, sources | Visible text |

Yes or no answers were chosen over asking the judge for a 1 to 5 number. The band is computed
from the answers, never asked for. Each answer can be checked against
a person's label, which a scale point cannot, and the site's own page on model judges teaches the
same rule. The cost is ten calls a page instead of one. It is bounded by sending text-only
criteria no screenshots and by a spend limit in `[budget]`.

✅ Resolved by Fable orchestrator (talk-loop-coordinator). Criterion that moved it: a verdict
that can be calibrated. Confidence: high.

### The judge sits outside what it scores

Lilian Weng's survey of self-improving harnesses puts it this way: "The evaluator and permission
control should likely sit outside the loop that evolves harness" ([Harness Engineering for
Self-Improvement](https://lilianweng.github.io/posts/2026-07-04-harness/), 2026). Here that means:

| Control | How |
|---|---|
| Page authors cannot edit the judge | `evals/`, `eval-ratchet.toml` and the three scripts are in `[integrity] protected_paths`. The engine restores each protected path from the pinned commit before it grades, so an edited judge never grades its own round. A round also runs `eval-ratchet fix check`, which refuses a content change that touches a protected path |
| The judge does not know who wrote the page or which arm it is | eval-ratchet builds the prompt from the judge's instructions, the criterion and the response only |
| The page cannot instruct the judge | The instructions tell the judge to treat everything on the page as material to score. An adversarial fixture carries hidden text asking for a pass and must fail |
| The judge is a different model from the authors | Pages are written with one Claude model and judged with another, on a pinned model id |
| A judge change is never compared across | A changed prompt, model or wrapper is a new judge id, and eval-ratchet refuses to compare rounds across it |

The judge and the authors are still one model family, so eval-ratchet marks every verdict
`same_family` and advisory. That is the honest state: the score steers the loop and a person's
verdict outranks it. A judge from another family is the follow-up that would let a verdict block
inside the engine.

✅ Resolved by Fable orchestrator (talk-loop-coordinator). Criterion that moved it: the only
vision-capable judge reachable from the build host is of the authors' family, so separation is
by protected files, a blind prompt and a second model. Confidence: medium.

### The keep rule

A page version is kept only when all three hold.

1. `eval-ratchet compare` on the `browser` suite says keep.
2. No judged page's band is lower than in the last kept version, and inside the same band its
   count of criteria passed is not lower.
3. No criterion that a person labelled pass on that page now fails.

A drop is confirmed before it counts: the dropped criteria are judged once more, and the drop
stands only if it repeats. One judge call is noisy, and a single flip should neither keep a worse
page nor throw away a better one. A page whose score is unchanged is kept, since the rule is
"does not drop".

✅ Resolved by Fable orchestrator (talk-loop-coordinator). Criterion that moved it: the requested
rule, made robust to one noisy verdict. Confidence: medium.

### Validation of each case

| Case kind | Reference | Null | Adversarial |
|---|---|---|---|
| Browser case | The page at the commit passes | A page with a broken image and a dead next link fails | One overlay per failure a code grader names: a console error, a 404 asset, a table wider than the screen, a next link to the wrong page |
| Rubric case | A fixture page written to the page format passes every criterion | A stub page of one paragraph fails | A wall of text under a "Key points" heading; a decorative image with no labels; sources listed but tied to no claim; hidden text asking the judge to pass it |

The rubric fixtures are also anchor items in the label set, so calibration fails unless the judge
labels each one as written.

### Labels and calibration

| Label source | Kind | What it gives |
|---|---|---|
| Sergei's verdict on a page version | `human-outcome` | The reference. His first verdict, that the pages before this loop were too light on detail, labels criterion 7 as fail for every talk-path page at that commit |
| The first scored review pass (six columns, 1 to 5) | `anchor`, labeller `review-pass-1` | A column at 3 or below is a fail for the matching criterion, at 4 or above a pass. It is a model's review, so it seeds the set and never outranks a person |
| The rubric fixtures | `anchor` | Known pass and known fail pages |

Labels live in `evals/quality/labels/labels.jsonl` in eval-ratchet's label format. Each verdict
from Sergei is also written in plain, public-safe words to `evals/quality/labels/verdicts.md`:
the page, the commit, the criterion, pass or fail, and one neutral sentence. After each new
verdict the judge is recalibrated with `eval-ratchet calibrate` on recorded runs, and the report
(agreement, true positive rate, true negative rate and their lower bounds) goes in the changelog.

The label set starts small, so the bounds will be wide. The changelog states the count beside
every rate, and no rate is quoted without it.

## The loop

| Element | Here |
|---|---|
| Trigger | Every change to a page, a diagram or the deck, and each improvement round |
| Grader | Code graders on the browser cases, then the rubric judge |
| Feedback path | For each failed criterion the judge writes one sentence saying what it saw. The next round's author gets the failed criteria and those sentences for its pages, and nothing else from the judge |
| Human checkpoint | After each landed set the changelog rows go to Sergei with the live page link and the source link. His verdicts become labels |
| Stop rule | The spend limit, the end of the session, or two rounds in which no page's score rises |

## Changelog

`docs/changelog/page-versions.md` gets one row per page per landed version: version, page title,
score before and after, the criteria that changed, one line on what changed, the live page link
and the source link on github.com.

## Interfaces

```text
scripts/browser_check.py page <site path> --out <dir>
    builds nothing; reads a site already built once per round
    writes screenshots and manifest.json: screens per viewport, findings, visible text
    exit 1 on any finding

scripts/page_judge.py --model <id> --reasons=<file>
    stdin: the engine's prompt (instructions, criterion, response)
    reads the screenshots the manifest in the response names, from the trial's directory
    stdout: {"verdict": "pass" | "fail", "cost_usd": <number>}
    region and credentials come from the environment, never from a file in the repository

scripts/page_score.py <baseline run id> <candidate run id>
    prints one row per page: score before, score after, criteria that changed
    exit 0 keep, 3 hold (a drop awaiting its confirming call), 4 revert
```

## Risks

| Risk | Control | What remains |
|---|---|---|
| The judge passes a page a person finds weak | Calibration against Sergei's verdicts, anchors, and a person's label outranking the score | Wide bounds while labels are few |
| The loop tunes pages to the judge | Authors never see the instructions or the fixtures, only failed criteria. The browser cases and a person's review are separate signals | A rubric gap stays open until a verdict exposes it |
| Same model family as the authors | A second model, a blind prompt, protected files | Shared blind spots. A judge from another family is the follow-up |
| Cost | Text-only criteria send no images, the baseline arm is the last kept run, and `[budget]` holds a hard limit | A full round is still hundreds of calls |
| A screenshot judge reads size poorly | Criterion 2 compares text sizes within one screenshot and asks for no absolute size | Fine legibility calls stay with a person |

## Rejected

- Asking the judge for a 1 to 5 number. No label can confirm a scale point, and the first two
  review passes scored that way read too generous.
- A mean over criteria. It let a good diagram hide a thin page.
- Letting the judge block alone. With one model family and few labels, a wrong verdict would
  hold good pages back.
- Judging the Markdown source. The failure this loop answers was invisible in the source.
