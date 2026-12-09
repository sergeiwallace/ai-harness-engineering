# 0007. Site quality loop on evalratchet

Governs `evalratchet.toml`, the `evals/` case directory and the check script the cases run.

## Decision

The site's pages, both slide decks and the loop visualization are checked by a quality loop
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
  speaker notes, every outside source cited, and the visualization's step data matching its
  captions.
- Model judges are advisory. A later suite may grade teaching quality with a model judge
  through a spending runner; it carries `[budget]` with a `hard_limit_usd`, a `limit_source` of
  the form `decision:<ref>` and a `[budget.pricing."<model>"]` table, and stays non-blocking
  until a calibration under `judges.policy_ref` allows otherwise.
- Trial-visible material avoids the `[admission].vocabulary` words. The check script, its
  subcommands, argv and environment names use neutral words, and the engine names trial
  directories `w-<8 hex>` itself.

A change to the site is kept when its candidate round has no regression against the baseline
round of the same suite, by `evalratchet compare`.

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
