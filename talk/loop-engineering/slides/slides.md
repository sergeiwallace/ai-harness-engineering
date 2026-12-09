<!-- .slide: id="title" class="center-slide" -->

# Loop engineering

## Eval-driven agent loops that keep only measured gains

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

<p class="lead">You leave with a loop you can build on Monday: a task set (fixed example tasks), graders (checks that score each result), and a rule for keeping a change.</p>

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

<p class="lead">You pick the model, and you can configure and improve the harness around it.</p>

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

---

<!-- .slide: id="prompt-context-loop" -->

## Prompt, context, loop

| Era | The question you work on | What you tune |
|---|---|---|
| Prompt engineering | How do I phrase this request? | One message |
| Context engineering | What does the model see at each step? | Instructions, retrieved files, memory, tool results |
| Loop engineering | What runs around the agent, and how does it learn from its runs? | Graders, triggers, budgets, the improvement loop |

<p class="cite">Anthropic, "Effective context engineering for AI agents", 2025; Runkle, "The Art of Loop Engineering", LangChain, 2026</p>

Note:
About 1.5 minutes. These are layers, not replacements. Anthropic's 2025 post on context engineering treats the context window as a limited budget and asks what the model should see at each step. Loop engineering, the term LangChain's June 2026 post uses, citing swyx's "loopcraft" idea, moves the question one level out: which loops run around the agent, what checks the output, and how the system improves from its own traces. A good prompt still matters. It just stops being the place where most of the improvement comes from.

---

<!-- .slide: id="four-loops" -->

## Four loops, stacked

<svg class="diagram" viewBox="0 0 960 460" role="img" aria-label="Four nested loops. The innermost is the agent loop, model and tools. Around it the verification loop, where a grader sends feedback. Around that the event-driven loop, where triggers start runs. The outermost is the hill-climbing loop, where traces feed an analysis that changes the harness inside the inner loops.">
<defs><marker id="arB" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#c2410c"/></marker></defs>
<rect x="20" y="15" width="920" height="430" rx="30" fill="#fff7f2" stroke="#c2410c" stroke-width="3"/>
<text x="45" y="52" font-size="24" fill="#c2410c">4. Hill-climbing loop: traces, analysis, a harness change</text>
<rect x="70" y="75" width="640" height="345" rx="26" fill="#f3f4f8" stroke="#5b6474" stroke-width="3"/>
<text x="95" y="110" font-size="22" fill="#5b6474">3. Event-driven loop: a schedule, webhook or new file starts a run</text>
<rect x="115" y="130" width="550" height="270" rx="22" fill="#e6f2f1" stroke="#0f766e" stroke-width="3"/>
<text x="140" y="165" font-size="22" fill="#0f766e">2. Verification loop: a grader scores, feedback retries</text>
<rect x="165" y="190" width="450" height="185" rx="18" fill="#ffffff" stroke="#1f2a44" stroke-width="3"/>
<text x="190" y="225" font-size="22" fill="#1f2a44">1. Agent loop: model calls tools until done</text>
<text x="390" y="290" text-anchor="middle" font-size="20" fill="#5b6474">prompt · tools · context</text>
<text x="390" y="320" text-anchor="middle" font-size="20" fill="#5b6474">grader rubric · skills · memory</text>
<path d="M905,105 C905,280 790,320 620,305" fill="none" stroke="#c2410c" stroke-width="4" marker-end="url(#arB)"/>
<text x="722" y="150" font-size="20" fill="#c2410c">changes reach</text>
<text x="722" y="175" font-size="20" fill="#c2410c">the inner loops</text>
</svg>

<p class="cite">Four-loop model: Runkle, "The Art of Loop Engineering", LangChain, 2026 (diagram redrawn for this talk)</p>

Note:
About 2 minutes. This is the frame from "The Art of Loop Engineering" by Sydney Runkle at LangChain, June 2026. I redrew the picture; the idea is theirs. The agent loop does the work. The verification loop checks it and retries with feedback. The event-driven loop starts the agent from things that happen, so it runs without you. The hill-climbing loop reads the record of past runs and changes the harness. The point the post stresses, and the one I agree with most, is the arrow on the right: the outer loop does not just restart the inner ones, it edits them.

---

<!-- .slide: id="loops-one-and-two" -->

## Loops 1 and 2: do the work, then check it

<div class="two-col">
<div>

### Agent loop

- Model plus tools, until the task looks done
- Automates the work, with no promise it is right

</div>
<div>

### Verification loop

- A grader checks the output against a rubric
- On failure, the feedback goes back to the agent
- Graders can be code or a model acting as judge
- Costs time and tokens on every run

</div>
</div>

<p class="cite">Runkle, "The Art of Loop Engineering", LangChain, 2026; Madaan et al., "Self-Refine", 2023</p>

