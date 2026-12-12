# 0007. Site quality loop on eval-ratchet

Governs `eval-ratchet.toml`, the `evals/` case directory and the check script the cases run.

## Decision

The site's pages, the loop talk's slide deck and the loop visualization are checked by a quality loop
that runs on [eval-ratchet](https://github.com/sergeiwallace/eval-ratchet), the open-source
eval-loop engine, pinned to its `v0.3.0` tag (commit `e0ea5cc899606224a9c4cf4514baaa875c14a0ca`) and installed with uv
from git (`uv tool install "eval-ratchet @ git+https://github.com/sergeiwallace/eval-ratchet@v0.3.0"`),
since no package index carries it yet. The site does not carry an engine of its own.

The loop has these parts:

- `eval-ratchet.toml` at the repository root, contract version 1. `cases_dir` is `evals` and
  `records_dir` resolves outside the repository. `seal.exclude_paths` removes `evals` from every
  trial clone. `[integrity] protected_paths` lists `evals`, `eval-ratchet.toml`,
  `scripts/site_check.py`, `scripts/app_check.py` and `scripts/browser_check.py`, the files a
  change under review may not alter. `[runners.command]` reads the Playwright browser store,
  `~/.cache/ms-playwright`, and the site builds under `~/.cache/ai-harness-engineering/site-builds`,
  and writes screenshots only under `~/.cache/ai-harness-engineering/shots`.
- Suites under `evals/<suite>/<case_id>/case.toml`, each case with `workspace = { repo = "@self",
  commit = "@candidate" }`, so a round grades one commit of this repository and `--commit` is the
  candidate dimension when two commits are compared.
- Deterministic graders first. Each case runs one subcommand of a check script in `scripts/`
  through the `command` runner and grades it with `exit_code` and `regex` graders. The checks
  cover page structure and front matter, every internal link and reading-order entry resolving,
  no placeholder text, no private identifiers or em dashes, every slide carrying an id and
  speaker notes, and every outside source on the loop pages listed as verified.
- The loop visualization is checked end to end, never by reading its source. The `walk`, `shapes`
  and `numbers` cases run `scripts/app_check.py`, which serves the built app in
  `loop-visualization/app/` over local HTTP and drives it in headless Chromium through Playwright
  at 1920x1080 and 1280x720, by clicking Next at one size and pressing the right arrow at the
  other. `walk` checks that every move follows a drawn arrow, that Back, Restart, Home, End and a
  step address land where they say and show what the forward walk showed on that step, and that
  the page logs no error; it saves a screenshot of
  every step. `shapes` checks that the nodes and arrowheads render at one size, that labels fit
  their boxes, and that nothing runs off screen, is cut off or is too small to read. `numbers`
  recomputes every call, tally, log row, budget count and ratchet verdict from the cases and the
  rule shown on screen, and checks that the walk keeps a round, reverts one and ends at the human
  checkpoint. Each case also checks that what it reads is visible: displayed, on screen, painted,
  not covered, and with a contrast of at least 4.5:1 for text and 3:1 for shapes after opacity is
  composited (a disabled button is exempt, as in WCAG), so a part hidden or faded by a style fails
  as it would for a person. Their adversarial trees are real builds of the app with one defect each, made by
  `scripts/build_app_variants.py`, which patches a copy of `viz/loop/` and rebuilds it; a change
  to the app reruns that script in the same change.
- Model judges are advisory. A later suite may grade teaching quality with a model judge
  through a spending runner; it carries `[budget]` with a `hard_limit_usd`, a `limit_source` of
  the form `decision:<ref>` and a `[budget.pricing."<model>"]` table, and stays non-blocking
  until a calibration under `judges.policy_ref` allows otherwise.
- Trial-visible material avoids the `[admission].vocabulary` words. The check script, its
  subcommands, argv and environment names use neutral words, and the engine names trial
  directories `w-<8 hex>` itself.

A change to the site is kept when its candidate round has no regression against the baseline
round of the same suite, by `eval-ratchet compare`.

Each case's summary states every rule its check enforces, and each case blocks on its exit code
and summary line. The measures case is advisory: its quality graders never block, and its
blocking graders only assert that the report ran on a deck and pages with content. The sources
case blocks, because no citation on the loop pages is unverified. It covers sections 20 to 24
and the loop engineering talk, and a URL counts as verified only in a table row of the verified
source list, outside HTML comments.

A case is admitted only by `eval-ratchet admit` with a task-validity review from a model family
other than the one that wrote it, and `run` refuses a case that is not admitted. All cases
are admitted. A workspace overlay in a null or adversarial tree changes only the defect it
names, rebuilt from the current file when the site content it overlays changes.

The trial clone carries `scripts/site_check.py` and `scripts/app_check.py`. `protected_paths`
stops a fix diff from changing either, and the engine's pre-trial reach check aborts a round whose sandbox could write it.
The engine grades from the clone's own copy, though, and its contract names the gap: a command
trial runs only the case's own argv, so its grade stands, but an agent trial could rewrite its
copy before grading. Every suite here uses the command runner. If a suite ever grades agent
trials with this script, a keep from it counts as unverified, advisory only, until the engine
grades from a trusted copy. The `site/checker` case stays as a second guard: it prints the
SHA-256 digest of each script and blocks unless each matches the digest written in its case file, which
the seal keeps out of the clone. A deliberate change to a script updates its digest in the
same change, where review sees it, and a test fails when the two differ. Every case runs the
script with `python3 -I`, so a module placed beside it cannot replace a standard library import.

The check script is not in the case set, so it was landed on the baseline commit before the first
round as a bootstrap step: the first round's baseline is
`b6af233b32f256126e99f705d124596a641fa2e0`, the commit that added `scripts/site_check.py`. Every
later change to the script follows the digest rule of the `site/checker` case.
`scripts/app_check.py` landed in the same change as its three cases, so in that change's round the
baseline fails them for want of the script and the candidate passes them, which `compare` reads as
no regression. The `steps` case, which only read the visualization's step data, was retired in
that change.

The measures case blocks on its summary line only as a stopgap, because the engine at this pin
requires a blocking grader in every case. Advisory-only suites come in a later engine release.

## Why

The engine already implements the contract this loop needs: cases with graders, sealed
single-commit clones, hash-chained records, a keep-or-revert comparison and a budget ledger. A
site-local engine would duplicate it and need a rewrite later. Running the real engine now means
the only site-specific code is the check script, which stays valid when the engine changes,
because the case format and the command runner protocol are versioned.

## Rejected

A temporary engine written in this repository, shaped to the same contract. It would have let
the loop start before the engine's first release, but the engine's command runner and CLI are
already on its main branch, so the temporary engine would only add code to delete.

## The v0.2.0 upgrade

The pin moved from commit `deca915cd7253a12a25dda0d87194cf4d82245c2` to the `v0.2.0` tag, which
adds record integrity:

- The engine signs every record with an Ed25519 key. Records written by the earlier pin are
  unsigned and no longer verify, so every suite's baseline was rebuilt after the move.
- `eval-ratchet verify <run id>` refuses an unsigned record. `eval-ratchet verify --rerun
  <comparison id>` re-runs both arms of a comparison from their pinned commits, which is how a
  kept change is re-checked later.
- The command runner runs each trial under bubblewrap, so a machine that runs the loop needs
  unprivileged user namespaces. The sandbox mounts the system directories and the directory of
  each executable the case names, so the `python3` found first on `PATH` must keep its standard
  library under the system directories. An interpreter installed elsewhere, such as one managed
  by uv, starts without its library and fails every case.
- `fix brief`, `fix check`, `fix verdict`, `fix reach` and `fix gate` drive a repair round. `fix
  gate` ships a diff only after a verifier from another model family has passed that exact diff,
  which matches the cross-family review the site already uses.
- `compare` exit code 3 also means a fix-gate hold, and exit code 2 also covers reach, diff and
  signature failures. `scripts/site-ratchet.sh` already treats 2 as the most severe outcome and 3
  as a hold, so its exit handling needed no change.

## The v0.2.1 upgrade

The pin moved from the `v0.2.0` tag to the `v0.2.1` tag. Its sandbox mounts an interpreter's whole
install when the directory above the interpreter's `bin` is a real Python prefix, one that holds
the standard library or a virtual environment's `pyvenv.cfg`. So a uv-managed `python3` first on
`PATH` now runs every case, and the system interpreter no longer has to come first. A wrapper
script in a home-level `bin` directory still fails, because the sandbox does not mount that
directory's parent.

The move needed no change to a case or a baseline:

- Every case was admitted again under the new tag with a uv-managed `python3` first on `PATH`.
  The reference passed, the null tree failed and each adversarial tree failed on the same
  graders as before.
- Records written under `v0.2.0` still verify.
- The release does not carry over model-judged rounds or judge calibrations, and the site has
  neither.

## The v0.2.2 upgrade

The pin moved from the `v0.2.1` tag to the `v0.2.2` tag. A `python3` first on `PATH` that is a
wrapper script now stops the round with exit 2 before any trial runs, and the message names the
script and three fixes, instead of a case failing later with a bare error. Config load now refuses
a glob, the repository root or an escaping symlink in `protected_paths`. The site lists three
plain paths there, so nothing changed for it.

The move needed no change to a case or a baseline:

- Every case was admitted again under the new tag with a uv-managed `python3` first on `PATH`.
  Only the `validated_at` stamps changed.
- All four suites pass, and each run's record chain verifies.
- Records written under `v0.2.1` still verify.

## Running the app cases

The `walk`, `shapes` and `numbers` cases need Playwright for Python and its headless Chromium on
the machine that runs the loop, installed with uv:
`uv tool install playwright==1.66.0`, then `playwright install chromium-headless-shell`. The
cases run `python3`, so the Playwright tool's interpreter has to come first on `PATH`, and they
pass `PLAYWRIGHT_BROWSERS_PATH` through, because a trial's `HOME` is its own directory.
`scripts/site-ratchet.sh` sets both. `[runners.command] timeout_s` is 900: a walk with a
screenshot of every step takes about a minute, and the browser suite needs the rest.

## The v0.3.0 rename

The engine was renamed to eval-ratchet in `v0.3.0`, and the pin moved from the `v0.2.2` tag to the
`v0.3.0` tag. The repository is `sergeiwallace/eval-ratchet`, the CLI and the package are
`eval-ratchet`, and the config file is `eval-ratchet.toml`. Records go to
`~/.local/state/eval-ratchet/ai-harness-engineering`. Cases and their fixtures changed only where
they name the engine or this record's path, and no check changed. A round's
comparability key names the engine version, so the baseline arm runs again under `v0.3.0`.
Records written under `v0.2.2` still verify.
