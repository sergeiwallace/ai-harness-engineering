---
title: "Self-Improving AI Loops: Hill-Climbing with Evals"
parent: "Talk slides"
nav_order: 1
last_updated: "2026-12-10"
---

{% include page_nav.html %}

# Self-Improving AI Loops: Hill-Climbing with Evals

This deck is a 45-minute talk on loop engineering: the loops we build around a coding or writing agent. Its focus is the eval-driven loop, which scores each change and keeps only those that raise the measured score. It is for an intermediate technical audience. A four-slide on-ramp serves people who use Claude Desktop or the Claude Code CLI as installed. The talk runs about 42 minutes, including a live demo of about 2.5 minutes, then 3 minutes of questions. The backup slides answer likely questions and list every source.

The talk can also be given from this site. Press P, or start with the button below, and each page on the talk path opens as one screen with a large heading, a diagram and its key points. The arrow keys and Page Up and Page Down move between stops, and P again returns to the normal page. The bar at the bottom shows the stop, the minute mark and a link to the matching slides. The [presenter run sheet]({{ '/talk/loop-engineering/run-sheet.html' | relative_url }}) lists every stop with what to say.

{% assign deck_url = "/talk/loop-engineering/slides/" | relative_url %}
{% assign viz_url = "/loop-visualization/app/" | relative_url %}

[Present from this site]({{ '/talk/loop-engineering/?present' | relative_url }}){: .btn .btn-primary }
[Present the slides]({{ deck_url }}){: .btn target="_blank" rel="noopener" }
[Open the loop visualization]({{ viz_url }}){: .btn target="_blank" rel="noopener" }