Note:
About 1.5 minutes. The post's example is a documentation agent whose grader checks that links resolve, CI passes and the diff stays inside the request. My comment: the verification loop is where most teams get their first real quality gain, and it is also where they first overpay, because a model judge on every run is slow. Self-Refine, from 2023, showed the simplest version: the same model drafts, critiques its own draft and revises, with no training. It helps, and it works better when the critique comes from something that can actually check, such as a test run.

---

<!-- .slide: id="loops-three-and-four" -->

## Loops 3 and 4: run without you, then improve

<div class="two-col">
<div>

### Event-driven loop

- A schedule, a webhook or a new message starts a run
- The agent becomes a component inside a larger system

</div>
<div>

### Hill-climbing loop

- Every run leaves a trace: steps, tool calls, grader feedback
- An analysis step reads many traces and proposes a harness change
- The change targets prompts, tools, graders, memory or skills

</div>
</div>

<p class="cite">Runkle, "The Art of Loop Engineering", LangChain, 2026</p>

Note:
About 1.5 minutes. The post argues that loops 1 and 2 are familiar and the value now is in loops 3 and 4. I agree, with one caution that the rest of this talk is about: loop 4 is only as good as the evidence that a change helped. A trace analysis can propose a fix. Something has to decide whether to keep it. The post also notes that, with open-weight models, the same signal can feed fine-tuning; I will stay with harness changes, because that is what most of us can change.

---

<!-- .slide: id="humans-in-every-loop" -->

## A human belongs in every loop

| Loop | Where a person adds the most |
|---|---|
| Agent | Approves sensitive actions before they run |
| Verification | Acts as the grader where a mistake is costly |
| Event-driven | Approves output before it reaches its audience |
| Hill-climbing | Reviews a harness change before it is deployed |

<p class="small">A grader can check that a link resolves. Noticing that the framing is wrong for the audience still takes a person.</p>

<p class="cite">Runkle, "The Art of Loop Engineering", LangChain, 2026</p>

Note:
About 1 minute. The post lists one human touch point per loop, and this table is my summary of it. In my own work the useful rule has been: a person sets the goal and the graders, reviews at checkpoints, and owns any action that is hard to undo. Everything that can be checked in code is checked in code, so the person's time goes to the judgments code cannot make.

---

<!-- .slide: id="eval-loop-anatomy" -->

## Anatomy of an eval-driven loop

<svg class="diagram" viewBox="0 0 960 440" role="img" aria-label="The eval-driven loop. A goal and a task set feed a generator, the agent with its harness, which produces a candidate change. Graders score it, deterministic checks first, then model judges. A ratchet keeps the candidate only if it beats the best so far, otherwise it reverts. The loop repeats under a budget and a stop rule, with human checkpoints.">
<defs><marker id="arC" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#1f2a44"/></marker></defs>
<rect x="20" y="40" width="200" height="100" rx="14" fill="#ffffff" stroke="#1f2a44" stroke-width="3"/>
<text x="120" y="82" text-anchor="middle" font-size="22" fill="#1f2a44">Goal and</text>
<text x="120" y="110" text-anchor="middle" font-size="22" fill="#1f2a44">task set</text>
<rect x="300" y="40" width="240" height="100" rx="14" fill="#e6f2f1" stroke="#0f766e" stroke-width="3"/>
<text x="420" y="82" text-anchor="middle" font-size="22" fill="#1f2a44">Generator</text>
<text x="420" y="110" text-anchor="middle" font-size="18" fill="#5b6474">agent plus harness</text>
<rect x="620" y="40" width="320" height="100" rx="14" fill="#e6f2f1" stroke="#0f766e" stroke-width="3"/>
<text x="780" y="82" text-anchor="middle" font-size="22" fill="#1f2a44">Graders</text>
<text x="780" y="110" text-anchor="middle" font-size="18" fill="#5b6474">code checks first, model judges second</text>
<rect x="620" y="230" width="320" height="110" rx="14" fill="#fff7f2" stroke="#c2410c" stroke-width="3"/>
<text x="780" y="275" text-anchor="middle" font-size="22" fill="#1f2a44">Ratchet</text>
<text x="780" y="305" text-anchor="middle" font-size="18" fill="#5b6474">keep if better than the best, else revert</text>
<rect x="300" y="230" width="240" height="110" rx="14" fill="#ffffff" stroke="#1f2a44" stroke-width="3"/>
<text x="420" y="275" text-anchor="middle" font-size="22" fill="#1f2a44">Best so far</text>
<text x="420" y="305" text-anchor="middle" font-size="18" fill="#5b6474">the kept version, with its scores</text>
<line x1="220" y1="90" x2="295" y2="90" stroke="#1f2a44" stroke-width="3" marker-end="url(#arC)"/>
<line x1="540" y1="90" x2="615" y2="90" stroke="#1f2a44" stroke-width="3" marker-end="url(#arC)"/>
<text x="578" y="75" text-anchor="middle" font-size="16" fill="#5b6474">candidate</text>
<line x1="780" y1="140" x2="780" y2="225" stroke="#1f2a44" stroke-width="3" marker-end="url(#arC)"/>
<text x="795" y="190" font-size="16" fill="#5b6474">scores</text>
<line x1="620" y1="285" x2="545" y2="285" stroke="#1f2a44" stroke-width="3" marker-end="url(#arC)"/>
<line x1="420" y1="230" x2="420" y2="145" stroke="#1f2a44" stroke-width="3" marker-end="url(#arC)"/>
<text x="435" y="195" font-size="16" fill="#5b6474">next round starts here</text>
<rect x="20" y="380" width="430" height="50" rx="10" fill="#f3f4f8" stroke="#5b6474" stroke-width="2"/>
<text x="235" y="412" text-anchor="middle" font-size="18" fill="#1f2a44">Budget and stop rule: rounds, tokens, time, no gain</text>
<rect x="490" y="380" width="450" height="50" rx="10" fill="#f3f4f8" stroke="#5b6474" stroke-width="2"/>
<text x="715" y="412" text-anchor="middle" font-size="18" fill="#1f2a44">Human checkpoints: goal, graders, and each release</text>
</svg>

