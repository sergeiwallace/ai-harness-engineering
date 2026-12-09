# 0007. Site quality loop on evalratchet

Governs `evalratchet.toml`, the `evals/` case directory and the check script the cases run.

## Decision

The site's pages, the loop talk's slide deck and the loop visualization are checked by a quality loop
that runs on [evalratchet](https://github.com/sergeiwallace/evalratchet), the open-source
eval-loop engine, pinned to commit `deca915cd7253a12a25dda0d87194cf4d82245c2` on its main branch
and installed with uv from git
(`uv tool install "evalratchet @ git+https://github.com/sergeiwallace/evalratchet@deca915cd7253a12a25dda0d87194cf4d82245c2"`),
since no package index carries it yet. That commit is the first with `evalratchet compare`,
which the keep rule below needs; the `v0.1.0` tag predates it. The pin moves to the `v0.2.0` tag
once it exists. The site does not carry an engine of its own.

The loop has these parts:

- `evalratchet.toml` at the repository root, contract version 1. `cases_dir` is `evals` and
  `records_dir` resolves outside the repository. `seal.exclude_paths` removes `evals` from every
  trial clone.
- Suites under `evals/<suite>/<case_id>/case.toml`, each case with `workspace = { repo = "@self",
  commit = "@candidate" }`, so a round grades one commit of this repository and `--commit` is the
  candidate dimension when two commits are compared.
- Deterministic graders first. Each case runs one subcommand of a check script in `scripts/`
  through the `command` runner and grades it with `exit_code` and `regex` graders. The checks
  cover page structure and front matter, every internal link and reading-order entry resolving,
  no placeholder text, no private identifiers or em dashes, every slide carrying an id and
  speaker notes, every outside source on the loop pages listed as verified, and every step of the
  visualization's scenario carrying an id, a phase, a caption, happens text and a state.
- Model judges are advisory. A later suite may grade teaching quality with a model judge
  through a spending runner; it carries `[budget]` with a `hard_limit_usd`, a `limit_source` of
  the form `decision:<ref>` and a `[budget.pricing."<model>"]` table, and stays non-blocking
  until a calibration under `judges.policy_ref` allows otherwise.
- Trial-visible material avoids the `[admission].vocabulary` words. The check script, its
  subcommands, argv and environment names use neutral words, and the engine names trial
  directories `w-<8 hex>` itself.

A change to the site is kept when its candidate round has no regression against the baseline
round of the same suite, by `evalratchet compare`.

Each case's summary states every rule its check enforces, and each case blocks on its exit code
and summary line. The measures case is advisory: its quality graders never block, and its
blocking graders only assert that the report ran on a deck and pages with content. The sources
case blocks, because no citation on the loop pages is unverified. It covers sections 20 and 21
and the loop engineering talk. Sections 22 and 23 have verified citations in the ledger but are not
yet in the check, which narrows the rule that every outside source is cited; a later change
extends it.

A case is admitted only by `evalratchet admit` with a task-validity review from a model family
other than the one that wrote it, and `run` refuses a case that is not admitted. The site/checker
and measures cases are admitted. The other six are not yet: their third review asked for fixes,
and they stay unadmitted until a review rates them valid, so the site, deck and sources suites do
not run until then.

Until the pin moves, the trial clone carries `scripts/site_check.py`, so a change under review
could rewrite it to print passing summaries. The interim measure is the `site/checker` case: it
prints the script's SHA-256 digest and blocks unless it matches the digest written in its case
file, which the seal keeps out of the clone. A deliberate change to the script updates that
digest in the same change, where review sees it, and a test fails when the two differ. Every case
runs the script with `python3 -I`, so a module placed beside it cannot replace a standard library
import. The `protected_paths` setting below replaces this measure after the upgrade.

The check script is not in the case set, so it was landed on the baseline commit before the first
round as a bootstrap step: the first round's baseline is
`b6af233b32f256126e99f705d124596a641fa2e0`, the commit that added `scripts/site_check.py`. Every
later change to the script follows the digest rule of the `site/checker` case.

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

## Upgrade path

The pin stays at `deca915cd7253a12a25dda0d87194cf4d82245c2` until the engine tags `v0.2.0`.
Later commits on the engine's main branch add record integrity, which changes what an upgrade
has to do:

- The engine signs every record with an Ed25519 key. Records written by the pinned commit are
  unsigned, so they no longer verify, and every suite's baseline is rebuilt after the pin moves.
- `evalratchet verify <run id>` refuses an unsigned record. `evalratchet verify --rerun
  <comparison id>` re-runs both arms of a comparison from their pinned commits, which is how a
  kept change is re-checked later.
- The command and inspect runners run each trial under bubblewrap. A host that cannot create a
  user namespace refuses the round, so a machine that runs the loop needs unprivileged user
  namespaces.
- The config gains `[runners.command]` `ro_paths` and `rw_paths`, and `[integrity]`
  `protected_paths`. The `@self` and `@candidate` workspaces need their writable paths declared.
  The checks only read the clone, so `rw_paths` stays minimal, and `protected_paths` covers
  `evals`, `evalratchet.toml` and `scripts/site_check.py`, the files a change under review must
  not alter.
- New `fix` verbs (`fix brief`, `fix check`, `fix verdict`, `fix reach` and `fix gate`) drive a
  repair round. `fix gate` ships a diff only after a verifier from another model family has
  passed that exact diff, which matches the cross-family review the site already uses.
- `compare` exit code 3 also means a fix-gate hold, and exit code 2 also covers reach, diff and
  signature failures. `scripts/site-ratchet.sh` already treats 2 as the most severe outcome and 3
  as a hold, so its exit handling needs no change.

The upgrade is one change: move the pin here and in the README install line, add the new config
tables, re-run `evalratchet validate` and `evalratchet admit` on every case, then rebuild the
baselines with `scripts/site-ratchet.sh`.
