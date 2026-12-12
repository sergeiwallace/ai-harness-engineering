---
title: "Self-Improving AI Loops: Hill-Climbing with Evals"
parent: "Talk slides"
nav_order: 1
last_updated: "2026-12-11"
---

{% include page_nav.html %}

# Self-Improving AI Loops: Hill-Climbing with Evals

A 42-minute talk, then 3 minutes of questions, on agent loops that score each change and keep only measured gains.

{% assign deck_url = "/talk/loop-engineering/slides/" | relative_url %}

**Key points**

- The loop: change one thing, run the evals (the same tests every time), and keep the change only if the score went up.
- You leave with a set of test cases, graders (checks that score each answer) and a keep rule you can build on Monday.
- Every stop has a long version on this site, with sources.
- A score tells you whether a change helped: see [a worked example]({{ '/sections/20-loop-engineering/anatomy-of-an-eval-loop.html' | relative_url }}), [what goes wrong]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }}) and [what to try on Monday]({{ '/sections/20-loop-engineering/start-monday.html' | relative_url }}).

New to these words? [Words on this page](#words-on-this-page)

![Three boxes in a row, then a choice. Change one thing: a prompt or a setting. Run the evals: the same tests every time. Compare the score with the best so far. If the score went up, keep the change. If it did not, throw the change away. A dashed arrow returns to the first box: the next change starts from the best kept so far.]({{ '/assets/images/talk-loop-engineering/hill-climbing-loop.svg' | relative_url }})

*The loop this talk is about. Diagram drawn for this page.*

[Present from this site]({{ '/talk/loop-engineering/?present' | relative_url }}){: .btn .btn-primary }
[Present the slides]({{ deck_url }}){: .btn target="_blank" rel="noopener" }

## The path, stop by stop

<ol class="talk-path" aria-label="The talk's path, stop by stop">
{% for stop in site.data.loop_talk.stops %}<li><a href="{{ stop.url | relative_url }}">{{ stop.title }}</a><span class="talk-path-min">{{ stop.minutes }} min</span></li>
{% endfor %}</ol>

Read more: [Presenter run sheet]({{ '/talk/loop-engineering/run-sheet.html' | relative_url }}).

## Words on this page

| Word | Meaning |
|---|---|
| Harness | Everything around the model that lets it work on your task: instructions, tools, permissions and checks |
| Loop engineering | Designing the loops around an agent: what it gets, what checks its output and what happens next |
| Hill-climbing | Make one change, score it, and keep it only if the score went up |
| Eval | a repeatable test that scores an output |
| pass@k | at least one of k attempts succeeds |
| pass^k | every one of k attempts succeeds |
| Ratchet | a keep rule that never lets the score go down |
| Negative control | a known-bad answer the eval must fail, to prove it can say no |
| Ablation | removing one part of a change to see which part did the work |
| Grader | the check that scores an agent's output |

Read more: [Evaluations]({{ '/sections/24-evaluations/' | relative_url }}), [Repeated runs: pass@k and pass^k]({{ '/sections/24-evaluations/repeated-runs.html' | relative_url }}), [Negative controls and ablations]({{ '/sections/24-evaluations/controls-and-ablations.html' | relative_url }}).

## Presenting from this site

The slides open in a new tab, and these keys work in the deck.

| Key | What it does |
|---|---|
| F | Full screen; Esc leaves it |
| Right arrow, Space | Next slide |
| Left arrow | Previous slide |
| Esc or O | Overview of every slide; click one to jump to it |
| S | Speaker notes in a separate window, with a timer and the next slide |

<details markdown="1">
<summary>Presenting from the site itself, and slide addresses</summary>

Press P, or use the first button, and each stop above opens as one screen with a large heading, a diagram and its key points. The arrow keys and Page Up and Page Down move between stops, and P returns to the normal page. The bar at the bottom shows the stop, the minute mark and a link to the matching slides. The [presenter run sheet]({{ '/talk/loop-engineering/run-sheet.html' | relative_url }}) lists every stop with what to say.

Every slide has a stable address made from its id, such as `talk/loop-engineering/slides/#/the-ratchet`. The lists below link every slide this way.

</details>

Read more: [Presenter run sheet]({{ '/talk/loop-engineering/run-sheet.html' | relative_url }}).

## Slides

<details markdown="1">
<summary>The 26 main slides, with minutes</summary>

| # | Slide | Minutes |
|---:|---|---:|
| 1 | [Self-Improving AI Loops: Hill-Climbing with Evals]({{ deck_url }}#/title){:target="_blank" rel="noopener"} | 1 |
| 2 | [Who this is for]({{ deck_url }}#/who-this-is-for){:target="_blank" rel="noopener"} | 1 |
| 3 | [The agent loop]({{ deck_url }}#/the-agent-loop){:target="_blank" rel="noopener"} | 1.5 |
| 4 | [What a harness is]({{ deck_url }}#/what-a-harness-is){:target="_blank" rel="noopener"} | 1.5 |
| 5 | [From chat to a customized harness]({{ deck_url }}#/chat-to-harness){:target="_blank" rel="noopener"} | 1.5 |
| 6 | [A loop you can run by hand]({{ deck_url }}#/manual-loop){:target="_blank" rel="noopener"} | 1 |
| 7 | [Prompt, context, loop]({{ deck_url }}#/prompt-context-loop){:target="_blank" rel="noopener"} | 2 |
| 8 | [Four loops, stacked]({{ deck_url }}#/four-loops){:target="_blank" rel="noopener"} | 1.5 |
| 9 | [One bug-fix agent, four loops]({{ deck_url }}#/four-loops-example){:target="_blank" rel="noopener"} | 2 |
| 10 | [A human belongs in every loop]({{ deck_url }}#/humans-in-every-loop){:target="_blank" rel="noopener"} | 1.5 |
| 11 | [Anatomy of an eval-driven loop]({{ deck_url }}#/eval-loop-anatomy){:target="_blank" rel="noopener"} | 2 |
| 12 | [Graders: deterministic first]({{ deck_url }}#/graders-deterministic-first){:target="_blank" rel="noopener"} | 1.5 |
| 13 | [Model judges, and how to trust them]({{ deck_url }}#/model-judges){:target="_blank" rel="noopener"} | 2 |
| 14 | [pass@k and pass^k]({{ deck_url }}#/pass-at-k){:target="_blank" rel="noopener"} | 1.5 |
| 15 | [The ratchet keeps only gains]({{ deck_url }}#/the-ratchet){:target="_blank" rel="noopener"} | 4 |
| 16 | [Where hill-climbing goes wrong]({{ deck_url }}#/hill-climbing-traps){:target="_blank" rel="noopener"} | 2.5 |
| 17 | [Negative controls and ablations]({{ deck_url }}#/negative-controls-and-ablations){:target="_blank" rel="noopener"} | 2 |
| 18 | [What self-improving systems change]({{ deck_url }}#/self-improving-agents){:target="_blank" rel="noopener"} | 1.5 |
| 19 | [Open-ended search needs a sealed evaluator]({{ deck_url }}#/evolutionary-search){:target="_blank" rel="noopener"} | 2 |
| 20 | [Long runs with a human in the loop]({{ deck_url }}#/long-running-autonomy){:target="_blank" rel="noopener"} | 1 |
| 21 | [Case study: document generation in a regulated industry]({{ deck_url }}#/case-document-generation){:target="_blank" rel="noopener"} | 1.5 |
| 22 | [Case study: this talk]({{ deck_url }}#/case-this-talk){:target="_blank" rel="noopener"} | 1.5 |
| 23 | [Case study: an open-source eval-loop engine]({{ deck_url }}#/case-eval-ratchet){:target="_blank" rel="noopener"} | 1 |
| 24 | [Case study: the harness behind all of this]({{ deck_url }}#/case-my-harness){:target="_blank" rel="noopener"} | 1.5 |
| 25 | [How to start on Monday]({{ deck_url }}#/start-monday){:target="_blank" rel="noopener"} | 2 |
| 26 | [Questions]({{ deck_url }}#/questions){:target="_blank" rel="noopener"} | 3 |
| | Total | 45 |

</details>

<details markdown="1">
<summary>The 10 backup slides</summary>

| # | Slide |
|---:|---|
| 27 | [Glossary]({{ deck_url }}#/backup-glossary){:target="_blank" rel="noopener"} |
| 28 | [A sample eval config]({{ deck_url }}#/backup-eval-config){:target="_blank" rel="noopener"} |
| 29 | [Workflows versus agents]({{ deck_url }}#/backup-workflows-vs-agents){:target="_blank" rel="noopener"} |
| 30 | [Benchmarks and saturation]({{ deck_url }}#/backup-benchmarks){:target="_blank" rel="noopener"} |
| 31 | [Judge biases and fixes]({{ deck_url }}#/backup-judge-biases){:target="_blank" rel="noopener"} |
| 32 | [Sources: posts and guides (1 of 2)]({{ deck_url }}#/backup-sources){:target="_blank" rel="noopener"} |
| 33 | [Sources: posts and guides (2 of 2)]({{ deck_url }}#/backup-sources-2){:target="_blank" rel="noopener"} |
| 34 | [Sources: research papers]({{ deck_url }}#/backup-sources-research){:target="_blank" rel="noopener"} |
| 35 | [More reading: posts and guides]({{ deck_url }}#/backup-more-reading-posts){:target="_blank" rel="noopener"} |
| 36 | [More reading: research (2026)]({{ deck_url }}#/backup-more-reading-research){:target="_blank" rel="noopener"} |

</details>

Read more: [The slide deck]({{ deck_url }}){:target="_blank" rel="noopener"}.

## Sources

The deck cites these sources. Its diagrams are drawn for this talk; the four-loop diagram redraws the idea from the LangChain post, which states no license for its own figures.

<details markdown="1">
<summary>The 23 sources the deck cites</summary>

- Sydney Runkle, LangChain, 2026, [The Art of Loop Engineering](https://www.langchain.com/blog/the-art-of-loop-engineering)
- Erik Schluntz and Barry Zhang, Anthropic, 2024, [Building effective agents](https://www.anthropic.com/research/building-effective-agents)
- Anthropic, 2025, [Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)
- Justin Young, Anthropic, 2025, [Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)
- Anthropic, 2026, [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)
- Hamel Husain, 2024, [Your AI Product Needs Evals](https://hamel.dev/blog/posts/evals/index.html)
- Eugene Yan, 2024, [Evaluating the Effectiveness of LLM-Evaluators (aka LLM-as-Judge)](https://eugeneyan.com/writing/llm-evaluators/)
- Victoria Krakovna et al., Google DeepMind, 2020, [Specification gaming: the flip side of AI ingenuity](https://deepmind.google/blog/specification-gaming-the-flip-side-of-ai-ingenuity/)
- OpenAI, 2024, [Introducing SWE-bench Verified](https://openai.com/index/introducing-swe-bench-verified/)
- Sergei Wallace and contributors, [eval-ratchet: eval-driven hill climbing for coding-agent harnesses](https://github.com/sergeiwallace/eval-ratchet)
- Shunyu Yao et al., 2022, [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629)
- Shunyu Yao et al., 2024, [τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains](https://arxiv.org/abs/2406.12045)
- Noah Shinn et al., 2023, [Reflexion: Language Agents with Verbal Reinforcement Learning](https://arxiv.org/abs/2303.11366)
- Aman Madaan et al., 2023, [Self-Refine: Iterative Refinement with Self-Feedback](https://arxiv.org/abs/2303.17651)
- Guanzhi Wang et al., 2023, [Voyager: An Open-Ended Embodied Agent with Large Language Models](https://arxiv.org/abs/2305.16291)
- Omar Khattab et al., 2023, [DSPy: Compiling Declarative Language Model Calls into Self-Improving Pipelines](https://arxiv.org/abs/2310.03714)
- Lakshya Agrawal et al., 2025, [GEPA: Reflective Prompt Evolution Can Outperform Reinforcement Learning](https://arxiv.org/abs/2507.19457)
- Alexander Novikov et al., Google DeepMind, 2025, [AlphaEvolve: A Coding Agent for Scientific and Algorithmic Discovery](https://arxiv.org/abs/2506.13131)
- Jenny Zhang, Shengran Hu, Cong Lu, Robert Lange, Jeff Clune, 2025, [Darwin Godel Machine: Open-Ended Evolution of Self-Improving Agents](https://arxiv.org/abs/2505.22954)
- Carlos E. Jimenez et al., 2023, [SWE-bench: Can Language Models Resolve Real-World GitHub Issues?](https://arxiv.org/abs/2310.06770)
- Mark Chen et al., 2021, [Evaluating Large Language Models Trained on Code](https://arxiv.org/abs/2107.03374)
- Lianmin Zheng et al., 2023, [Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena](https://arxiv.org/abs/2306.05685)
- David Manheim and Scott Garrabrant, 2018, [Categorizing Variants of Goodhart's Law](https://arxiv.org/abs/1803.04585)

</details>

The deck's own license and the third-party software it bundles, reveal.js under MIT, are listed in [THIRD-PARTY-NOTICES.txt]({{ "/talk/loop-engineering/slides/THIRD-PARTY-NOTICES.txt" | relative_url }}).
