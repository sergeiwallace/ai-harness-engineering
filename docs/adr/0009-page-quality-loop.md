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
| Browser cases | One case per page in the `browser` suite. Headless Chromium loads the built page at 1920x1080 and 1280x720, scrolls it one screen at a time, opens every expandable block, follows the next-page link, zooms from 100% to 250% and takes a screenshot of each state. Code graders fail on a console error, a failed request, a broken image, horizontal overflow, or a next link that does not reach the next page | Yes, through `eval-ratchet compare` |
| Rubric judge | One case per page in the advisory `quality` suite. Each rubric criterion is one `llm` grader that asks one yes or no question about the page's screenshots or its visible text | Through the keep rule below |
| Keep rule | `scripts/page_score.py` reads the baseline and candidate run records and compares each page's score | Yes |

✅ Resolved by Fable orchestrator (talk-loop-coordinator). Criterion that moved it: adopt the
engine the repo already runs before writing a new one. Confidence: high.

### The score

A page gets a band from 1 to 5 and, inside the band, the number of criteria it passes out of
twelve. A score is always written with its scale, for example "2/5 (8 of 12)". A reply that is not
a clear yes or no counts as not passed.

| Band | Meaning | How a page gets it |
|---|---|---|
| 1/5 | Not presentable | Criterion 1 or 2 fails. Rendering and reflow under zoom are gates, not points |
| 2/5 | Light | The gates pass and criterion 4, 5, 6 or 9 fails: visual quality, block text, skimmable or depth |
| 3/5 | Presentable, not yet reviewed | The gates and the four teaching criteria pass |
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
| 2 | Reflows under zoom: with the browser zoomed to 150%, 200% and 250%, nothing is clipped or overlapping and nothing needs sideways scrolling | Zoomed screenshots, and the browser case's overflow check at each zoom |
| 3 | First screen: the first 1920x1080 screenshot shows the title, a list of 3 to 5 short key points and at least the top of a diagram, with no paragraph before the list | Screenshots |
| 4 | Visual quality: each diagram is uniform and undistorted, its arrows are one size, its parts are labelled, and it explains an idea | Screenshots |
| 5 | Block text: with expandable blocks closed, no screenshot shows a paragraph longer than three lines | Screenshots |
| 6 | Skimmable: each section, seen from its heading at 1920x1080 with expandable blocks closed, fits on one screen and makes one point that a person gets in a few seconds from the heading and one figure, table or short list. The Sources and Next sections are not counted | One screenshot per section, taken with its heading at the top, and each section's measured height |
| 7 | Structure: each section shows a figure, table or list on its first screen, with at most one sentence of no more than two lines before it, and blocks have clear space between them | The section screenshots |
| 8 | Detail behind links: each content section ends with a "Read more" line that links a deeper page or a named outside source, and long detail sits behind those links or in an expandable block. The Key points, Try it, Next and Sources sections need no such line | Visible text |
| 9 | Depth: the page holds a worked example with concrete numbers, a comparison table and a table of what goes wrong | Visible text |
| 10 | Audience fit: a person who uses only a chat app or an editor assistant can follow it; each term such a person would not know is explained at first use or in a short word list on the first two screens; and a "Try this Monday" box needs no custom tooling | Visible text |
| 11 | Source support: every number, quotation and named finding from outside the site is tied to a named source in the Sources list | Visible text |
| 12 | Story order: the page runs what it is, why it matters, how it works, what goes wrong, try it, sources | Visible text |

No criterion scores text size. Sergei ruled on 2026-12-11 that font size matters little because he
zooms the browser to suit the room, and that what matters is a page that reads as a slide when
skimmed, with detail moved to linked pages. That ruling replaced a legibility criterion with the
reflow gate, tightened the block-text line from five lines to three, and added criteria 6 and 8.

✅ Resolved by Fable orchestrator (talk-loop-coordinator). Criterion that moved it: the owner's
ruling on what a presentable page is. Confidence: high.

Criteria 6, 7, 8 and 10 were reworded on 2026-12-11 after the first judged run, at commit
`846a23a` (`docs/changelog/scores/846a23a.md`). That run failed criteria 6 and 10 on all 18 pages,
so neither told one page from another.