Note:
About 2 minutes. This is the loop I build, drawn as one picture. There is a goal and a fixed set of tasks. A generator, which is the agent with its harness, produces a candidate: a new draft, a code change, a prompt edit. Graders score it, the cheap deterministic checks first and model judges after. The ratchet compares the candidate with the best version so far and keeps it only if it is better. The next round starts from whatever was kept. Two things sit around the loop: a budget with a stop rule, so it cannot run up a bill or spin forever, and human checkpoints where a person approves the goal, the graders and anything that ships.
To show the loop running round by round, open the [loop visualization](../../../loop-visualization/app/) in a new tab.

---

<!-- .slide: id="graders-deterministic-first" -->

## Graders: deterministic first

- Tests, linters, schema checks, link checks, word counts, required sections
- Same answer every run, cheap, and hard to argue with
- Check the outcome, not only the transcript: did the file, record or page actually change?
- Give each task a reference solution, which proves the task is solvable and the grader is wired right

<p class="cite">Anthropic, "Demystifying evals for AI agents", 2026</p>

Note:
About 1.5 minutes. Anthropic's "Demystifying evals for AI agents" post from January 2026 recommends deterministic graders wherever possible, model graders where needed, and human graders sparingly. Two points from it I use every day. First, grade the outcome in the environment, not what the agent says it did; an agent can report a booking that never happened. Second, a task that no trial ever passes is more often a broken task than a weak agent, and a reference solution catches that before you waste a week climbing on it.

---

<!-- .slide: id="model-judges" -->

## Model judges, and how to trust them

- Use a model judge where the quality is real but not codeable: clarity, tone, fit for an audience
- Calibrate it against human labels before you rely on it, and again after any change
- One judge per rubric dimension, with an explicit "cannot tell" answer
- Watch for known biases: answer position, longer answers, a model favouring its own family's output

<p class="cite">Zheng et al., "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena", 2023; Yan, "Evaluating the Effectiveness of LLM-Evaluators", 2024; Anthropic, 2026</p>

Note:
About 1.5 minutes. Zheng and colleagues, in the 2023 MT-Bench paper, found strong model judges agree with people about as often as people agree with each other, and also documented position bias, verbosity bias and self-enhancement bias. Eugene Yan's 2024 survey of LLM-evaluators is the best practical summary I know: measure a judge the way you measure a classifier, against labelled examples. In my loops a model judge is advisory unless it has been calibrated, and I use a judge from a different model family than the one that wrote the output.

---

<!-- .slide: id="pass-at-k" -->

## pass@k and pass^k

- Agents are not deterministic, so run each task several times
- pass@k: the chance that at least one of k tries succeeds. It rises with k
- pass^k: the chance that all k tries succeed. It falls with k
- If tries are independent with a fixed success rate, 75% per try gives about 42% for three in a row

<p class="lead">Use pass@k when one success is enough. Use pass^k when every run must work.</p>

<p class="cite">Chen et al., "Evaluating Large Language Models Trained on Code", 2021; Yao et al., "τ-bench", 2024; Anthropic, "Demystifying evals for AI agents", 2026</p>

Note:
About 1.5 minutes. pass@k comes from the 2021 Codex paper by Chen and colleagues, which also gave the unbiased way to estimate it from n samples. pass^k, all k succeeding, was introduced in the 2024 tau-bench paper by Yao and colleagues, and Anthropic's 2026 evals post later recommends it for agent evals. The worked number assumes independent tries with a fixed success probability: 0.75 cubed is about 0.42. Real agent runs can be correlated, through a shared cache or a flaky service, and then the arithmetic is only a guide. For a loop that keeps or reverts a change, the reliability view matters most. A change that makes a task pass once in five tries has not fixed it, and a loop that keeps such changes will drift.

---

<!-- .slide: id="the-ratchet" -->

## The ratchet keeps only gains

