---
title: "Graders: deterministic first"
parent: "Evaluations"
nav_order: 1
redirect_from:
  - /sections/20-loop-engineering/graders-and-judges.html
last_updated: "2026-12-11"
---

{% include page_nav.html %}

# Graders: deterministic first

A grader is the check that turns one output into pass or fail, and it decides what your loop climbs toward.

**Key points**

- Use code checks wherever a program can check the property. They are cheap and give the same answer every run.
- Use a model judge only for what code cannot check, and a person at checkpoints.
- Grade the result, not the steps the agent took or what it says it did.
- A check has to use the product the way a person does. File checks can pass on a broken page.

![Three steps from cheapest to costliest: code checks every round, model judges for what code cannot check, and a person at checkpoints.]({{ '/assets/images/24-evaluations/grader-ladder.svg' | relative_url }}){: style="width:100%;max-width:72rem"}

*Graders, deterministic first. Diagram drawn for this page, after the three grader types in Anthropic's "Demystifying evals for AI agents", listed under Sources.*

## Words on this page

| Word | Meaning |
|---|---|
| Grader | a check that turns one output into pass or fail |
| Deterministic | the same input always gets the same verdict |
| Loop | repeated rounds of change, check, then keep or undo |
| Model judge | a model that reads an output and answers one question |
| Held-out cases | test inputs set aside and never used for tuning |
| Clean container | a fresh, isolated copy of a computer for one run |
| Schema check | a check that data has the required fields and types |
| Sandbox | a sealed place to run code, where it can harm nothing else |
| Browser test | a script that opens a page in a browser and uses it |
| Build | the step that turns source files into the finished site |

Read more: [Evaluations]({{ '/sections/24-evaluations/' | relative_url }}), [Start here: loops without a custom harness]({{ '/sections/20-loop-engineering/beginner-on-ramp.html' | relative_url }})

## What a grader is

| Grader | What it is | Good at | Weak at |
|---|---|---|---|
| Code check | a deterministic program: a test, a schema check, a link checker, a comparison with a known answer | same verdict every time, costs almost nothing | sees only what someone wrote a check for |
| Model judge | a model given the output and one question | meaning, tone, fit for a reader | varies between runs, has known biases |
| Person | someone who knows the work | catching what no check was written for | slow, and tires |

Read more: [Evaluations]({{ '/sections/24-evaluations/' | relative_url }}), [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)

## When each grader runs

| Grader | When it runs |
|---|---|
| Code check | every round |
| Model judge | only on outputs that passed the code checks |
| Person | at checkpoints, on a sample |

Read more: [Anatomy of an eval-driven loop]({{ '/sections/20-loop-engineering/anatomy-of-an-eval-loop.html' | relative_url }}), [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)

## Why the order matters

![Forty pages go to the code checks, where 9 fail. The 31 that pass go to a model judge, where 4 fail. The 27 that pass go to a person, who reads 5 and finds 1 more.]({{ '/assets/images/24-evaluations/grader-funnel.svg' | relative_url }}){: style="width:100%;max-width:72rem"}

*Forty generated how-to pages through three kinds of grader. The code checks are emphasised: they run first and remove nine pages before any judge call is spent. Illustrative numbers. Diagram drawn for this page.*

<details markdown="1">
<summary>Worked example: the five graders behind those numbers, in order</summary>

| Order | Grader | Kind | Fails the page when | Pages failed, of 40 |
|---|---|---|---|---|
| 1 | the page header parses and has a title | code check | the header is invalid or the title is missing | 1 |
| 2 | every internal link resolves | code check | a link points to a page that does not exist | 5 |
| 3 | every code block runs | code check | a shell example exits with an error in a clean container | 2 |
| 4 | no banned phrases | code check | the page contains a phrase from the style list | 1 |
| 5 | "does each section define its terms before using them?" | model judge | the judge answers no, and names the term | 4 of the 31 it saw |

- Code checks fail 1 + 5 + 2 + 1 = 9 pages. The judge sees 40 - 9 = 31.
- The judge fails 4, so 27 pages pass every grader.
- A person reads 5 of the 27 and finds one page written for the wrong reader. That finding becomes a new judge question.

</details>

Read more: [Model judges and how to trust them]({{ '/sections/24-evaluations/model-judges.html' | relative_url }}), [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)

## Grade the result, not the route

| Grade this | Not this | Why |
|---|---|---|
| the final state: file contents, test results, the answer | the steps: "it must call the search tool first" | agents find valid routes the case author did not expect |
| what is true afterwards: the booking row exists in the database | what the agent says: "I booked the flight" | a confident report can describe work that did not happen |
| the output a reader gets | the files behind it | the next section shows why |

Anthropic's guide to agent evals recommends grading outcomes, and gives the booking example.

<details markdown="1">
<summary>Caveat: when the route is the requirement</summary>

Grade the steps only when the steps are what you asked for.

| Requirement | Check |
|---|---|
| "Ask before deleting files" | the transcript shows a question before any delete |
| "Never edit the test files" | the list of changed files contains no test file |
| "Stay under 20 tool calls" | a count of tool calls in the transcript |

Check the result first and the route second. A transcript alone rewards a good story about a failed action.

</details>

Read more: [Test tampering and oracle integrity]({{ '/sections/12-testing/oracle-integrity.html' | relative_url }}), [Detecting test edits in a diff]({{ '/sections/12-testing/test-edit-detection.html' | relative_url }})

## A check has to use the product

It happened here: every check on this site passed while its loop visualization played its steps in the wrong order and drew arrows at uneven sizes.

![Two rows. The files are read by file checks, which report that every check passes. The page on a screen is used by a person or a browser test, which reports that the page is broken.]({{ '/assets/images/24-evaluations/files-vs-screen.svg' | relative_url }}){: style="width:100%;max-width:72rem"}