| Criterion | What the first wording measured | What changed |
|---|---|---|
| 6 Skimmable | Fixed 1080-pixel screens. A section boundary that fell mid-screen failed the page, and an author cannot control where it falls once the reader zooms | Judged per section, from its heading, with its height measured |
| 7 Structure | Any sentence before a table failed the section | One sentence of two lines may introduce the table |
| 8 Detail behind links | Key points, Try it, Next and Sources each needed a "Read more" line | Those four sections are exempt |
| 10 Audience fit | Every term defined at the exact point of first use, key points included | A short word list on the first two screens also counts |

A reworded criterion is a new judge. Scores under the first judge are kept beside the new ones
and are never compared with them. The reference fixture, written to pass every criterion, is
judged under the new wording before any page score is trusted.

✅ Resolved by Fable orchestrator (talk-loop-coordinator). Criterion that moved it: a criterion
has to measure something the page's author controls and the presenter sees. Confidence: medium.
Post-build review: these four rewordings loosen what the judge first applied, on the
coordinator's reading of the owner's ruling. They wait for his verdict on a judged page.

Yes or no answers were chosen over asking the judge for a 1 to 5 number. The band is computed
from the answers, never asked for. Each answer can be checked against
a person's label, which a scale point cannot, and the site's own page on model judges teaches the
same rule. The cost is twelve calls a page instead of one. It is bounded by sending text-only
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

Amended on 2026-12-11 after the first measured step: a changed verdict in either direction is
settled by the majority of repeated readings, not by one reading. See "A gain read once can be
one lucky reading" under Implementation state.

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
| Sergei's verdict on a page version | `human-outcome` | The reference. His first verdict, that the pages before this loop were too light on detail, labels criterion 9, depth, as fail for every talk-path page at that commit |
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
    exit 0 keep, 3 hold (a changed verdict awaiting its further readings), 4 revert
