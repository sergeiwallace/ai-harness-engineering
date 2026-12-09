<!-- .slide: id="title" class="center-slide" -->

# Loop engineering

## Eval-driven agent loops that keep getting better

Agentic dev-eval loops, hill-climbing and self-improving systems, with a human in the loop

<p class="small">December 2026 · slides and the full write-up: sergeiwallace.github.io/ai-harness-engineering</p>

Note:
About 1 minute. This talk is about the loops we build around coding and writing agents, and in particular the loop that measures the agent's output and keeps only the changes that make it better. The slides carry few words. The site has the long version of every point, with sources. I will show examples from my own work, described in general terms, and the deck itself is one of them: it is being improved by the kind of loop the talk describes.

---

<!-- .slide: id="who-this-is-for" -->

## Who this is for

- You use a coding agent today, in a chat app, a desktop app or a terminal
- You want it to do longer work with less supervision
- You need a way to tell whether a change made it better or worse

<p class="lead">You leave with a loop you can build on Monday: a task set, graders, and a rule for keeping a change.</p>

Note:
About 1 minute. The main audience is intermediate: people who already run an agent on real work. The next four slides are a short on-ramp for people who mostly use Claude Desktop or the Claude Code CLI with the defaults. If that is you, those slides give you the vocabulary for the rest. If you already maintain your own harness, the on-ramp is a quick recap and the new material starts at the shift from prompt engineering to loop engineering.

---

<!-- .slide: id="the-agent-loop" -->

## The agent loop

<svg class="diagram" viewBox="0 0 960 400" role="img" aria-label="The agent loop: you give a task, the model chooses a tool call, the tool result returns to the model's context, and the loop repeats until the model answers.">
<defs><marker id="arA" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#1f2a44"/></marker></defs>
<rect x="20" y="150" width="170" height="90" rx="14" fill="#ffffff" stroke="#1f2a44" stroke-width="3"/>
<text x="105" y="190" text-anchor="middle" font-size="26" fill="#1f2a44">You</text>
<text x="105" y="220" text-anchor="middle" font-size="18" fill="#5b6474">a task</text>
<rect x="330" y="130" width="240" height="130" rx="14" fill="#e6f2f1" stroke="#0f766e" stroke-width="3"/>
<text x="450" y="185" text-anchor="middle" font-size="28" fill="#1f2a44">Model</text>
<text x="450" y="218" text-anchor="middle" font-size="18" fill="#5b6474">reads its context, picks the next step</text>
<rect x="710" y="150" width="220" height="90" rx="14" fill="#ffffff" stroke="#1f2a44" stroke-width="3"/>
<text x="820" y="190" text-anchor="middle" font-size="26" fill="#1f2a44">Tools</text>
<text x="820" y="220" text-anchor="middle" font-size="18" fill="#5b6474">read, edit, run, search</text>
<line x1="190" y1="195" x2="325" y2="195" stroke="#1f2a44" stroke-width="3" marker-end="url(#arA)"/>
<path d="M570,160 C640,90 700,100 760,145" fill="none" stroke="#0f766e" stroke-width="3" marker-end="url(#arA)"/>
<text x="660" y="95" text-anchor="middle" font-size="20" fill="#0f766e">tool call</text>
<path d="M770,245 C710,320 640,320 575,235" fill="none" stroke="#c2410c" stroke-width="3" marker-end="url(#arA)"/>
<text x="670" y="335" text-anchor="middle" font-size="20" fill="#c2410c">result goes back into context</text>
<path d="M400,262 C380,330 220,330 160,245" fill="none" stroke="#1f2a44" stroke-width="3" stroke-dasharray="8 6" marker-end="url(#arA)"/>
<text x="275" y="350" text-anchor="middle" font-size="20" fill="#1f2a44">answer when done</text>
</svg>

<p class="cite">Pattern: Yao et al., "ReAct", 2022; Schluntz and Zhang, "Building effective agents", Anthropic, 2024</p>

Note:
About 2 minutes. An agent is a model calling tools in a loop. You give it a task. The model reads everything in its context and decides on one step, usually a tool call: read a file, run a test, search. The tool's result is added to the context, and the model decides again. It stops when it thinks the task is done. ReAct described this interleaving of reasoning and acting in 2022, and Anthropic's "Building effective agents" post from December 2024 separates fixed workflows from agents that pick their own steps. Everything later in this talk is a loop wrapped around this one.

---

<!-- .slide: id="what-a-harness-is" -->

## What a harness is

Everything around the model that shapes what it does:

- Context files with standing instructions, such as `CLAUDE.md` or `AGENTS.md`
- Tools and MCP servers it may call, and permissions on each
- Skills and commands for repeated procedures
- Hooks and scripts that check or block an action in code
- Tests and checks that decide whether the work is done

<p class="lead">The model is rented. The harness is the part you own and improve.</p>

Note:
About 1.5 minutes. Claude Code, Codex and similar clients ship a default harness. When you add a context file, a hook or a custom command, you are editing the harness. The part that matters for this talk is the last line on the slide: the tests and checks. They turn "the agent says it is done" into something you can measure. The companion site has a full section on each of these parts if you want the detail.

---

<!-- .slide: id="chat-to-harness" -->

## From chat to a customized harness

| Stage | What you do | Who checks the work |
|---|---|---|
| Chat or desktop app | Paste code, copy answers back | You, by reading |
| CLI agent with defaults | The agent edits files and runs commands | You, plus whatever tests exist |
| Customized harness | Rules, hooks, tests, goals and review set up once | Code checks first, then you |
| Eval-driven loop | A task set and graders score every change | Graders every round, you at checkpoints |

Note:
About 1.5 minutes. Most people stop at the second row. Each row moves some of the checking from your eyes into something that runs every time. The last row is the subject of this talk: once the checks can score the output, you can let the agent try a change, score it, and keep it only if the score improved. You stay in the loop, but at checkpoints instead of on every step.

---

<!-- .slide: id="first-steps" -->

## Three changes worth making this week

1. Write a short context file: how to build, how to test, what never to touch
2. Make the agent run the tests before it says it is done, with a hook or a checklist it must follow
3. Keep a small list of real tasks with known good answers, and rerun them after each harness change

<p class="small">The third item is the seed of an eval set. The rest of the talk grows it into a loop.</p>

Note:
About 1 minute. This closes the on-ramp. The first change saves you repeating yourself. The second moves "did it work" from your judgment to a test. The third is the important one: ten real tasks with known good outcomes is already an eval set. Hamel Husain's "Your AI Product Needs Evals" makes the case that most teams should start this small and look at their own data before reaching for a framework.