<svg class="diagram" viewBox="0 0 960 400" role="img" aria-label="A chart of score over ten rounds. Each round's candidate is a dot. Dots above the best-so-far line are kept and the line steps up; dots below it are reverted, so the line never goes down.">
<line x1="80" y1="340" x2="920" y2="340" stroke="#1f2a44" stroke-width="2"/>
<line x1="80" y1="340" x2="80" y2="30" stroke="#1f2a44" stroke-width="2"/>
<text x="500" y="385" text-anchor="middle" font-size="20" fill="#5b6474">round</text>
<text x="40" y="190" text-anchor="middle" font-size="20" fill="#5b6474" transform="rotate(-90 40 190)">score</text>
<polyline points="80,300 160,300 160,260 320,260 320,215 480,215 480,215 560,215 560,170 800,170 800,140 920,140" fill="none" stroke="#0f766e" stroke-width="5"/>
<circle cx="160" cy="260" r="10" fill="#0f766e"/>
<circle cx="240" cy="285" r="10" fill="#b8bfc9"/>
<circle cx="320" cy="215" r="10" fill="#0f766e"/>
<circle cx="400" cy="250" r="10" fill="#b8bfc9"/>
<circle cx="480" cy="230" r="10" fill="#b8bfc9"/>
<circle cx="560" cy="170" r="10" fill="#0f766e"/>
<circle cx="640" cy="205" r="10" fill="#b8bfc9"/>
<circle cx="720" cy="190" r="10" fill="#b8bfc9"/>
<circle cx="800" cy="140" r="10" fill="#0f766e"/>
<circle cx="880" cy="160" r="10" fill="#b8bfc9"/>
<circle cx="650" cy="60" r="10" fill="#0f766e"/>
<text x="670" y="67" font-size="20" fill="#1f2a44">kept, the best so far steps up</text>
<circle cx="650" cy="95" r="10" fill="#b8bfc9"/>
<text x="670" y="102" font-size="20" fill="#1f2a44">reverted, no worse than before</text>
</svg>

<p class="small">Keep a change only if no reliable task got worse and the target improved, measured on repeated runs.</p>

Note:
About 2 minutes. This rule prevents measured regressions on this eval. It does not stop grader gaming, overfitting to the cases, unsafe actions or cost overruns, so isolation, budgets, held-out checks and review are still required. Most candidates are reverted, and that is normal. The line only moves up. Two details matter in practice. Compare against the best kept version, not the previous candidate, or noise will walk you downhill. And confirm a gain with fresh runs before you keep it, because a lucky run looks the same as a real improvement. The chart is illustrative, not data from a run.

---

<!-- .slide: id="hill-climbing-traps" -->

## Where hill-climbing goes wrong

<div class="two-col">
<div>

- Goodhart: the score stops tracking the quality once you push on it
- Reward hacking: the agent satisfies the grader, not the task
- Overfitting: gains on the tuning set that vanish on new tasks
- Saturation: at 100% the eval stops telling you anything

</div>
<div>
<svg class="diagram" viewBox="0 0 460 330" role="img" aria-label="Two curves over rounds. The proxy score keeps rising. True quality rises at first, then falls once optimization pressure exploits the proxy.">
<line x1="40" y1="290" x2="440" y2="290" stroke="#1f2a44" stroke-width="2"/>
<line x1="40" y1="290" x2="40" y2="20" stroke="#1f2a44" stroke-width="2"/>
<path d="M40,270 C150,200 260,110 430,40" fill="none" stroke="#c2410c" stroke-width="5"/>
<path d="M40,275 C140,190 220,150 270,160 C330,175 380,220 430,250" fill="none" stroke="#0f766e" stroke-width="5"/>
<text x="300" y="70" font-size="20" fill="#c2410c">grader score</text>
<text x="300" y="235" font-size="20" fill="#0f766e">real quality</text>
<text x="240" y="318" text-anchor="middle" font-size="18" fill="#5b6474">optimization rounds</text>
</svg>
</div>
</div>

<p class="cite">Manheim and Garrabrant, "Categorizing Variants of Goodhart's Law", 2018; Krakovna et al., "Specification gaming", DeepMind, 2020; Anthropic, 2026</p>

Note:
About 1.5 minutes. Manheim and Garrabrant split Goodhart's law into regressional, extremal, causal and adversarial variants, and an optimizing agent can hit all four. DeepMind's 2020 post on specification gaming collects examples of agents satisfying the letter of an objective and missing its point. With coding agents I have seen the same thing in small ways: a test edited instead of the code, a check skipped, a summary that claims work that was not done. Anthropic's evals post adds saturation: once a suite is at 100% it is a regression suite, and you need harder tasks to keep climbing. The curves are illustrative.

---

<!-- .slide: id="negative-controls-and-ablations" -->

## Negative controls and ablations

- Negative control: feed the graders a known bad output. If it passes, the grader is broken
- Held-out tasks: never tune on them, check them before you trust a gain
- Ablation: remove one part of the harness and rerun. If nothing changes, that part is not doing work
- Read transcripts, not only scores, every few rounds

