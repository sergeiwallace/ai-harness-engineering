---
title: "Case studies"
parent: "Loop Engineering"
nav_order: 8
last_updated: "2026-12-11"
---

{% include page_nav.html %}

# Case studies

Real eval-driven loops, published and my own, including one where every check passed and the page was still broken.

**Key points**

- Every case has the same parts: cases, a check, a keep rule and a person's review.
- Published loops report measured gains, and each names what a person still decides.
- This site's own checks passed while its loop visualization was broken.
- The checks read files. Nobody used the page in a browser.
- The fix is a check that uses the page, and a person who looks.

![Three boxes side by side, one per case. Regulated documents: past expert documents as the case set, every number traced to a source. This site and talk: file checks passed a broken page, a person found it, and pages are now opened in a browser and the screenshots reviewed. eval-ratchet: an open-source engine for the keep-or-revert gate.]({{ '/assets/images/20-loop-engineering/case-studies.svg' | relative_url }}){: style="width:100%;max-width:56rem"}

*Three of my own cases. The middle box is the failure told in the two "This site" sections below. Diagram drawn for this site.*

## Words on this page

| Word | Meaning |
|---|---|
| Eval | a repeatable test that scores an output |
| Grader | a check that turns an output into pass or fail |
| Model judge | a second model asked one question about an answer |
| Keep rule | the rule that decides whether a change stays |
| Ratchet | a keep rule that never lets the score go down |
| Harness | everything around the model: instructions, tools, checks and settings |
| Benchmark | a shared public test set, such as Terminal Bench 2.0 |
| Headless browser | a browser run by a script, with no window |
| Hash-chained record | a log where each line seals the one before it |
| Pull request | a proposed change to shared files, waiting for review |

Read more: [The ratchet]({{ '/sections/20-loop-engineering/the-ratchet.html' | relative_url }}) · [Benchmarks]({{ '/sections/24-evaluations/benchmarks.html' | relative_url }})

## The cases at a glance

| Case | What the loop improves | The check | Who decides |
|---|---|---|---|
| autoresearch | one training file | one metric, after a run of exactly 5 minutes | the loop keeps or discards; a person edits the instructions |
| Tax agents | an agent that prepares tax returns | the agent's fields against the filed return | engineers review each proposed fix |
| This site | pages, slides and a visualization | file checks, and now the page in a browser | the author, reading the rendered site |
| Regulated docs | a drafting pipeline | traceable numbers, required sections, a comparison with expert documents | subject experts |
| eval-ratchet | a coding-agent harness | recorded tasks, compared case by case | a keep, hold or revert verdict, then a person |
| My harness | its own rules and skills | an eval on fixed cases | a person promotes each change |

The first two are published by others. The other four are mine.

Read more: [Anatomy of an eval-driven loop]({{ '/sections/20-loop-engineering/anatomy-of-an-eval-loop.html' | relative_url }}) · [The improvement loop]({{ '/sections/17-building-a-harness/reflexivity-loop.html' | relative_url }})

## Why it matters: published loops with numbers

![Two horizontal bars on one scale from 0 to 100 percent. At launch, about a quarter of tax returns reached 75 percent correct fields. Six weeks later, 86 percent did.]({{ '/assets/images/20-loop-engineering/tax-agent-gain.svg' | relative_url }}){: style="width:100%;max-width:56rem"}

*The solid bar is six weeks later. Numbers from OpenAI, "Building self-improving tax agents with Codex", 2026-05-27. Chart drawn for this page.*