The live demo slide, after the ratchet slide, steps through the [loop visualization]({{ viz_url }}){:target="_blank" rel="noopener"}. It opens at the [Round 1 keep]({{ viz_url }}#round-1-ratchet){:target="_blank" rel="noopener"} and the [Round 2 revert]({{ viz_url }}#round-2-ratchet){:target="_blank" rel="noopener"}.

## Presenting from this site

The slides open in a new tab. These keys work in the deck:

| Key | What it does |
|---|---|
| F | Full screen; Esc leaves it |
| Right arrow, Space | Next slide |
| Left arrow | Previous slide |
| Esc or O | Overview of every slide; click one to jump to it |
| S | Speaker notes in a separate window, with a timer and the next slide |

Every slide has a stable address made from its id, such as `talk/loop-engineering/slides/#/the-ratchet`. The lists below link every slide this way.

## Main slides

| # | Slide | Minutes |
|---:|---|---:|
| 1 | [Self-Improving AI Loops: Hill-Climbing with Evals]({{ deck_url }}#/title.missing){:target="_blank" rel="noopener"} | 1 |
| 2 | [Who this is for]({{ deck_url }}#/who-this-is-for){:target="_blank" rel="noopener"} | 1 |
| 3 | [The agent loop]({{ deck_url }}#/the-agent-loop){:target="_blank" rel="noopener"} | 1.5 |
| 4 | [What a harness is]({{ deck_url }}#/what-a-harness-is){:target="_blank" rel="noopener"} | 1.5 |
| 5 | [From chat to a customized harness]({{ deck_url }}#/chat-to-harness){:target="_blank" rel="noopener"} | 1.5 |
| 6 | [A loop you can run by hand]({{ deck_url }}#/manual-loop){:target="_blank" rel="noopener"} | 1 |
| 7 | [Prompt, context, loop]({{ deck_url }}#/prompt-context-loop){:target="_blank" rel="noopener"} | 1.5 |
| 8 | [Four loops, stacked]({{ deck_url }}#/four-loops){:target="_blank" rel="noopener"} | 1.5 |
| 9 | [One bug-fix agent, four loops]({{ deck_url }}#/four-loops-example){:target="_blank" rel="noopener"} | 2 |
| 10 | [A human belongs in every loop]({{ deck_url }}#/humans-in-every-loop){:target="_blank" rel="noopener"} | 1 |
| 11 | [Anatomy of an eval-driven loop]({{ deck_url }}#/eval-loop-anatomy){:target="_blank" rel="noopener"} | 2 |
| 12 | [Graders: deterministic first]({{ deck_url }}#/graders-deterministic-first){:target="_blank" rel="noopener"} | 1.5 |
| 13 | [Model judges, and how to trust them]({{ deck_url }}#/model-judges){:target="_blank" rel="noopener"} | 1.5 |
| 14 | [pass@k and pass^k]({{ deck_url }}#/pass-at-k){:target="_blank" rel="noopener"} | 1.5 |
| 15 | [The ratchet keeps only gains]({{ deck_url }}#/the-ratchet){:target="_blank" rel="noopener"} | 2 |
| 16 | [Live demo: one loop, round by round]({{ deck_url }}#/live-demo){:target="_blank" rel="noopener"} | 2.5 |
| 17 | [Where hill-climbing goes wrong]({{ deck_url }}#/hill-climbing-traps){:target="_blank" rel="noopener"} | 1.5 |
| 18 | [Negative controls and ablations]({{ deck_url }}#/negative-controls-and-ablations){:target="_blank" rel="noopener"} | 1.5 |
| 19 | [What self-improving systems change]({{ deck_url }}#/self-improving-agents){:target="_blank" rel="noopener"} | 1.5 |
| 20 | [Open-ended search needs a sealed evaluator]({{ deck_url }}#/evolutionary-search){:target="_blank" rel="noopener"} | 1.5 |
| 21 | [Long runs with a human in the loop]({{ deck_url }}#/long-running-autonomy){:target="_blank" rel="noopener"} | 1 |
| 22 | [Case study: document generation in a regulated industry]({{ deck_url }}#/case-document-generation){:target="_blank" rel="noopener"} | 1.5 |
| 23 | [Case study: this talk]({{ deck_url }}#/case-this-talk){:target="_blank" rel="noopener"} | 1 |
| 24 | [Case study: an open-source eval-loop engine]({{ deck_url }}#/case-evalratchet){:target="_blank" rel="noopener"} | 1 |
| 25 | [Case study: the harness behind all of this]({{ deck_url }}#/case-my-harness){:target="_blank" rel="noopener"} | 1.5 |
| 26 | [How to start on Monday]({{ deck_url }}#/start-monday){:target="_blank" rel="noopener"} | 1.5 |
| 27 | [Questions]({{ deck_url }}#/questions){:target="_blank" rel="noopener"} | 7 |
| | Total | 45 |

## Backup slides

| # | Slide |
|---:|---|
| 28 | [Glossary]({{ deck_url }}#/backup-glossary){:target="_blank" rel="noopener"} |
| 29 | [A sample eval config]({{ deck_url }}#/backup-eval-config){:target="_blank" rel="noopener"} |
| 30 | [Workflows versus agents]({{ deck_url }}#/backup-workflows-vs-agents){:target="_blank" rel="noopener"} |
| 31 | [Benchmarks and saturation]({{ deck_url }}#/backup-benchmarks){:target="_blank" rel="noopener"} |
| 32 | [Judge biases and fixes]({{ deck_url }}#/backup-judge-biases){:target="_blank" rel="noopener"} |
| 33 | [Sources: posts and guides]({{ deck_url }}#/backup-sources){:target="_blank" rel="noopener"} |
| 34 | [Sources: research papers]({{ deck_url }}#/backup-sources-research){:target="_blank" rel="noopener"} |

## Sources

The deck cites these sources. Its diagrams are drawn for this talk; the four-loop diagram redraws the idea from the LangChain post, which states no license for its own figures.

- Sydney Runkle, LangChain, 2026, [The Art of Loop Engineering](https://www.langchain.com/blog/the-art-of-loop-engineering)
- Erik Schluntz and Barry Zhang, Anthropic, 2024, [Building effective agents](https://www.anthropic.com/research/building-effective-agents)
- Anthropic, 2025, [Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)
- Justin Young, Anthropic, 2025, [Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)
- Anthropic, 2026, [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)
- Hamel Husain, 2024, [Your AI Product Needs Evals](https://hamel.dev/blog/posts/evals/index.html)
- Eugene Yan, 2024, [Evaluating the Effectiveness of LLM-Evaluators (aka LLM-as-Judge)](https://eugeneyan.com/writing/llm-evaluators/)
- Victoria Krakovna et al., Google DeepMind, 2020, [Specification gaming: the flip side of AI ingenuity](https://deepmind.google/blog/specification-gaming-the-flip-side-of-ai-ingenuity/)
- OpenAI, 2024, [Introducing SWE-bench Verified](https://openai.com/index/introducing-swe-bench-verified/)
- Sergei Wallace and contributors, [evalratchet: eval-driven hill climbing for coding-agent harnesses](https://github.com/sergeiwallace/evalratchet)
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

The deck's own license and the third-party software it bundles, reveal.js under MIT, are listed in [THIRD-PARTY-NOTICES.txt]({{ "/talk/loop-engineering/slides/THIRD-PARTY-NOTICES.txt" | relative_url }}).