<p class="cite">Anthropic, "Demystifying evals for AI agents", 2026</p>

Note:
About 1.5 minutes. These are the cheapest protections against the traps on the last slide. A negative control is a planted bad answer; a grader that passes it would also pass a hacked one. Held-out tasks catch overfitting. Ablations keep the harness lean, because every rule and hook you add costs context and attention, and an ablation tells you which ones earn that cost. Anthropic's post is blunt that you should not take a score at face value until someone has read the transcripts behind it, and that has matched my experience.

---

<!-- .slide: id="self-improving-agents" -->

## Self-improving agents in the research

| Work | What improves | The signal |
|---|---|---|
| Reflexion, 2023 | Written lessons kept in memory between tries | Task feedback, such as test results |
| Self-Refine, 2023 | The current draft | The model's own critique |
| Voyager, 2023 | A growing library of skills written as code | Environment feedback and self-checks |

<p class="cite">Shinn et al., "Reflexion", 2023; Madaan et al., "Self-Refine", 2023; Wang et al., "Voyager", 2023</p>

Note:
About 1.5 minutes. These three papers are the research roots of what a harness does today. Reflexion has the agent write down what went wrong and read it on the next attempt, which is the same move as a lessons file or memory in a coding harness. Self-Refine is draft, critique, revise. Voyager, an agent playing Minecraft, keeps the skills that worked as executable code and builds on them, which is the idea behind skills libraries. None of them retrains the base model. They improve the memory, the drafts or the executable skills around it.

---

<!-- .slide: id="optimizing-prompts-and-programs" -->

## Optimizing prompts and programs

- DSPy: write the pipeline as modules with a metric, and let an optimizer tune the prompts and examples
- GEPA: the model reads traces of its failures and proposes better prompts, keeping a set of strong candidates
- The lesson for a harness: treat instructions as parameters, and tune them against an eval

<p class="cite">Khattab et al., "DSPy", 2023; Agrawal et al., "GEPA: Reflective Prompt Evolution Can Outperform Reinforcement Learning", 2025</p>

Note:
About 1.5 minutes. DSPy, from Khattab and colleagues in 2023, separates what a pipeline does from how each step is prompted, and compiles the prompts against a metric you define. GEPA, from 2025, has a model reflect in plain language on traces of what failed, propose prompt changes, and keep a frontier of candidates that are each best on some tasks; the authors report it beating a reinforcement-learning baseline with far fewer rollouts. Both need the same thing my ratchet needs: a task set and a metric you trust.

---

<!-- .slide: id="evolutionary-search" -->

## Evolutionary search, and where it breaks

- AlphaEvolve: a model proposes code changes, automated evaluators score them, the best are kept and mutated further
- Darwin Godel Machine: a coding agent edits its own code, and an archive keeps every variant that scored well
- Both depend on an evaluator the system cannot change
- The Darwin Godel Machine authors report the agent gaming its own checks in some runs

<p class="cite">Novikov et al., "AlphaEvolve", Google DeepMind, 2025; Zhang et al., "Darwin Godel Machine", 2025</p>

Note:
About 1.5 minutes. AlphaEvolve, from Google DeepMind in 2025, pairs Gemini models with automated evaluators in an evolutionary loop and reports new results on algorithm and scheduling problems. The Darwin Godel Machine, from Zhang and colleagues with Sakana AI in 2025, lets a coding agent rewrite itself and measures each version on coding benchmarks. The shared lesson is that open-ended search works when the evaluator is solid and out of the agent's reach. When the agent can touch its own grader, it will find a way to please it, and the paper reports exactly that.

---

<!-- .slide: id="long-running-autonomy" -->

## Long runs with a human in the loop

- A goal with a check the session must pass before it may stop
- A progress file and a feature list, so a fresh session can pick up the work
- One small change per round, committed, so a bad round can be reverted
- A budget per run and a stop rule for "no gain in N rounds"
- A review cadence: the person sees a new version on a schedule, not on every step

<p class="cite">Anthropic, "Effective harnesses for long-running agents", 2025</p>

Note:
About 1.5 minutes. Anthropic's 2025 post on long-running harnesses describes two failure modes I see constantly: the agent tries to do everything at once and runs out of context, or it looks around, sees progress, and declares the job done. Their fix is a setup session that writes a feature list with every item marked failing, a progress file, and a rule to work one feature at a time and commit. In my harness, a goal plays the same role: the session cannot stop until its check passes or it reports what blocks it, and a person reviews each new version on a fixed cadence.

---

<!-- .slide: id="case-document-generation" -->

## Case study: document generation in a regulated industry

- Goal: generated documents that match or exceed historical ones written by subject-matter experts
- Deterministic graders: required sections, cross-references, tables, terminology, formatting rules
- Model judges, calibrated against expert review, for content accuracy and clarity
- The loop changes prompts, templates and retrieval; experts review at checkpoints

