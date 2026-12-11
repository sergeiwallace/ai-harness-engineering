# Page score tables

One file per scored site commit, named by the short commit. Each table has one row per page:
the score, and for every failed criterion the one sentence the judge wrote. The design is in
[decision record 0009](../../adr/0009-page-quality-loop.md).

## How to read a score

| Part | Meaning |
|---|---|
| `1/5` | Criterion 1 (renders) or 2 (reflows under zoom) failed. These are decided by the capture's measurements in code |
| `2/5` | The two gates pass and criterion 4, 5, 6 or 9 failed |
| `3/5` | The gates and those four pass. The judge alone never gives more |
| `(8 of 12)` | Criteria passed, out of twelve. This is the number a round climbs on |

The judge is a model of the same family as the page authors, so its verdicts steer the loop and
never outrank a person's verdict.

## How a table is made

1. Build the site at the commit with the GitHub Pages image, into an empty directory:

   ```bash
   docker run --rm -v "$PWD":/srv:ro -v "$OUT":/out -w /tmp --user "$(id -u):$(id -g)" \
     -e HOME=/tmp -e JEKYLL_ENV=production --entrypoint bash \
     ghcr.io/actions/jekyll-build-pages:latest -lc \
     "export PATH=\$(ruby -e 'print Gem.bindir'):\$PATH; github-pages build --source /srv --destination /out/ai-harness-engineering"
   ```

2. Serve it on a local port and stop the server by its process id when done:

   ```bash
   python3 -m http.server 4340 --bind 127.0.0.1 --directory "$OUT"
   ```

3. Capture each page in headless Chromium. This writes screenshots and a `manifest.json` per page:

   ```bash
   uv run --no-project --with playwright --with pillow python evals/quality/capture.py \
     --base http://127.0.0.1:4340/ai-harness-engineering --out "$CAPTURES" \
     /talk/loop-engineering/ /sections/24-evaluations/graders.html
   ```

   The pages scored are the stops in `_data/loop_talk.yml`, the Evaluations overview and any page
   the round adds.

4. Judge the captures. The model id and the prices come from the environment, and so do the
   region and the credentials:

   ```bash
   export PAGE_JUDGE_MODEL=<model id>
   export PAGE_JUDGE_PRICES='{"input": 0, "output": 0, "cache_read": 0, "cache_write": 0}'
   uv run --no-project --with boto3 python scripts/page_judge.py run \
     --captures "$CAPTURES" --out evals/quality/runs/<short commit> --commit <short commit>
   ```

   Put the real list prices in US dollars per million tokens in `PAGE_JUDGE_PRICES`. Leave the
   variable unset and the run reports tokens only and says "not priced".

   Add `--carry-from evals/quality/runs/<earlier commit>` to skip pages that did not change. A
   page whose capture is byte for byte the one the earlier run judged, with the same judge, takes
   that run's verdict. The table lists those pages and where each was judged, and their calls
   stay in the earlier run's cost. An unchanged page nearly always gives the same bytes. When a
   screenshot differs at all the page is judged again: at `e494454` one unchanged page of 18 was,
   for a difference of two brightness levels in one 8 by 8 pixel block.

5. Write the table:

   ```bash
   python3 -I scripts/page_score.py table <short commit> --out docs/changelog/scores/<short commit>.md
   ```

6. Compare with the last kept table:

   ```bash
   python3 -I scripts/page_score.py <kept commit> <new commit> --needed needed.json
   ```

   Exit 0 is keep, 4 is revert and 2 is refused (the two runs used different judges). Exit 3 is
   hold: some verdicts changed and need more readings, and `needed.json` lists them. Run
   `scripts/page_judge.py reread --captures "$CAPTURES" --run evals/quality/runs/<new commit> --needed needed.json`
   and compare again, until the comparison no longer holds.

## How a changed verdict is settled

One reading of a criterion is not steady enough to keep or revert on. The same section has been
read as a pass and as a fail.