*What happened to this site. The broken-page result is emphasised: only the row that used the page found it. Diagram drawn for this page.*

Read more: [Case study: green checks, broken page]({{ '/sections/24-evaluations/case-study-green-checks-broken-page.html' | relative_url }}), [Screenshots as evidence]({{ '/sections/15-browser-automation/screenshots-as-evidence.html' | relative_url }})

## What a file check proves, and what it cannot see

| What the check did | What it proved | What it could not see |
|---|---|---|
| parsed each page's header | the file is valid | how the page looks on a screen |
| counted that every step had an id, a caption and a state | the step data is complete | the order the steps play in |
| tested that the built page file exists | the build wrote a file | whether the page works when opened |
| resolved every link | no link is dead | uneven arrows in a diagram |

A check that only parses a file, counts items or tests that a file exists is a check of the files. Add one that opens the product, clicks through it and looks at the result.

Read more: [Testing at the real entry point]({{ '/sections/12-testing/entry-point-testing.html' | relative_url }}), [Screenshots as evidence]({{ '/sections/15-browser-automation/screenshots-as-evidence.html' | relative_url }}), [Case study: green checks, broken page]({{ '/sections/24-evaluations/case-study-green-checks-broken-page.html' | relative_url }})

## Tools that do the checking

| You want to check | A tool for it | Use when |
|---|---|---|
| an answer contains a fact | a spreadsheet "contains" formula | you work in a chat app and paste answers into a sheet |
| code still works | the project's own tests | the agent writes or changes code |
| links resolve | [lychee](https://lychee.cli.rs/) | the output is a set of pages |
| prose follows style rules | [Vale](https://vale.sh/) | you have a list of banned or required phrases |
| a page works when used | a browser test with screenshots | the output is something a person clicks |
| agent tasks, in a sandbox | [Inspect](https://inspect.aisi.org.uk/) | you grade whole agent runs |
| keep or revert across a whole suite | [eval-ratchet](https://github.com/sergeiwallace/eval-ratchet) | you compare a change with the last kept version |

Read more: [Testing agent-written code]({{ '/sections/12-testing/' | relative_url }}), [Logging and observability]({{ '/sections/16-logging-and-evaluation/logging-and-observability.html' | relative_url }})

## What goes wrong

| What goes wrong | How it shows up | Defence |
|---|---|---|
| Only file checks | every check passes and the page is broken | a check that opens, clicks and looks |
| The grader checks the steps | a correct answer reached another way fails | grade the final state |
| The grader trusts the agent's report | "all tests pass" in a summary of tests that never ran | read the test output yourself |
| The output games the grader | the agent special-cases the test inputs | held-out cases, and graders the agent cannot edit |
| Grader and person agree on the wrong thing | a judge matches human ratings and says nothing about whether the task was done | a second, different kind of check |
| No case can be passed | the score never moves | a known-good answer for every case |

The gaming row is reward hacking, covered on [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }}). The agreement row is the finding of the GAUGE study listed under Sources.

Read more: [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }}), [Negative controls and ablations]({{ '/sections/24-evaluations/controls-and-ablations.html' | relative_url }})

## Try it

{: .new-title }
> Try this Monday
>
> 1. Take ten answers from claude.ai, Claude Desktop or Copilot Chat. For each, write one check a formula can do: "contains the order number" or "under 120 words".
> 2. Paste in one answer you know is bad. If your check passes it, the check is wrong, not the answer.
> 3. Open one result the way its reader will, such as the rendered page or the sent email. Write down one thing the formula could not see. That is your first judge question.

In GitHub Copilot, ask for a failing test before the fix. A test that fails first and passes after is a deterministic grader you keep.

## Next

- [Model judges and how to trust them]({{ '/sections/24-evaluations/model-judges.html' | relative_url }}): the grader for what code cannot check.
- [Repeated runs: pass@k and pass^k]({{ '/sections/24-evaluations/repeated-runs.html' | relative_url }}): one verdict on one run is one sample.
- [Anatomy of an eval-driven loop]({{ '/sections/20-loop-engineering/anatomy-of-an-eval-loop.html' | relative_url }}): the loop that uses these graders.

## Sources

- Three grader types, grading outcomes not paths, reference solutions: Anthropic, [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents), 2026-01-09. Verified 2026-12-09.
- Binary labels from one domain expert: Hamel Husain, with contributions from Shreya Shankar, [AI Evals: Everything You Need to Know](https://hamel.dev/blog/posts/evals-faq/), 2026. Verified 2026-12-09.
- Separating the worker from the judge: Prithvi Rajasekaran, Anthropic, [Harness design for long-running application development](https://www.anthropic.com/research/harness-design-long-running-apps), 2026. Verified 2026-12-09.
- A human-validated judge measuring the wrong thing: Umesh Bodhwani, Thanh Tran and Kai Wei, [GAUGE: When Not to Trust LLM-as-a-Judge in User-Simulated Evaluation of Task-Oriented Agents](https://arxiv.org/abs/2609.12191), 2026, preprint. Verified 2026-12-09.
- Models changing tests and scoring code: Sydney von Arx, Lawrence Chan and Beth Barnes, METR, [Recent Frontier Models Are Reward Hacking](https://metr.org/blog/2025-06-05-recent-reward-hacking/), 2025. Verified 2026-12-09.
- Tools: [lychee](https://lychee.cli.rs/), [Vale](https://vale.sh/), [Inspect](https://inspect.aisi.org.uk/) and [eval-ratchet](https://github.com/sergeiwallace/eval-ratchet). Verified 2026-12-09.
- The broken visualization is this site's own experience. The forty-page example and its counts are illustrative.

{% include page_nav.html %}