```

## Risks

| Risk | Control | What remains |
|---|---|---|
| The judge passes a page a person finds weak | Calibration against Sergei's verdicts, anchors, and a person's label outranking the score | Wide bounds while labels are few |
| The loop tunes pages to the judge | Authors never see the instructions or the fixtures, only failed criteria. The browser cases and a person's review are separate signals | A rubric gap stays open until a verdict exposes it |
| Same model family as the authors | A second model, a blind prompt, protected files | Shared blind spots. A judge from another family is the follow-up |
| Cost | Text-only criteria send no images, the baseline arm is the last kept run, and `[budget]` holds a hard limit | A full round is still hundreds of calls |
| A screenshot judge reads size poorly | No criterion asks about text size. Criterion 2 asks only whether a zoomed page clips, overlaps or scrolls sideways, and the browser case measures the overflow | Whether a room can read it stays with the presenter, who sets the zoom |

## Rejected

- Asking the judge for a 1 to 5 number. No label can confirm a scale point, and the first two
  review passes scored that way read too generous.
- A mean over criteria. It let a good diagram hide a thin page.
- Letting the judge block alone. With one model family and few labels, a wrong verdict would
  hold good pages back.
- Judging the Markdown source. The failure this loop answers was invisible in the source.

## Implementation state

As built on 2026-12-11. This section says what runs today and where it differs from the text
above.

### What runs

| Part | File | State |
|---|---|---|
| Capture for the judge | `evals/quality/capture.py` | Runs. Takes the screens, one screenshot per section, section heights, zoom overflow and visible text |
| Rubric judge | `scripts/page_judge.py run` | Runs. One model call per judged criterion per page |
| Score table and keep rule | `scripts/page_score.py` | Runs. Exit codes as in Interfaces, plus 2 when the two runs name different judges |
| Further readings of a changed verdict | `scripts/page_judge.py reread` | Runs. Reads each changed verdict twice more and stores the majority of three, or of five after a two-to-one split. It replaces the earlier `confirm`, which read a drop once more |
| Fixtures and labels | `evals/quality/fixtures/`, `evals/quality/labels/` | In place. Calibration is in `docs/changelog/judge-calibration.md` |
| Engine-native `quality` suite | `eval-ratchet.toml` | Not wired. See the fallback below |

### Declared fallback: the judge runs beside the engine, not inside it

The decision above has the engine call the judge through its `llm` grader. Today the two scripts
run the judge directly and write the verdict files the score rule reads. The reasons:

1. A suite's cases are every subdirectory of `evals/<suite name>/`. A suite named `quality` over
   `evals/quality/` makes `eval-ratchet validate` stop with `evals/quality/fixtures: no case.toml`,
   exit 2, because `fixtures/`, `labels/` and `runs/` are not cases. The suite needs its own
   directory, or those three need a new home.
2. A trial runs in the engine's sandbox, which has no browser. The screenshots must exist before
   the trial starts, so each case would carry a capture made outside the engine. That is what the
   fallback already does.

What is proven for the engine path: `scripts/page_judge.py` with no subcommand is the wrapper the
`llm` grader expects. Fed the engine's own prompt on standard input in one real call, it printed
`{"verdict": "pass", "cost_usd": 0.032042}` and wrote the reason to the file named by
`--reasons`.

What the fallback gives up:

| The engine would give | The fallback does instead |
|---|---|
| Protected files restored from the pinned commit before grading | `evals/` is in `[integrity] protected_paths`. The two scripts are not yet, because another open change edits the same line. Add `scripts/page_judge.py` and `scripts/page_score.py` when it lands |
| A recorded run per trial in the engine's records | Verdict files, the judged manifests and `run.json` committed under `evals/quality/runs/` |
| `[budget]` with a hard limit | Each run prints its token counts and its cost at the list prices it was given |
| A refusal to compare across judges | `scripts/page_score.py` exits 2 when the two runs name different judge ids |
| Verdicts marked `same_family` and advisory | Stated in each table. The score steers the loop and never outranks a person |

Post-build review: the judge runs beside the engine and not as an engine suite, which narrows this record's decision that the engine calls the judge. The coordinator accepted the fallback to get a scored version before the talk. It waits for the owner's review, and the two reasons above are the work needed to undo it.

### Other differences from the text above

- The screenshots and the manifest the judge reads come from `evals/quality/capture.py`, not from
  `scripts/browser_check.py`.
- Criteria 1 and 2 are decided in code from the capture's findings. The model is not asked.
- Criterion 6 fails in code, with no model call, when a counted section is taller than one 1080
  pixel screen. A heading that is not shown, such as the present-mode card's, starts no section.
- Part 1 of the keep rule, the `browser` suite, belongs to a separate change. `scripts/page_score.py`
  applies parts 2 and 3 and holds until every changed verdict has its further readings.
- `eval-ratchet calibrate` was run with a fresh records directory. The records directory on the
  build host holds a comparison written by an older engine version, and the engine refuses to
  load it. The repository's configuration was not changed.

### Weaknesses the fixtures and labels found, and what was decided

Three findings from the first calibration, in `docs/changelog/judge-calibration.md`.

| Finding | Evidence | Options | Decision |
|---|---|---|---|
| A page whose numbers are not tied to sources can reach 3/5 | The sources-untied fixture scores 3/5 (10 of 12). Criterion 11 fails it, but 11 does not set the band | Leave the bands as they are today. Make a criterion 11 fail cap the page at 2/5. Make it a gate at 1/5 | Leave the bands for this climb. Criterion 11 failed on 0 of 18 pages at `a884167`, so a cap would move no score today, and a band change in the middle of a climb breaks the comparison with the baseline. A criterion 11 fail on a talk page is fixed in the next round whatever its band |
| The depth criterion misses part of what the owner meant | He called ten pages too light. Criterion 9 failed 6 of them and passed 4 | Reword criterion 9 now. Keep it and rely on the other teaching criteria. Wait for his verdict on a current page | Keep it for this climb. The four it passed still scored at most 2/5 because another criterion failed, so the anchor held. A rewording needs a pass label from him to aim at, and none exists |
| The keep rule can treat a correct fail as noise | From `8bf75e7` to `a884167` the first reading failed an uneven bar chart, the second passed it, and the rule kept. By eye the first reading was right | Count a drop on one reading. Keep the second reading and look at the screenshot when the two disagree | Keep the second reading, because one reading alone reverts good work on judge noise. When the two readings disagree, a person or the coordinator looks at the screenshot and the keep record says what was seen |

✅ Resolved by Fable orchestrator (talk-loop-coordinator). Criterion that moved it: do not change
the instrument in the middle of the climb it measures. Confidence: medium.
Post-build review: the bands still let an untied source reach 3/5, and criterion 9 still passes
pages the owner may call too light. Both wait for his verdict on a current page.

### A gain read once can be one lucky reading

The first measured step of the climb found a second weakness in the keep rule. It is the mirror
of the third finding above.

| What happened | Evidence |
|---|---|
| The rule reverted a page that had not changed | From `29808a3` to `bdd6113` the rule said revert on Self-improving systems, criterion 6. The section it judged was the same in both commits |
| The bar it was held to was one reading | The table at `29808a3` stored a pass from a single reading. Six readings of that unchanged section gave fail, pass, pass, fail, fail, fail |
| Against the version before the climb the page is up | At `a884167` that criterion already failed, and the page went from 9 to 10 of 12 |

| Option | For | Against |
|---|---|---|
| Leave the rule: a gain counts on one reading, a drop is read twice | No change in the middle of the climb | One lucky pass sets a bar that the same page then fails, and good work is reverted |
| Read a gain twice, like a drop | Symmetric, and cheap | Would not have caught this case: the second and third readings both passed |
| Settle every changed verdict by the majority of repeated readings | The stored verdict is the one most readings give. On this case four of the six readings fail, so the majority is fail | More judge calls, at about six US cents a reading |
| Reword criterion 6 until readings agree | Removes the noise at its source | A reworded criterion is a new judge id, so every score before it stops being comparable |

Decision: the majority of repeated readings. When a criterion's verdict for a page differs from
the stored verdict of the last kept version, in either direction, it is read twice more and the
majority of three is stored. When the three split two to one, it is read twice more and the
majority of five is stored. The keep record says how many readings each changed verdict had. The
extra cost is bounded, because only changed verdicts are read again. Under this rule the step
from `29808a3` to `bdd6113` is keep: the stored pass was noise, and the page did not drop.

Rewording criterion 6 stays the lasting fix. It waits until after the talk, because it starts a
new judge id.

✅ Resolved by Fable orchestrator (talk-loop-coordinator), on the session lead's ruling that the
keep rule compares against the majority of repeated readings and not one lucky reading. The
counts of three and five are the orchestrator's. Criterion that moved it: a score table must not
overstate or understate a step because of one judge call. Confidence: medium.
Post-build review: this record was written before `scripts/page_score.py` applied the rule. The
scripts apply it from the step that ends at `645cfc4`. A keep record that states no reading counts
was made under the older rule, and a gain in it rests on one reading.

### The word list limit: ten rows, not six

Criterion 10 failed on 17 of 18 talk pages at `e494454` for one reason: the page used terms its
word list left out. The page format allowed at most six rows, and many pages use more than six
terms a chat-app user would not know, so the format and the criterion could not both be met.

| Option | For | Against |
|---|---|---|
| Keep six rows and explain every other term where it is first used | The word list stays short | More words inside sentences, on pages already marked down for block text |
| Ten rows, and first-use explanations beyond ten | Most pages fit all their terms in one table that a viewer can skip | A longer table on the second screen |
| No limit | Every term in one place | The section grows past one screen and fails criterion 6 |

Decision: ten rows. The cost is a taller second screen, and it is bounded by measurement: the
word list section must stay under 950 px at 1920 wide. The longest list after round 2 is ten rows
and 592 px. `docs/procedures/page-format.md` now says ten.

✅ Resolved by Fable orchestrator (talk-loop-coordinator). Criterion that moved it: a page must be
able to meet the format and the audience criterion at once. Confidence: medium.

### The second measured step said revert, and what was decided

The keep rule from `645cfc4` to `d4eef2e`, after round 2 of the page fixes, came out as revert.
Two pages decide it. The verdicts were settled by the majority of readings.

| Page | Before | After | What decides it | Readings, in order |
|---|---|---|---|---|
| Self-improving harness research | 2/5 (10 of 12) | 2/5 (9 of 12) | Criterion 4 now fails: one label in a diagram is smaller than the rest | fail, fail, fail |
| | | | Criterion 12 now fails: no why-it-matters section before how it works | fail, pass, fail, pass, fail |
| From prompts to context to loops | 3/5 (11 of 12) | 2/5 (10 of 12) | Criterion 6 now fails: one section makes two points | fail, fail, pass, fail, fail |

Round 2 did what it aimed at on the first page: criterion 6, its target, now passes three of
three. Round 2 did not edit the second page at all.

| Option | For | Against |
|---|---|---|
| Revert both pages to their content at `645cfc4` | It is what the rule says | The second page has nothing to revert: its text is the same in both versions. Reverting the first brings back the packed table that criterion 6 failed |
| Fix forward, then score again, with a deadline for the page round 2 changed | Keeps the gain and removes the two new fails, which are small. The rule is met at the next version or the page goes back | For about two hours main carries a page the rule would not keep |
| Keep both as they are and note it | No work | A drop the judge names would stay on the site for the talk |

Decision: fix forward.

- Self-improving harness research: round 3 fixes the label and the section order. If the page
  read after round 3 does not reach at least 10 of 12, it goes back to its content at `645cfc4`
  before the talk.
- From prompts to context to loops: no revert, because there is no worse version to remove. Its
  stored pass was one reading, and four of five readings of the same section fail, so the
  section never met the criterion. Round 3 splits that section.

Round 2 also showed why one fix per page is not enough. On four pages it fixed the section the
judge had named, and the judge then named another stacked section on the same page. Round 3
therefore checks every section of a page against the rule of one element per section, with a
count made by a script before the judge sees the page.

✅ Resolved by Fable orchestrator (talk-loop-coordinator). Criterion that moved it: keep a
measured gain, and never leave a named drop on the site for the talk. Confidence: medium.
Post-build review: between the round 2 landing and the round 3 score, main held one page that the
keep rule said to revert. The keep record for this step states the rule's own outcome unchanged.

#### The settled result names four pages, and what was decided for the other two

The section above was written on the readings available at 14:40Z. When every reading had
settled, four pages scored lower, not two. The full record is
[keep-645cfc4-to-d4eef2e.md](../changelog/scores/keep-645cfc4-to-d4eef2e.md).

| Page | Before | After | What decides it | Readings, in order |
|---|---|---|---|---|
| Hill-climbing and its traps | 3/5 (11 of 12) | 2/5 (10 of 12) | Criterion 6 now fails: "Why it matters" stacks a chart and a six-row table | fail, fail, pass, fail, fail |
| Verification, trust and incentives | 3/5 (11 of 12) | 3/5 (10 of 12) | Criterion 11 now fails: one finding in an expandable block points to another site page, not to the Sources list | fail, fail, pass, fail, fail |

Round 2 edited neither page. On the traps page the same section has been read ten times across
the two commits: five pass, five fail. That is a section on the edge of the criterion, and the
stored pass was the lucky side of it.

Decision: fix forward, as for the first two pages. Neither page has a worse version to remove.
The traps page's "Why it matters" section is split in two, and the finding on the verification
page gets its source in the Sources list. Both are a small fourth round. If that round is not
merged by 16:10Z the pages stay as they are for the talk, and the two fails stay in the table.

The session that launched the loop set time limits on the whole decision: round 3 is merged and
live by 16:15Z or it does not ship, and the research page's fallback to its `645cfc4` content is
decided by 16:45Z on the readings available then. It also asked that From prompts to context to
loops be recorded as a measurement correction, not as a drop caused by round 2, which is how the
keep record states it.

✅ Resolved by Fable orchestrator (talk-loop-coordinator). Criterion that moved it: a drop on a
page nobody edited is the judge's noise or an old lucky reading, and the remedy is to fix the
section the judge names, not to revert text that did not change. Confidence: medium.

### The talk landing page is a hub: criteria 9 and 12 do not apply to it

The talk landing page scored 2/5 (4 of 12) at `d4eef2e`, failing criteria 3, 4, 6, 7, 8, 9, 10
and 12. It is the page the presenter opens first and scrolls, and its job is to route: 15 stops,
two buttons, the slide list. Criterion 9 asks for a worked example with numbers and a table of
what goes wrong. Criterion 12 asks for why-it-matters, what-goes-wrong and try-it sections in
order. Meeting both on this page would add three or four sections to a page that should stay
short, and the site's rule is that depth lives in linked pages.

| Option | For | Against |
|---|---|---|
| Meet all eight criteria on the landing page | The judge's score can reach 3/5 | The hub grows by several screens, and the presenter scrolls past content that the linked pages already hold |
| Fix 3, 4, 6, 7, 8 and 10, and declare 9 and 12 as exceptions for a hub page | The page stays short. The first screen gets key points and a diagram, and the terms in the stop list are explained | The judge keeps failing 9 and 12, so the page cannot read higher than 2/5 |
| Leave the page as it is | No risk before the talk | The first screen has no key points and no diagram |

Decision: the second option. The page gets one "Why it matters" sentence that links to the pages
that hold the worked example, the traps and the first steps. Its height may grow by about one
screen at most. The score table keeps the judge's verdicts on 9 and 12 as the judge wrote them,
and a reader of the table should read this page's score as out of ten criteria.

✅ Resolved by Fable orchestrator (talk-loop-coordinator), on a ruling from the session that
launched the loop. Criterion that moved it: the page a presenter scrolls first stays short, and
depth stays in linked pages. Confidence: high.
Post-build review: a founding requirement is narrowed here. The talk landing page is exempt from
criteria 9 and 12, so its judged score stays at 2/5 by design. The judge is not changed to know
about hub pages; if more hub pages appear, the criteria should name the page kind.

### The third measured step, and the last rounds before the talk

The third measured step read main at `b28e65f` against the stored table at `d4eef2e`. It covers
the word lists on twelve pages (pull request 63), the reworked talk landing page (68) and round 3
on six pages (66). The table and the keep record are in
[scores](../changelog/scores/README.md). The rule said keep: no page scored lower and nine scored
higher. With each page at its latest reading, the 18 talk pages stand at 0, 2 and 16 across 1/5,
2/5 and 3/5, against 0, 8 and 10 before the step.

Four things were decided while it ran and just after.

| Question | Decision | Why |
|---|---|---|
| The research page had a fallback: back to its `645cfc4` content if it read below 10 of 12 | No revert | It read 2/5 (10 of 12), the same as at `645cfc4`. Criteria 4 and 12, which round 2 broke, pass again on three readings each |
| Round 4 (the traps page and the verification page) had a 16:10Z limit, and another session's change took the version number the layout fix was gating with | Round 4 went first; the layout fix's running gate was stopped and it re-gated after | The gate's result could not be used once main moved, and the item with the limit should not wait behind it. Round 4 merged at 15:47Z |
| The talk landing page still failed 6, 7 and 10 after its rework | A fifth round: the one-sentence "Why it matters" section becomes a fourth key point, the key points say their terms in plain words, and a link on the first screen jumps to the word list | A section with one sentence and no figure fails two criteria by itself. Moving the word list above the 15 stops would push the path below the second screen, which an earlier ruling forbids. Outcome: the judge passed nothing new on that page. On 6 and 7 it named two other sections, Slides and Sources, that show only closed blocks. The same round moved the research page to 3/5 (11 of 12) |
| The research page's sequence diagram was shown 704 px wide, so its text rendered at 5 to 9 px and could not be read on a screen share | A sixth round: the figure fills the content column and the font sizes inside the file go up. Message and participant labels render at 14.6 px and the smallest text at 12.2 px | Readable labels matter more than the section fitting one screen. The cost: that section is now 1066 px tall at 1920 wide, over the 950 px this loop aims for, and four labels were shortened to fit their boxes |

The layout fix on the building-your-own-harness overview (pull request 70) carries its table rule
in a style block inside the page. The stylesheets belong to another work stream today, and a
page-local rule was the smallest change that fixed the 200 percent zoom reading. It should move
to the stylesheet after the talk.

✅ Resolved by Fable orchestrator (talk-loop-coordinator). Criterion that moved it: land the
fixes the judge names while a score can still be read before the talk, one gate at a time, and
revert only when a page reads worse than the version it would go back to. Confidence: medium.
Post-build review: one requirement is narrowed. Pages changed by rounds 4, 5 and 6 were read as
short follow-ons on those pages only, not as a full fourth step over every page, because the time
before the talk did not allow one. A page-local style block is on the site against the rule that
styles live in the stylesheet.
