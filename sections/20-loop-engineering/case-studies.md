---
title: "Case studies"
parent: "Loop engineering and eval-driven loops"
nav_order: 8
last_updated: "2026-12-09"
---

{% include page_nav.html %}

# Case studies

Part of [Loop engineering and eval-driven loops]({{ '/sections/20-loop-engineering/' | relative_url }}).

Three eval-driven loops from my own work, described in general terms. The first generates regulated documents that must match or exceed documents written by human experts. The second is this wiki, its talk slides and an interactive visualization, improved by a loop whose first graders are deterministic. The third is an open-source engine for running such loops, evalratchet. Each case names its case set, graders, keep rule and human checkpoints, using the parts from [Anatomy of an eval-driven loop]({{ '/sections/20-loop-engineering/anatomy-of-an-eval-loop.html' | relative_url }}).

## Contents
{: .no_toc .text-delta }

1. TOC
{:toc}

## Case 1: regulated document generation

### The task

A team in a regulated industry produces large document packages for regulatory submission. Subject-matter experts have written these by hand for years. The project generates drafts with an agent pipeline, and the drafts must match or exceed the quality of the historical documents.

The historical documents make an eval possible. Each one comes with the source material its authors worked from, so a case is: these inputs, and the document experts produced from them.

### The loop, as designed

The table describes the loop's design. It reports no results.

| Part | In this project |
|---|---|
| Generator | the drafting pipeline: an agent that reads the source material, follows a document template and writes each section |
| Case set | historical documents paired with their inputs, split into development and held-out sets by source project, so no project appears in both |
| Deterministic graders | every required section is present and in template order; every number in the text traces to a value in a source table; cross-references resolve; required terms use the controlled vocabulary |
| Model judge, advisory | a pairwise comparison of a generated section against the expert-written one, asked one question at a time ("which states the main finding more completely?"), run in both orders, from a model family other than the generator's |
| Keep rule | a change to the pipeline is kept if no section type gets worse on the deterministic graders and the judge's win-or-tie rate against the expert documents does not fall |
| Human checkpoints | experts label a sample of judge verdicts to calibrate the judge; experts review drafts before any use; the team approves changes to the template or case set |

### What this case teaches

- A historical corpus written by experts is a case set that already exists. The work is pairing each document with its inputs and splitting by the unit that could leak, here the source project.
- "Match or exceed" needs a comparison, not an absolute score. A pairwise judge against the expert document answers it, once its verdicts agree with expert labels.
- Traceability is the strongest grader. A number that cannot be traced to a source table fails, whatever a judge thinks of the prose.
- Expert time is the scarcest input. Spending it on calibration labels and reviews of drafts the graders passed gets more from each hour than reading drafts that have already failed a check.

## Case 2: this wiki, its slides and a visualization

### The task

This site, a [slide deck for a talk on loop engineering]({{ '/talk/loop-engineering/' | relative_url }}), and an [interactive visualization of a loop]({{ '/loop-visualization/app/' | relative_url }}) running step by step. All three are improved over several days, with a daily review by the author.

### The loop, as it is being set up

Some of these graders run today, such as the link and private-content checks. The deck and visualization checks are being added with those artifacts.

| Part | In this project |
|---|---|
| Generator | agent sessions that write and revise pages, slides and the visualization |
| Case set | the pages and slides themselves, plus a list of things a reader must be able to do after reading, such as "explain why a per-case ratchet refuses a change that raised the average" |
| Deterministic graders | every internal link and navigation entry resolves to a file; front matter parses; each SVG parses; a scan for known patterns of private names, paths and tracking ids; no banned style patterns such as em dashes; every outside URL on the new pages appears in the verified-source list; the code-comment ratchet passes; the deck builds and no slide overflows |
| Model judges, advisory | one question per check, such as "does each section define its terms before using them?", from a model family other than the writer's |
| Keep rule | a revision is kept if no deterministic grader regresses and the judge checks do not get worse |
| Human checkpoints | the author reviews the rendered site, deck and visualization daily, and steers what to change next |

A scan finds only the patterns it was written for. It cannot prove that no private detail or borrowed idea slipped through, so the author's review remains the real check for both.

### What this case teaches

- Deterministic graders for prose exist and are cheap: a script can find broken links, unlisted source URLs, banned phrases and known patterns of private details.
- The judge questions come from the writing standard, one rule per question, so a failure names the rule.
- The author's review catches what no grader was written for, such as a page that is accurate and aimed at the wrong reader. Each such finding becomes a new check where it can.

The section you are reading was written under these graders: its links, navigation entries and private-content scan were checked by script before it was committed.

## Case 3: evalratchet, an eval-loop engine

### The task

[evalratchet](https://github.com/sergeiwallace/evalratchet) is an open-source Python package, in early development, that checks changes to a coding-agent harness the way a test suite checks code. It runs a fixed set of recorded agent tasks several times, compares each task with the last kept run, and keeps a change only if no reliable task got worse.

### How it maps to the anatomy

| Part | In evalratchet |
|---|---|
| Configuration | one TOML file per repository naming the suites, runners, budget and sealing tier, read at every command |
| Case set | one folder per case with a `case.toml`; suites are marked regression or capability, development or sealed |
| Runners | a plain subprocess for deterministic cases, a headless coding-agent CLI, Claude Code's plugin eval runner, or Inspect AI |
| Graders | deterministic graders first; a model judge is advisory unless a recorded policy says otherwise |
| Ratchet | `compare` returns keep, hold for confirmation, or revert, case by case; a hold runs more trials to settle a reliable case that failed |
| Comparability | a key built from the model, effort, harness version and other settings; runs with different keys are not compared |
| Reliability | each case's report states the one-sided 95 percent bound on its failure rate that its pass count supports |
| Budget | a cost is reserved before any paid model call, and a round that would exceed the hard limit is refused |
| Record | append-only, hash-chained records, so a later edit to an earlier line breaks the chain and `verify` reports it |
| Sealing | trials run in a fresh clone, and agent trials in a sandbox, so the agent cannot read the cases' expected results or other trials |
| Integrations | a CLI, an MCP server, a Claude Code plugin and OpenTelemetry export |

### Negative controls and ablations

The design reserves a negative-control suite and per-clause ablation results in its record format; at the time of writing they are named in the contract and not yet built. The plugin runner already runs each case with and without the plugin, which is the simplest ablation: it shows whether the plugin helped at all.

### What this case teaches

- An engine is mostly refusals. It refuses to compare unlike runs or to spend past a budget. It refuses to keep a change that broke a reliable case, or a record whose chain is broken.
- The trial tools already exist. The engine adds the gate around them, and builds on them rather than replacing them.

## Pitfalls across the three

- A case set built from the easy examples. In each case the cases come from real documents, real reader tasks or real agent failures.
- A model judge promoted to a gate before it was calibrated. All three keep judges advisory until their agreement with a person is measured.
- A loop the person stops looking at. Each case has a fixed review point, not only a final one.

## Sources

- The engine's design, contract and status: Sergei Wallace and contributors, [evalratchet: eval-driven hill climbing for coding-agent harnesses](https://github.com/sergeiwallace/evalratchet), its README and `docs/contracts.md`. Verified 2026-12-09.
- Inspect AI: UK AI Security Institute and Meridian Labs, [Inspect](https://inspect.aisi.org.uk/). Verified 2026-12-09.
- Claude Code's plugin eval runner with a no-plugin baseline: Anthropic, [Test plugins with evals](https://code.claude.com/docs/en/plugin-evals). Verified 2026-12-09.
- Cases 1 and 2 describe the author's own projects in general terms.

{% include page_nav.html %}
