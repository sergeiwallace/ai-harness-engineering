---
title: "Graders: check with code first"
nav_exclude: true
last_updated: "2026-12-11"
---

# Graders: check with code first

A grader is a check that marks one AI answer pass or fail.

**Key points**

The first thing to understand about graders is that you should check with code wherever a program can decide, because a program is cheap to run and never changes its mind from one run to the next, which is not true of the other kinds of grader that are described further down this page. The second thing to understand is that you should ask a second model only about the things that code cannot check, such as whether the tone suits the reader or whether the explanation is clear, because a model costs more than a program and its verdict can change from one run to the next even when nothing about the answer has changed. The third thing is that a person should still read a small sample of the answers, because a person catches the problems that nobody wrote a check for, although a person is slow and gets tired and so cannot read everything. The fourth and last thing is that you should always grade the answer you actually got and never the story the AI tells about that answer, because a confident report can describe work that never happened at all.

![Three steps from cheapest to costliest: code checks every round, model judges for what code cannot check, and a person at checkpoints.]({{ '/assets/images/24-evaluations/grader-ladder.svg' | relative_url }}){: style="width:100%;max-width:72rem"}

*Three kinds of grader, cheapest first. Diagram drawn for this site, after the three grader types in Anthropic's "Demystifying evals for AI agents", listed under Sources.*

## What a grader is

There are three kinds of grader and they differ in what they are and in when they run. A code check is a program that tests one fact, such as whether the answer contains the order number, and it runs on every answer because it costs almost nothing. A model judge is a second AI model that is given the answer and one yes or no question, and it runs only on the answers that passed the code checks, because each call costs money and takes time. A person is someone who knows the work and reads the answer, and a person reads only a small sample, because reading is slow and attention runs out long before the answers do.

Read more: [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) (Anthropic, 2026).

## Why the order matters

Imagine that you start with forty pages that an AI wrote. The code checks fail nine of them, which leaves thirty-one pages. The model judge reads those thirty-one and fails four more, which leaves twenty-seven. A person then reads five of the twenty-seven and finds one more bad page. Because the cheap checks ran first, the model judge read thirty-one pages instead of forty and the person read five instead of forty, which is the whole point of putting the graders in this order and not in some other order.

Read more: [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) (Anthropic, 2026).

## What goes wrong

Several things go wrong with graders. A check may trust the report, so that it accepts "all done" on work that was not done, and the answer to that is to look at the result yourself. A check may be too strict about the steps, so that a correct answer fails, and the answer to that is to check the final answer only. A check may pass everything, which you find out when a bad answer you paste in still passes, and then you must fix the check before you trust it. And a model judge may drift, giving the same answer two verdicts, which you limit by asking one yes or no question and repeating it.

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