| When | What happens |
|---|---|
| The first reading of a criterion differs from the verdict stored for the kept version, a gain or a drop | It is read twice more. The majority of three is the verdict |
| Those three split two to one | It is read twice more. The majority of five is the verdict |
| The criterion is decided by measurement | No further reading. A measurement gives the same answer each time |
| The first reading agrees with the kept version | No further reading |

The table of a run lists every verdict that was read more than once, with its readings in order.
The comparison shows the number of readings beside each changed criterion. `reread` refuses a
capture that is not the one the run judged, and its calls are counted apart from the run's.

Runs made before this rule (`a884167`, `29808a3`, `bdd6113`, `e494454`) used an older one: a drop
was read once more and stood only if both readings failed, and a gain was taken on one reading.
Their keep records show that rule's output. Comparing them again with today's script holds
until their changed verdicts are read again.

## What the capture takes

| State | Screens |
|---|---|
| 1920x1080, expandable blocks closed | Every screen, scrolling one screen at a time |
| 1920x1080, expandable blocks closed, by section | One screen per second-level heading, with the heading scrolled to the top |
| 1920x1080, every block opened by a click | Every screen |
| 200 percent zoom | The first two screens |
| 150, 200 and 250 percent zoom | No screenshot. Sideways overflow is measured, with blocks closed and open |

Screenshots are stored 1280 pixels wide. The capture also records the status code, console
errors, failed requests, broken images, raw markup and the page's visible text.

A section runs from one second-level heading to the next. The capture measures each section's
height in pixels and gives it to the judge beside the section's screenshot. A page with no
second-level heading counts as one section.

## What each criterion is judged from

| Criterion | Decided by | From |
|---|---|---|
| 1 Renders, 2 Reflows under zoom | Code | The capture's findings |
| 3 First screen | Model | The first closed screen |
| 5 Block text | Model | The closed screens |
| 4 Visual quality | Model | The closed, open and zoomed screens |
| 6 Skimmable | Code, then model | The section screenshots and heights, without the Sources and Next sections. A section taller than one 1080 pixel screen fails by measurement and no model call is made |
| 7 Structure | Model | The section screenshots and heights, every section |
| 8 to 12 | Model | The visible text, with expandable blocks opened and marked |

In `criterion` mode each judged criterion is one call. In `page` mode all ten are one call. A table
names the mode in its header, and a judge id covers the mode, so two modes are never compared.

## Judges

A judge id covers the instructions, the wording of the criteria, the evidence each criterion
gets, the model and the mode. Change any of them and the id changes. Two tables are compared only
when they name the same judge id, and the keep rule refuses a pair that does not.

| Judge id | What changed | Runs |
|---|---|---|
| `judge-a68b56752fb2ef5f` | The first judge. Criteria 6, 7, 8 and 10 as first written, judged from whole-page screens | `846a23a`, `fixtures-first-judge` |
| `judge-593e49d653fa75cd` | Criteria 6, 7, 8 and 10 reworded. Criteria 6 and 7 judged from one screenshot per section with its measured height | `a884167`, `a884167-linked-pages`, `29808a3`, `bdd6113`, `e494454`, `645cfc4`, `d4eef2e`, `b28e65f`, `35ee31e`, `b2311b4`, `04fe54d`, `6f6795c`, `8bf75e7`, `fixtures` |

How well the judge agrees with a person's labels is in
[judge-calibration.md](../judge-calibration.md).

## Files

| Path | What it holds |
|---|---|
| `evals/quality/runs/<commit>/<page>.json` | The verdict and sentence per criterion, the judge id and the token counts. `carried_from` names the run that judged the page when the verdict was carried over |
| `evals/quality/runs/<commit>/<page>.manifest.json` | The capture's findings and visible text that were judged |
| `evals/quality/runs/<commit>/run.json` | Judge id, model, page count, token totals and the prices used |
| `docs/changelog/scores/keep-<before>-to-<after>.md` | The keep rule run between two tables, with the further readings and its outcome |
| `evals/quality/criteria.json` | The twelve criteria as the judge is asked them |
| `evals/judges/page-quality.md` | The judge's instructions |

Screenshots of site pages are not committed. The steps above remake them.
