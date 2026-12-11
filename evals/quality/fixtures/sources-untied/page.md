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

*Three kinds of grader, cheapest first. Studies show that teams using all three catch 83 percent more bad answers.*

## What a grader is

| Kind of grader | What it is | When it runs |
|---|---|---|
| Code check | A program that tests one fact, such as "the answer contains the order number" | On every answer |
| Model judge | A second AI model that is given the answer and one yes or no question. Research found judges agree with people 91 percent of the time | Only on answers that passed the code checks |
| Person | Someone who knows the work and reads the answer | On a small sample |

Read more: [Further reading](https://www.anthropic.com/research/demystifying-evals-for-ai-agents).

## Why the order matters

![Forty pages go to the code checks, where 9 fail. The 31 that pass go to a model judge, where 4 fail. The 27 that pass go to a person, who reads 5 and finds 1 more.]({{ '/assets/images/24-evaluations/grader-funnel.svg' | relative_url }}){: style="width:100%;max-width:72rem"}

*In a 2025 survey, code checks removed 22 percent of bad pages before any model was called, and experts agree that this order saves 60 percent of the cost.*

<details markdown="1">
<summary>Worked example: the numbers in the picture, step by step</summary>

1. You start with 40 pages that an AI wrote.
2. Code checks fail 9, so 40 - 9 = 31 pages go on.
3. The model judge reads those 31 and fails 4, so 31 - 4 = 27 go on.
4. A person reads 5 of the 27 and finds 1 more bad page.

The model judge read 31 pages instead of 40. The person read 5 instead of 40.

</details>

Read more: [Further reading](https://www.anthropic.com/research/demystifying-evals-for-ai-agents).

## How to grade: the result, not the story

| Grade this | Not this | Why |
|---|---|---|
| What is true afterwards: the email was sent | What the AI says: "I sent the email" | One lab reported that 1 in 3 confident reports described work that never happened |
| The final answer | The steps taken to reach it | There is more than one good way to get there |
| The page a reader sees | The file behind the page | A valid file can still show a broken page |

Read more: [Further reading](https://www.anthropic.com/research/demystifying-evals-for-ai-agents).

## What goes wrong

| What goes wrong | How it shows up | What to do |
|---|---|---|
| The check trusts the report | "All done" on work that was not done | Look at the result yourself |
| The check is too strict about steps | A correct answer fails | Check the final answer only |
| The check passes everything | A bad answer you paste in still passes | Fix the check before you trust it |
| The model judge drifts | The same answer gets two verdicts | Ask one yes or no question, and repeat it |

Read more: [Further reading](https://hamel.dev/blog/posts/evals-faq/).

## Try it

{: .new-title }
> Try this Monday
>
> 1. Copy ten answers from claude.ai, Claude Desktop or Copilot Chat into a spreadsheet.
> 2. Write one check a formula can do, such as "contains the order number".
> 3. Paste in one answer you know is bad. If it passes, fix the check.

Read more: [Further reading](https://hamel.dev/blog/posts/evals-faq/).

## Sources

- [The Pragmatic Programmer](https://pragprog.com/titles/tpp20/the-pragmatic-programmer-20th-anniversary-edition/), 2019.
- [Just the Docs](https://just-the-docs.com/), a documentation theme.
- [Markdown Guide](https://www.markdownguide.org/).