Read more: [Building self-improving tax agents with Codex](https://openai.com/index/building-self-improving-tax-agents-with-codex/) (OpenAI, 2026-05-27) · [Self-improving systems]({{ '/sections/20-loop-engineering/self-improving-systems.html' | relative_url }})

## Four published loops, one number each

| Loop | Measured result | Date |
|---|---|---|
| Tax agents, OpenAI | returns with 75 percent of fields correct rose from about a quarter to 86 percent in six weeks | 2026-05-27 |
| autoresearch, Karpathy | about 12 experiments an hour | no date shown |
| Deep Agents, LangChain | 52.8 to 66.5 percent on Terminal Bench 2.0 | 2026-02-17 |
| Error analysis, Husain | date handling went from 33 to 95 percent | 2025-03-24 |

<details markdown="1">
<summary>How each loop runs, and what a person still decides</summary>

| Loop | How it runs |
|---|---|
| Tax agents | reviewed errors become eval targets; an agent proposes a fix, reruns the suites and opens a pull request. 7,000 returns in one season |
| autoresearch | an agent edits one file, trains for exactly 5 minutes, then keeps or discards the change |
| Deep Agents | a team read traces, the recorded steps of each run, and changed the harness, with the model fixed |
| Error analysis | a team sorted its failures into groups before fixing anything |

- In the tax case, engineers keep ownership of architecture, product decisions and shipping.
- In autoresearch, three files split the roles: one is fixed, the agent edits one, and the person edits the instructions.

</details>

Read more: [autoresearch](https://github.com/karpathy/autoresearch) (Karpathy) · [Improving Deep Agents with harness engineering](https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering) (LangChain, 2026-02-17) · [A Field Guide to Rapidly Improving AI Products](https://hamel.dev/blog/posts/field-guide/) (Husain, 2025-03-24)

## This site: every check passed and the page was broken

What happened:

1. 2026-12-09: agents built an animated loop visualization for this talk. It merged the same day in pull request 5.
2. The pull request's notes listed 46 passing tests and 0 findings from the page, link, text and deck checks.
3. The pull request records no review by anyone.
4. 2026-12-11: a round of the site's quality loop ran. All four suites returned "keep".
5. The same day I opened the visualization to present from it. My recorded verdict: "The demo did not work: arrows were distorted and the steps ran out of order".

Read more: [Case study: green checks, broken page]({{ '/sections/24-evaluations/case-study-green-checks-broken-page.html' | relative_url }})

## This site: why the checks missed it

| Why the checks missed it | In the repository's own words |
|---|---|
| They read files | "The checks from 0007 read files. A broken visualization and thin pages passed all of them" |
| Nothing used the page | "no check used the site the way a presenter does and nothing scored whether a page teaches" |

Read more: [Graders]({{ '/sections/24-evaluations/graders.html' | relative_url }}) · [decision record 0009](https://github.com/sergeiwallace/ai-harness-engineering/blob/main/docs/adr/0009-page-quality-loop.md)

## This site: what changed

| Change | Status on 2026-12-11 |
|---|---|
| The visualization is out of the talk, in an appendix of work in progress, until it is ready | done |
| A page format for scrolling pages, with rules a check can score | done |
| My verdicts recorded as labels, with the model judge's scale anchored to them | done |
| A decision to drive every page in a headless browser: two screen sizes, every block opened, the next link followed, zoom to 250 percent | decided |
| The browser suite that does it | done; it runs in every gate |
| The talk pages rewritten to the format, this page among them | done; each further change is scored |

<details markdown="1">
<summary>Worked example: what the passing gate actually measured</summary>

| Check | Its result | What it looked at |
|---|---|---|
| Tests | 46 passed | code, through its test suite |
| Page, link, text and deck checks | 0 findings | files in the repository |
| `steps` case in the quality loop | pass | the 24 steps in the step data file |
| The picture a viewer sees | not checked | nothing |

Every number was true. None of them was about the thing the audience would look at.

</details>

Read more: [the page format](https://github.com/sergeiwallace/ai-harness-engineering/blob/main/docs/procedures/page-format.md)

## This site: the lesson

- The lesson is the one on [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }}): a passing check is evidence only about what it reads.
- A model judge of the same family as the page's writer stays advisory, so a person's look remains part of the gate.

Read more: [Model judges]({{ '/sections/24-evaluations/model-judges.html' | relative_url }})

## eval-ratchet: an engine that is mostly refusals

[eval-ratchet](https://github.com/sergeiwallace/eval-ratchet) is an open-source Python package, in early development, that checks changes to a coding-agent harness the way a test suite checks code.

| It refuses to | How |
|---|---|
| compare unlike runs | two runs that differ in more than the candidate are not compared |
| spend past a budget | a cost is reserved before any paid model call, and a round over the hard limit is refused |
| keep a change that broke a reliable case | `compare` returns keep, hold for confirmation, or revert, case by case |

<details markdown="1">
<summary>How eval-ratchet maps to the parts of a loop</summary>

| Part | In eval-ratchet |
|---|---|
| Case set | one folder per case; suites are marked regression or capability, development or sealed (kept where the agent cannot read them) |
| Graders | deterministic graders first; a model judge is advisory unless a recorded policy says otherwise |
| Ratchet | `compare` returns keep, hold for confirmation, or revert, case by case |
| Budget | a cost is reserved before any paid model call, and a round over the hard limit is refused |
| Record | append-only, hash-chained records, so a later edit to an earlier line breaks the chain |
| Sealing | trials run in a fresh clone, a new copy of the project's files, so the agent cannot read the cases' expected results |

</details>

Read more: [The ratchet]({{ '/sections/20-loop-engineering/the-ratchet.html' | relative_url }}) · [eval-ratchet](https://github.com/sergeiwallace/eval-ratchet) (its README)

## eval-ratchet: one real round on this site

With one trial per case, a pass supports only a weak claim: a failure rate of at most 0.95 at 95 percent confidence.

| Suite | Baseline | Candidate | Verdict |
|---|---|---|---|
| site | 4 of 5 cases pass | 5 of 5 cases pass | keep |
| deck | 1 of 1 | 1 of 1 | keep |
| sources | 1 of 1 | 1 of 1 | keep |
| measures | 1 of 1 | 1 of 1 | keep |

*One real round on this site, 2026-12-11. The full report is `docs/evalratchet/2026-12-11-round.md` in this site's repository.*

Read more: [Repeated runs]({{ '/sections/24-evaluations/repeated-runs.html' | relative_url }}) · [Evaluations]({{ '/sections/24-evaluations/' | relative_url }})

## Regulated documents: a case set that already existed

The table describes the loop's design and reports no results.

| Part | In this project |
|---|---|
| Task | drafts of large regulatory documents that must match or exceed the ones experts wrote by hand |
| Case set | historical documents paired with their inputs, split by source project so none appears in both sets |
| Deterministic graders | every required section present and in order; every number traced to a source table |
| Model judge, advisory | one question at a time, generated section against expert section, in both orders |
| Keep rule | no section type gets worse on the graders, and the judge's win-or-tie rate does not fall |
| Human checkpoints | experts label a sample of judge verdicts and review drafts before any use |

Read more: [Model judges]({{ '/sections/24-evaluations/model-judges.html' | relative_url }})

## Regulated documents: what carries over

- A corpus written by experts is a case set that already exists.
- Traceability is the strongest grader: a number with no source fails, whatever a judge thinks of the prose.

Read more: [Graders]({{ '/sections/24-evaluations/graders.html' | relative_url }})

## What goes wrong

| Break | Seen in | Instead |
|---|---|---|
| Checks that read files while people look at screens | this site's visualization | one check that uses the product the way its user does |
| A green gate taken as a review | pull request 5, merged with no review | a person or a second agent looks before the merge |
| A case set built from easy examples | a risk in every case here | cases from real documents, real reader tasks, real failures |
| A model judge made a gate before it was calibrated | a risk my cases guard against by design | keep it advisory until it agrees with a person's labels |
| A loop the person stops looking at | the two days before I opened the visualization | a fixed review time, with the real output open |

Read more: [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }}) · [Long-running autonomy with a person in the loop]({{ '/sections/20-loop-engineering/long-running-autonomy.html' | relative_url }})

## Try it

{: .new-title }
> Try this Monday
>
> 1. Pick one thing Claude or Copilot made for you last week that you passed along: a summary, a chart, a script.
> 2. Ask what you checked before you sent it. Then use it the way its reader would: open the file, click the link, run the numbers.
> 3. Write down the first thing that was wrong. That is your first case.

## Sources

- Tax agents: Aravind Srinivasan, Samay Shamdasani, Arthur Fernandes Araujo and John de Wasseige, OpenAI, [Building self-improving tax agents with Codex](https://openai.com/index/building-self-improving-tax-agents-with-codex/), 2026-05-27. Verified 2026-12-11.
- autoresearch: Andrej Karpathy, [autoresearch](https://github.com/karpathy/autoresearch), repository with no date shown. Verified 2026-12-11.
- Deep Agents: Vivek Trivedy, LangChain, [Improving Deep Agents with harness engineering](https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering), 2026-02-17. Verified 2026-12-11.
- Error analysis and the date-handling example: Hamel Husain, [A Field Guide to Rapidly Improving AI Products](https://hamel.dev/blog/posts/field-guide/), 2025-03-24. Verified 2026-12-11.
- The engine's design and status: Sergei Wallace and contributors, [eval-ratchet](https://github.com/sergeiwallace/eval-ratchet), its README. Verified 2026-12-09.
- This site's case: this repository's history, pull request 5, decision records 0007 and 0009, the recorded review verdicts and the 2026-12-11 round report.
- The regulated-documents case describes my own project in general terms.

{% include page_nav.html %}