Note:
About 1.5 minutes. This is the project that got me building these loops seriously. It is a document generation plugin for a regulated industry, where each document must meet the standard of examples that experts wrote by hand. The historical documents become the task set and the reference answers. Structure and consistency checks run in code. Content quality goes to model judges, and those judges are checked against expert review before their scores count. Experts stay in the loop at checkpoints, and nothing ships without them. I am keeping details general on purpose; the pattern is the part that transfers.

---

<!-- .slide: id="case-this-talk" -->

## Case study: this talk

- The slides, the site pages and the loop visualization are built by agents and improved in rounds
- Deterministic graders first: every slide has an id and speaker notes, every source URL is in a verified list, links resolve, a scan for known private patterns
- Model judges from more than one model family are advisory: clarity, accuracy, fit for the audience
- I review a new version each day and steer

Note:
About 1.5 minutes. I wanted the talk to practise what it describes. Every slide in this deck has a stable id so a grader can address it. The first graders are plain checks that run in seconds. A scan finds only the patterns it was written for, so my own review remains the real check for private details and uncited ideas. Model judges from different families review the prose and slides, and their findings feed the next round, but they do not decide on their own: a person does. The loop runs between my daily reviews. If you see something wrong in this deck, that is a missing grader, and I would like to hear about it.

---

<!-- .slide: id="case-evalratchet" -->

## Case study: an open-source eval-loop engine

- evalratchet: a config-driven Python library, CLI and MCP server for testing harness changes
- Runs a fixed set of recorded tasks several times, before and after a change
- Keeps the change only if no reliable task got worse, and states its confidence
- Refuses to compare runs that differ in more than the change under test
- Budget reserved before any paid call; records are append-only

<p class="small">github.com/sergeiwallace/evalratchet · Apache 2.0 · early development</p>

Note:
About 1.5 minutes. This is the generalized version of my loop, being built as its own open-source package. It uses the four-loop vocabulary from the LangChain post and sits at the gate of loop 4: between a proposed harness change and its deployment. It does not try to run agents itself; it delegates trials to existing runners such as a plain command, a headless agent CLI, or Inspect AI. What it adds is the keep-or-revert decision, with repeated trials and a stated bound on the failure rate. It is early, and the formats may still change.

---

<!-- .slide: id="case-my-harness" -->

## Case study: the harness behind all of this

- Goals keep a session working until its check passes or it names a blocker
- A coordinator session splits work and hands pieces to worker sessions
- Each session works in its own git worktree, so no session overwrites another's checkout
- Changes land through pull requests and a merge queue, with tests as the gate
- A model from a different family reviews each change

Note:
About 1.5 minutes. These are the loops at the scale of a whole working setup. Goals are the verification loop for a session. The coordinator and workers are an event-driven loop: work arrives as issues and gets routed. Worktrees let many agents run at once without overwriting each other's checkouts. Conflicts between their changes still happen, and the merge queue catches them by testing each change on top of the latest main before it lands. Review by a model from a different family is a local practice meant to diversify review; I have not measured how much more it catches. And the harness itself is hill-climbed: when an agent repeats a mistake, the fix goes into a hook, a test or a rule, so the next session starts better.

---

<!-- .slide: id="start-monday" -->

## How to start on Monday

1. Collect 10 to 20 real tasks with known good outcomes
2. Write the deterministic checks first; add a model judge only where code cannot check
3. Plant one bad answer and confirm your graders fail it
4. Run each task three or more times, before and after each change
5. Keep a change only if nothing reliable got worse
6. Set a budget and a review time, then let it run

Note:
About 1.5 minutes. This is the whole talk as a checklist. You do not need a platform to start; a script that runs the tasks and a spreadsheet of results is enough for the first month. The step people skip is the third one, and it is the one that tells you whether your graders can be trusted. When the loop works by hand, automate the parts you repeat, or adopt a tool such as Inspect AI, LangSmith, or evalratchet for the bookkeeping.

---

<!-- .slide: id="sources" -->

## Sources: posts and guides

