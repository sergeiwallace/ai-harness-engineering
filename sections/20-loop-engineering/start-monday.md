---
title: "How to start on Monday"
parent: "Loop Engineering"
nav_order: 9
last_updated: "2026-12-11"
---

{% include page_nav.html %}

# How to start on Monday

You can start an eval-driven loop this week with a chat app, about 30 real outputs and a spreadsheet.

**Key points**

- Start by reading real outputs and marking each one pass or fail.
- Sort the failures into a few named groups. A few groups cause most of the problems.
- Write a check only for a failure you have seen, and the cheapest kind first.
- Keep a change only if nothing that worked got worse.

![Six numbered steps: collect real tasks, write code checks first, plant one bad answer, run each task three or more times, keep a change only if nothing got worse, set a budget and a review time.]({{ '/assets/images/20-loop-engineering/start-monday.svg' | relative_url }}){: style="width:100%;max-width:56rem"}

*Six steps to a first eval-driven loop. Diagram drawn for this page.*

## Words on this page

| Word | Meaning |
|---|---|
| Eval-driven loop | a loop where a measured score decides which changes are kept |
| Case | one saved input, with what a good answer must contain |
| Check | the test that marks an answer pass or fail |
| Model judge | a second model asked one question about an answer |
| Keep rule | the rule that decides whether a change stays |
| Reliable case | a case that passes on every run |
| Coding agent | a model that edits files and runs commands, such as Claude Code |

Read more: [Loop Engineering]({{ '/sections/20-loop-engineering/' | relative_url }}) · [Evaluations]({{ '/sections/24-evaluations/' | relative_url }})

## What you need

| You need | In Claude Desktop, claude.ai or Copilot Chat | In a coding agent |
|---|---|---|
| Cases | 10 to 20 saved inputs, each with what a good answer must contain | the same, as files in a folder |
| A check | you, marking pass or fail against that list | a script, then a model judge only where code cannot check |
| A record | a spreadsheet: one row per case, one column per round | a results table the script writes |
| A keep rule | "nothing that passed before fails now" | the same rule, applied by the script |
| A review time | fifteen minutes, on a set day | the same, with real outputs open |

Read more: [Start here: loops without a custom harness]({{ '/sections/20-loop-engineering/beginner-on-ramp.html' | relative_url }}) · [Harness habits in a chat app]({{ '/sections/19-chat-and-desktop-clients/harness-habits-in-a-chat-app.html' | relative_url }})

## Why it matters: your own outputs show you what to fix

