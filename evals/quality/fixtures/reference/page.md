---
title: "Graders: check with code first"
nav_exclude: true
last_updated: "2026-12-11"
---

# Graders: check with code first

A grader is a check that marks one AI answer pass or fail.

**Key points**

- Check with code wherever a program can decide. It is cheap and never changes its mind.
- Ask a second model only what code cannot check.
- Have a person read a small sample.
- Grade the answer you got, not the story about it.

![Three steps from cheapest to costliest: code checks every round, model judges for what code cannot check, and a person at checkpoints.]({{ '/assets/images/24-evaluations/grader-ladder.svg' | relative_url }}){: style="width:100%;max-width:72rem"}

*Three kinds of grader, cheapest first. Diagram drawn for this site, after the three grader types in Anthropic's "Demystifying evals for AI agents", listed under Sources.*

## What a grader is

| Kind of grader | What it is | When it runs |
|---|---|---|
| Code check | A program that tests one fact, such as "the answer contains the order number" | On every answer |
| Model judge | A second AI model that is given the answer and one yes or no question | Only on answers that passed the code checks |
| Person | Someone who knows the work and reads the answer | On a small sample |

Read more: [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) (Anthropic, 2026).

## Why the order matters

![Forty pages go to the code checks, where 9 fail. The 31 that pass go to a model judge, where 4 fail. The 27 that pass go to a person, who reads 5 and finds 1 more.]({{ '/assets/images/24-evaluations/grader-funnel.svg' | relative_url }}){: style="width:100%;max-width:72rem"}

*Forty pages written by an AI go through three kinds of grader. The numbers are an example made for this page.*

<details markdown="1">
<summary>Worked example: the numbers in the picture, step by step</summary>

1. You start with 40 pages that an AI wrote.
2. Code checks fail 9, so 40 - 9 = 31 pages go on.
3. The model judge reads those 31 and fails 4, so 31 - 4 = 27 go on.
4. A person reads 5 of the 27 and finds 1 more bad page.

The model judge read 31 pages instead of 40. The person read 5 instead of 40.

</details>

Read more: [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) (Anthropic, 2026).

## How to grade: the result, not the story

| Grade this | Not this | Why |
|---|---|---|
| What is true afterwards: the email was sent | What the AI says: "I sent the email" | A confident report can describe work that never happened |
| The final answer | The steps taken to reach it | There is more than one good way to get there |
| The page a reader sees | The file behind the page | A valid file can still show a broken page |

Read more: [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) (Anthropic, 2026).

## What goes wrong

| What goes wrong | How it shows up | What to do |
|---|---|---|
| The check trusts the report | "All done" on work that was not done | Look at the result yourself |
| The check is too strict about steps | A correct answer fails | Check the final answer only |
| The check passes everything | A bad answer you paste in still passes | Fix the check before you trust it |
| The model judge drifts | The same answer gets two verdicts | Ask one yes or no question, and repeat it |

Read more: [AI Evals: Everything You Need to Know](https://hamel.dev/blog/posts/evals-faq/) (Hamel Husain, 2026).

## Try it

{: .new-title }
> Try this Monday
>
> 1. Copy ten answers from claude.ai, Claude Desktop or Copilot Chat into a spreadsheet.
> 2. Write one check a formula can do, such as "contains the order number".
> 3. Paste in one answer you know is bad. If it passes, fix the check.

Read more: [AI Evals: Everything You Need to Know](https://hamel.dev/blog/posts/evals-faq/) (Hamel Husain, 2026).

## Sources

- Three kinds of grader, and grading the result instead of the steps: Anthropic, [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents), 2026.
- Pass or fail labels from one person who knows the work: Hamel Husain, [AI Evals: Everything You Need to Know](https://hamel.dev/blog/posts/evals-faq/), 2026.
- The forty-page example and its numbers were made for this page.