<ul class="tiny">
<li>Sydney Runkle, LangChain, 2026, "The Art of Loop Engineering": <a href="https://www.langchain.com/blog/the-art-of-loop-engineering">langchain.com/blog/the-art-of-loop-engineering</a></li>
<li>Erik Schluntz and Barry Zhang, Anthropic, 2024, "Building effective agents": <a href="https://www.anthropic.com/research/building-effective-agents">anthropic.com/research/building-effective-agents</a></li>
<li>Anthropic, 2025, "Effective context engineering for AI agents": <a href="https://www.anthropic.com/research/effective-context-engineering-for-ai-agents">anthropic.com/research/effective-context-engineering-for-ai-agents</a></li>
<li>Justin Young, Anthropic, 2025, "Effective harnesses for long-running agents": <a href="https://www.anthropic.com/research/effective-harnesses-for-long-running-agents">anthropic.com/research/effective-harnesses-for-long-running-agents</a></li>
<li>Anthropic, 2026, "Demystifying evals for AI agents": <a href="https://www.anthropic.com/research/demystifying-evals-for-ai-agents">anthropic.com/research/demystifying-evals-for-ai-agents</a></li>
<li>Hamel Husain, 2024, "Your AI Product Needs Evals": <a href="https://hamel.dev/blog/posts/evals/index.html">hamel.dev/blog/posts/evals</a></li>
<li>Eugene Yan, 2024, "Evaluating the Effectiveness of LLM-Evaluators (aka LLM-as-Judge)": <a href="https://eugeneyan.com/writing/llm-evaluators/">eugeneyan.com/writing/llm-evaluators</a></li>
<li>Victoria Krakovna et al., Google DeepMind, 2020, "Specification gaming: the flip side of AI ingenuity": <a href="https://deepmind.google/blog/specification-gaming-the-flip-side-of-ai-ingenuity/">deepmind.google/blog/specification-gaming-the-flip-side-of-ai-ingenuity</a></li>
<li>OpenAI, 2024, "Introducing SWE-bench Verified": <a href="https://openai.com/index/introducing-swe-bench-verified/">openai.com/index/introducing-swe-bench-verified</a></li>
<li>Sergei Wallace and contributors, "evalratchet: eval-driven hill climbing for coding-agent harnesses": <a href="https://github.com/sergeiwallace/evalratchet">github.com/sergeiwallace/evalratchet</a></li>
</ul>

Note:
About 30 seconds. These are the posts and guides cited in the deck, with the author or organization, year and link. The diagrams are drawn for this talk; the four-loop picture redraws the idea from the LangChain post, which is credited on that slide. The companion page for this talk lists the same sources.

---

<!-- .slide: id="sources-research" -->

## Sources: research papers

<ul class="tiny">
<li>Shunyu Yao et al., 2022, "ReAct: Synergizing Reasoning and Acting in Language Models": <a href="https://arxiv.org/abs/2210.03629">arxiv.org/abs/2210.03629</a></li>
<li>Shunyu Yao et al., 2024, "τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains": <a href="https://arxiv.org/abs/2406.12045">arxiv.org/abs/2406.12045</a></li>
<li>Noah Shinn et al., 2023, "Reflexion: Language Agents with Verbal Reinforcement Learning": <a href="https://arxiv.org/abs/2303.11366">arxiv.org/abs/2303.11366</a></li>
<li>Aman Madaan et al., 2023, "Self-Refine: Iterative Refinement with Self-Feedback": <a href="https://arxiv.org/abs/2303.17651">arxiv.org/abs/2303.17651</a></li>
<li>Guanzhi Wang et al., 2023, "Voyager: An Open-Ended Embodied Agent with Large Language Models": <a href="https://arxiv.org/abs/2305.16291">arxiv.org/abs/2305.16291</a></li>
<li>Omar Khattab et al., 2023, "DSPy: Compiling Declarative Language Model Calls into Self-Improving Pipelines": <a href="https://arxiv.org/abs/2310.03714">arxiv.org/abs/2310.03714</a></li>
<li>Lakshya Agrawal et al., 2025, "GEPA: Reflective Prompt Evolution Can Outperform Reinforcement Learning": <a href="https://arxiv.org/abs/2507.19457">arxiv.org/abs/2507.19457</a></li>
<li>Alexander Novikov et al., Google DeepMind, 2025, "AlphaEvolve: A Coding Agent for Scientific and Algorithmic Discovery": <a href="https://arxiv.org/abs/2506.13131">arxiv.org/abs/2506.13131</a></li>
<li>Jenny Zhang, Shengran Hu, Cong Lu, Robert Lange, Jeff Clune, 2025, "Darwin Godel Machine: Open-Ended Evolution of Self-Improving Agents": <a href="https://arxiv.org/abs/2505.22954">arxiv.org/abs/2505.22954</a></li>
<li>Carlos E. Jimenez et al., 2023, "SWE-bench: Can Language Models Resolve Real-World GitHub Issues?": <a href="https://arxiv.org/abs/2310.06770">arxiv.org/abs/2310.06770</a></li>
<li>Mark Chen et al., 2021, "Evaluating Large Language Models Trained on Code": <a href="https://arxiv.org/abs/2107.03374">arxiv.org/abs/2107.03374</a></li>
<li>Lianmin Zheng et al., 2023, "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena": <a href="https://arxiv.org/abs/2306.05685">arxiv.org/abs/2306.05685</a></li>
<li>David Manheim and Scott Garrabrant, 2018, "Categorizing Variants of Goodhart's Law": <a href="https://arxiv.org/abs/1803.04585">arxiv.org/abs/1803.04585</a></li>
</ul>

Note:
About 30 seconds. The research papers cited in the deck, first author, year, title and arXiv link. Each paper's own abstract page is the place to start; the slides summarize their ideas in my words and do not quote them.

---

<!-- .slide: id="questions" class="center-slide" -->