![One horizontal bar that stands for all of one team's problems. The first part, over 60 percent of the bar, is three named failure groups. The rest is every other issue.]({{ '/assets/images/20-loop-engineering/failure-groups.svg' | relative_url }}){: style="width:100%;max-width:56rem"}

*The orange part is three failure groups. From Hamel Husain, "A Field Guide to Rapidly Improving AI Products", 2025-03-24. Chart drawn for this page.*

Read more: [A Field Guide to Rapidly Improving AI Products](https://hamel.dev/blog/posts/field-guide/) (Husain, 2025-03-24) · [Case studies]({{ '/sections/20-loop-engineering/case-studies.html' | relative_url }})

## What practitioners advise, with the numbers

| Advice | Who says it | The number |
|---|---|---|
| Read outputs yourself before asking a model to | Husain and Shankar, 2026-09-18 | at least 30, from a pool of about 100 |
| Mark pass or fail, not a 1 to 5 score | Husain and Shankar | scales gave inconsistent labels |
| Sort failures into named groups | Husain, 2025-03-24 | three issues caused over 60 percent of problems in one case |
| Then fix the biggest group | Husain, 2025-03-24 | one team's date handling went from 33 to 95 percent |
| Let a subject expert own "good" | LangChain, 2026-12-04 | the expert need not be an engineer |

<details markdown="1">
<summary>Two more points from Husain and Shankar</summary>

- On where the time goes: "we've spent 60-80% of our development time on error analysis and evaluation".
- They also advise against writing a check for a failure nobody has seen yet.

</details>

Read more: [AI Evals: Everything You Need to Know](https://hamel.dev/blog/posts/evals-faq/) (Husain and Shankar, 2026-09-18) · [The Citizen Evaluator](https://www.langchain.com/blog/citizen-evaluator-developer) (LangChain, 2026-12-04)

## How it works: six steps

| Step | What you do | Done when |
|---|---|---|
| 1. Collect | gather 10 to 20 real tasks with known good outcomes | each has a short list of what a good answer contains |
| 2. Check | write code checks first; add a model judge only where code cannot check | every case gets a pass or a fail |
| 3. Plant | give the check one answer you know is bad | the check fails it |
| 4. Repeat | run each task three or more times, before and after a change | you know which cases pass every time |
| 5. Keep or revert | keep a change only if nothing reliable got worse | the record shows the verdict |
| 6. Budget and review | set a spending limit and a review time | both are written down before the run |

- People skip step 3. It is the step that tells you whether the check can be trusted.
- In a chat app, "run" means a new chat with the saved input, and "check" means you.

<details markdown="1">
<summary>Worked example: one round by hand, with numbers</summary>

Ten saved tickets, each run three times in new chats. A case counts as reliable when all three runs pass.

| | Reliable cases | What changed |
|---|---|---|
| Before | 6 of 10 | the starting instructions |
| After change A: "name the product and the error code" | 8 of 10 | two cases started passing; none stopped |
| After change B: "keep it under 50 words" | 8 of 10 | one case started passing; one that passed before now fails |

- Keep A. Nothing that worked got worse.
- Revert B. The total is the same as A, and it broke a case that worked.
- The numbers are illustrative. The ticket task is the one on the beginner page.

</details>

Read more: [Graders: deterministic first]({{ '/sections/24-evaluations/graders.html' | relative_url }}) · [Repeated runs]({{ '/sections/24-evaluations/repeated-runs.html' | relative_url }}) · [The ratchet]({{ '/sections/20-loop-engineering/the-ratchet.html' | relative_url }})

## Which route fits you

| You use | Start with | Use when |
|---|---|---|
| Claude Desktop or claude.ai | a Project, your saved inputs and a spreadsheet | you want to improve instructions you reuse |
| GitHub Copilot Chat | the same saved inputs, each in a new chat | your work is already in the editor |
| A coding agent | a script that runs the cases and prints a table | you can run commands |
| A team with a working loop | Inspect AI, LangSmith or eval-ratchet, three tools that run cases and record scores | the loop already works by hand |

<details markdown="1">
<summary>One route that is closed: GitHub Models</summary>

- GitHub's documentation says GitHub Models "has been retired" as of July 30, 2026.
- Older guides send Copilot users to its in-browser prompt evaluation. That feature is gone.
- Use Copilot Chat with saved inputs and a spreadsheet instead.

</details>

Read more: [Start here: loops without a custom harness]({{ '/sections/20-loop-engineering/beginner-on-ramp.html' | relative_url }}) · [Case studies]({{ '/sections/20-loop-engineering/case-studies.html' | relative_url }}) · [Inspect](https://inspect.aisi.org.uk/) (UK AI Security Institute and Meridian Labs)

## What goes wrong

| Mistake | What happens | Instead |
|---|---|---|
| Starting with a tool | weeks of setup, and no case that came from real work | thirty outputs and a spreadsheet first |
| Made-up cases | the loop improves answers nobody asked for | cases from tasks you really did |
| A check for a failure nobody has seen | effort spent guarding against nothing | check only what you have watched fail |
| Skipping the planted bad answer | a check that passes everything looks like success | plant one bad answer before trusting the check |
| One run per case | luck looks like progress | three or more runs, before and after |
| Keeping on the average | a gain hides a case that broke | compare case by case |

Read more: [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }}) · [Negative controls and ablations]({{ '/sections/24-evaluations/controls-and-ablations.html' | relative_url }})

## Try it

{: .new-title }
> Try this Monday
>
> 1. Open your last 30 answers from Claude or Copilot for one task you repeat. Mark each pass or fail.
> 2. For each fail, write a few words on why. Sort those notes into three or four named groups.
> 3. Pick the biggest group. Change one instruction to fix it, then rerun the failed inputs and five that passed.

## Sources

- Reading 30 outputs, pass or fail labels, and checks only for seen failures: Hamel Husain, with contributions from Shreya Shankar, [AI Evals: Everything You Need to Know](https://hamel.dev/blog/posts/evals-faq/), 2026-09-18. Verified 2026-12-11.
- Sorting failures into groups, and the date-handling example: Hamel Husain, [A Field Guide to Rapidly Improving AI Products](https://hamel.dev/blog/posts/field-guide/), 2025-03-24. Verified 2026-12-11.
- Starting small, cheapest checks first: Hamel Husain, [Your AI Product Needs Evals](https://hamel.dev/blog/posts/evals/index.html), 2024-03-29. Verified 2026-12-11.
- A subject expert owning the definition of good: Joel Johnson, LangChain, [The Citizen Evaluator: the missing half of the Citizen Developer](https://www.langchain.com/blog/citizen-evaluator-developer), 2026-12-04. Verified 2026-12-11.
- Deterministic graders first, repeated trials and reference solutions: Anthropic, [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents), 2026-01-09. Verified 2026-12-09.
- The retired route: GitHub, [GitHub Models](https://docs.github.com/en/github-models/use-github-models/evaluating-ai-models), documentation with no date shown. Verified 2026-12-11.
- Inspect: UK AI Security Institute and Meridian Labs, [Inspect](https://inspect.aisi.org.uk/). Verified 2026-12-09.
- The six steps, the tables and the worked example are this site's own.

{% include page_nav.html %}