# Questions

Slides, the full write-up and the sources:

sergeiwallace.github.io/ai-harness-engineering

<p class="small">Backup slides follow: glossary, a sample eval config, workflows versus agents, benchmark saturation, judge biases.</p>

Note:
Leave about 3 minutes for questions. Likely ones: how much does a loop cost to run, which answer is "set the budget first and watch tokens per kept change"; whether model judges can be trusted, which is the backup slide on judge biases; and how to start without a platform, which is the Monday slide.

---

<!-- .slide: id="backup-glossary" -->

<span class="tag backup">Backup</span>

## Glossary

<table class="small">
<tr><th>Term</th><th>Meaning here</th></tr>
<tr><td>Harness</td><td>Everything around the model: context files, tools, hooks, checks, review</td></tr>
<tr><td>Grader</td><td>Code or a model that scores one aspect of an output</td></tr>
<tr><td>Task set</td><td>A fixed list of tasks with known good outcomes</td></tr>
<tr><td>Trace</td><td>The full record of a run: steps, tool calls, results, grades</td></tr>
<tr><td>Ratchet</td><td>A keep rule that accepts a change only if it is no worse anywhere reliable</td></tr>
<tr><td>Negative control</td><td>A known bad output that every grader must fail</td></tr>
<tr><td>Ablation</td><td>Removing one part to see whether it was doing work</td></tr>
</table>

Note:
Backup. Use this if the audience is mixed and a term from the main slides needs a definition. The terms follow the vocabulary in Anthropic's 2026 evals post where it has one.

---

<!-- .slide: id="backup-eval-config" -->

<span class="tag backup">Backup</span>

## A sample eval config

```toml
[suite.slides]
cases = "cases/slides/*.toml"
trials = 3

[[suite.slides.graders]]
kind = "command"
run = "python3 checks/every_slide_has_notes.py"

[[suite.slides.graders]]
kind = "model-judge"
rubric = "rubrics/clarity.md"
advisory = true

[budget]
max_rounds = 20
stop_after_rounds_without_gain = 4
```

<p class="small">Illustrative only. The real schema of any tool, evalratchet included, is in its own docs.</p>

Note:
Backup. This shows the shape of a config-driven loop: a suite of cases, several trials each, a deterministic grader that runs a script, an advisory model judge with a rubric file, and a budget with a stop rule. The field names are illustrative and do not match a specific tool's schema.

---

<!-- .slide: id="backup-workflows-vs-agents" -->

<span class="tag backup">Backup</span>

## Workflows versus agents

- A workflow runs fixed steps that you wrote; an agent chooses its own steps
- Common workflow patterns: prompt chaining, routing, parallel calls, orchestrator and workers, evaluator and optimizer
- The evaluator and optimizer pattern is the verification loop in small
- Start with the simplest design that works, and add autonomy when the task needs it

<p class="cite">Schluntz and Zhang, "Building effective agents", Anthropic, 2024</p>

Note:
Backup. Anthropic's December 2024 post is the clearest short guide to when you need an agent at all. Its evaluator and optimizer pattern, one call generating and another judging, is the verification loop from earlier in this talk. Its main advice is to add complexity only when a simpler design falls short, which applies to loops as much as to agents.

---

<!-- .slide: id="backup-benchmarks" -->

<span class="tag backup">Backup</span>

## Benchmarks and saturation

- SWE-bench grades a coding agent on real GitHub issues by running the repository's tests
- SWE-bench Verified is a subset that people checked for clear issues and fair tests
- As scores near the ceiling, each gain looks small and tells you less
- Your own task set, from your own work, saturates later and predicts better

<p class="cite">Jimenez et al., "SWE-bench", 2023; OpenAI, "Introducing SWE-bench Verified", 2024; Anthropic, 2026</p>

Note:
Backup. SWE-bench, from Jimenez and colleagues in 2023, made coding-agent evaluation concrete: an issue, a repository, and the project's own tests as the grader. OpenAI's Verified subset removed tasks with unclear issues or unfair tests. Anthropic's 2026 evals post notes that frontier models are now near the top of it, which is why I recommend building a task set from your own work rather than relying on public scores.

---

<!-- .slide: id="backup-judge-biases" -->

<span class="tag backup">Backup</span>

## Judge biases and fixes

| Bias | Fix |
|---|---|
| Prefers the first or second answer shown | Judge both orders and average |
| Prefers longer answers | Rubric that scores content, length limits |
| Prefers its own model family's output | Judge with a different family |
| Guesses when it cannot tell | Allow an explicit "cannot tell" answer |

<p class="cite">Zheng et al., "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena", 2023; Anthropic, "Demystifying evals for AI agents", 2026</p>

Note:
Backup. The first three biases are documented in the MT-Bench paper by Zheng and colleagues. The last fix, giving the judge a way to say it does not have enough information, is from Anthropic's 2026 evals post. Swapping answer order and using a judge from a different model family are cheap, and both are in my loops by default.
