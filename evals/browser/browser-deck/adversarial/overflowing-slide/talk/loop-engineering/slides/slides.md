<!-- .slide: id="title" class="center-slide" -->

# Self-Improving AI Loops: Hill-Climbing with Evals

## Eval-driven agent loops that keep only measured gains

Agentic dev-eval loops, hill-climbing (keeping only changes that raise a score) and self-improving systems, with a human in the loop

<p class="small">December 2026 · slides and the full write-up: sergeiwallace.github.io/ai-harness-engineering</p>

Note:
About 1 minute. This talk is about the loops we build around coding and writing agents. The main one measures the agent's output and keeps only the changes that make it better. The slides carry few words. The site has the long version of every point, with sources. I will show examples from my own work, in general terms. This deck is one of them: the same kind of loop improves it.

---

<!-- .slide: id="who-this-is-for" -->

## Who this is for

- You use a coding agent today, in a chat app, a desktop app or a terminal
- You want it to do longer work with less supervision
- You need a way to tell whether a change made it better or worse

- An extra point number 1 that the slide has no room for
- An extra point number 2 that the slide has no room for
- An extra point number 3 that the slide has no room for
- An extra point number 4 that the slide has no room for
- An extra point number 5 that the slide has no room for
- An extra point number 6 that the slide has no room for
- An extra point number 7 that the slide has no room for
- An extra point number 8 that the slide has no room for
- An extra point number 9 that the slide has no room for
- An extra point number 10 that the slide has no room for
- An extra point number 11 that the slide has no room for
- An extra point number 12 that the slide has no room for
- An extra point number 13 that the slide has no room for
- An extra point number 14 that the slide has no room for
- An extra point number 15 that the slide has no room for
- An extra point number 16 that the slide has no room for
- An extra point number 17 that the slide has no room for
- An extra point number 18 that the slide has no room for
- An extra point number 19 that the slide has no room for
- An extra point number 20 that the slide has no room for
- An extra point number 21 that the slide has no room for
- An extra point number 22 that the slide has no room for

<p class="lead">You leave with a loop you can build on Monday: a case set of fixed examples, graders that score each result, and a keep rule.</p>

Note:
About 1 minute. The main audience is intermediate: people who already run an agent on real work. An eval is a repeatable test that scores the agent's output. The next four slides are an on-ramp for people who use Claude Desktop or the Claude Code CLI as installed. They give you the vocabulary for the rest. If you maintain your own harness, they are a quick recap. The new material starts at the shift from prompt engineering to loop engineering.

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
<text x="450" y="214" text-anchor="middle" font-size="18" fill="#5b6474"><tspan x="450">reads its context,</tspan><tspan x="450" dy="22">picks the next step</tspan></text>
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
About 1.5 minutes. An agent is a model calling tools in a loop. You give it a task. The model reads its context, everything it can see, and picks one step. That is usually a tool call: read a file, run a test, search. The result goes back into the context, and the model decides again. It stops when it thinks the task is done. ReAct described this mix of reasoning and acting in 2022. Anthropic's December 2024 post separates fixed workflows from agents that pick their own steps. Everything later in this talk wraps a loop around this one.

---

<!-- .slide: id="what-a-harness-is" -->

## What a harness is

Everything around the model that shapes what it does:

- Context files with standing instructions, such as `CLAUDE.md` or `AGENTS.md`
- Tools and MCP servers (connectors to outside tools and data) it may call, and permissions on each
- Skills and commands for repeated procedures
- Hooks and scripts that check or block an action in code
- Tests and checks that decide whether the work is done

<p class="lead">You pick the model, and you can configure and improve the harness around it.</p>

Note:
About 1.5 minutes. Claude Code, Codex and similar clients ship a default harness. A hook is a script the client runs before or after an action. When you add a context file, a hook or a custom command, you are editing the harness. The last line matters most for this talk: the tests and checks. They turn "the agent says it is done" into something you can measure. The site has a section on each part.

---

<!-- .slide: id="chat-to-harness" -->

## From chat to a customized harness

| Stage | What you do | Who checks the work |
|---|---|---|
| Chat or desktop app | Paste code, copy answers back | You, by reading |
| CLI agent with defaults | The agent edits files and runs commands | You, plus whatever tests exist |
| Customized harness | Rules, hooks, tests, goals and review set up once | Code checks first, then you |
| Eval-driven loop | A case set and graders score every change | Graders every round, you at checkpoints |

Note:
About 1.5 minutes. Most people stop at the second row. Each row moves some checking from your eyes into something that runs every time. The last row is this talk's subject. Once checks can score the output, the agent can try a change, score it, and keep it only if the score improved. You stay in the loop, at checkpoints instead of every step.

---

<!-- .slide: id="manual-loop" -->

## A loop you can run by hand

1. Collect 10 real support tickets, and write the two facts a good summary must contain
2. Run your summary prompt on each one in a fresh chat, and mark it pass or fail: 6 of 10
3. Change one line of the prompt: "Always include the error code"
4. Run all 10 again in fresh chats: 9 of 10, and nothing that passed now fails, so keep it

<p class="small">That is a case set (fixed example inputs), a grader (you) and a keep rule. The rest of the talk automates each part.</p>

Note:
About 1 minute. This closes the on-ramp. You can do this today in a chat app. The ten tickets are the case set. You are the grader. The keep rule is "higher score, and nothing that passed now fails". A fresh chat per ticket stops earlier answers leaking into later ones. Hamel Husain's "Your AI Product Needs Evals" argues most teams should start this small, with their own data.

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
About 2 minutes. These are layers, not replacements. Anthropic's 2025 post treats the context window as a limited budget. It asks what the model should see at each step. LangChain's June 2026 post uses the term loop engineering, citing swyx's "loopcraft" idea. It moves the question one level out: which loops run, what checks the output, and how the system learns from its traces. A trace is the full record of one run. A good prompt still matters, but most of the improvement now comes from elsewhere.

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
About 1.5 minutes. This frame is from "The Art of Loop Engineering" by Sydney Runkle at LangChain, June 2026. I redrew the picture; the idea is theirs. The agent loop does the work. The verification loop checks it against a rubric, a scoring checklist, and retries with feedback. The event-driven loop starts runs from events, so it runs without you. The hill-climbing loop reads past traces and changes the harness. Note the arrow on the right. The outer loop does not just restart the inner ones; it edits them.

---

<!-- .slide: id="four-loops-example" -->

## One bug-fix agent, four loops

| Loop | What happens for one bug report |
|---|---|
| 1. Agent | The agent reads the report, edits the code and runs the tests |
| 2. Verification | A failing test sends its error back, and the agent tries again |
| 3. Event-driven | A new issue labeled "bug" starts the run, with nobody invoking it |
| 4. Hill-climbing | Each week, an analysis of failed traces (run records) proposes an instruction change, and an eval decides whether to keep it |

<p class="cite">Runkle, "The Art of Loop Engineering", LangChain, 2026; Madaan et al., "Self-Refine", 2023</p>

Note:
About 2 minutes. Here is one agent through all four loops. It is the same bug-fix agent the live demo uses later. Loops 1 and 2 are familiar: do the work, then check it. Self-Refine, from 2023, showed the simplest verification loop: draft, critique, revise. It works better when a test does the checking. The post argues the new value is in loops 3 and 4. My caution: loop 4 is only as good as the evidence that a change helped. Something has to decide whether to keep it. That decision is the rest of this talk.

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
About 1.5 minutes. The post lists one human touch point per loop; this table summarizes it. My own rule: a person sets the goal and the graders, reviews at checkpoints, and owns any action that is hard to undo. Everything checkable in code is checked in code. The person's time goes to the judgments code cannot make.

---

<!-- .slide: id="eval-loop-anatomy" -->

## Anatomy of an eval-driven loop

<svg class="diagram" viewBox="0 0 960 440" role="img" aria-label="The eval-driven loop. A goal and a case set feed a generator, the agent with its harness, which produces a candidate change. Graders score it, deterministic checks first, then model judges, then held-out cases and a negative control. A ratchet keeps the candidate only if it beats the best so far, otherwise it reverts. The loop repeats under a budget and a stop rule, with human checkpoints.">
<defs><marker id="arC" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#1f2a44"/></marker></defs>
<rect x="20" y="40" width="200" height="100" rx="14" fill="#ffffff" stroke="#1f2a44" stroke-width="3"/>
<text x="120" y="82" text-anchor="middle" font-size="22" fill="#1f2a44">Goal and</text>
<text x="120" y="110" text-anchor="middle" font-size="22" fill="#1f2a44">case set</text>
<rect x="300" y="40" width="240" height="100" rx="14" fill="#e6f2f1" stroke="#0f766e" stroke-width="3"/>
<text x="420" y="82" text-anchor="middle" font-size="22" fill="#1f2a44">Generator</text>
<text x="420" y="110" text-anchor="middle" font-size="18" fill="#5b6474">agent plus harness</text>
<rect x="620" y="40" width="320" height="112" rx="14" fill="#e6f2f1" stroke="#0f766e" stroke-width="3"/>
<text x="780" y="68" text-anchor="middle" font-size="22" fill="#1f2a44">Graders</text>
<text x="780" y="94" text-anchor="middle" font-size="16" fill="#5b6474"><tspan x="780">code checks, then model judges,</tspan><tspan x="780" dy="19">then held-out cases and a</tspan><tspan x="780" dy="19">negative control</tspan></text>
<rect x="620" y="230" width="320" height="110" rx="14" fill="#fff7f2" stroke="#c2410c" stroke-width="3"/>
<text x="780" y="275" text-anchor="middle" font-size="22" fill="#1f2a44">Ratchet</text>
<text x="780" y="302" text-anchor="middle" font-size="18" fill="#5b6474"><tspan x="780">keep if better than the best,</tspan><tspan x="780" dy="22">else revert</tspan></text>
<rect x="300" y="230" width="240" height="110" rx="14" fill="#ffffff" stroke="#1f2a44" stroke-width="3"/>
<text x="420" y="275" text-anchor="middle" font-size="22" fill="#1f2a44">Best so far</text>
<text x="420" y="302" text-anchor="middle" font-size="18" fill="#5b6474"><tspan x="420">the kept version,</tspan><tspan x="420" dy="22">with its scores</tspan></text>
<line x1="220" y1="90" x2="295" y2="90" stroke="#1f2a44" stroke-width="3" marker-end="url(#arC)"/>
<line x1="540" y1="90" x2="615" y2="90" stroke="#1f2a44" stroke-width="3" marker-end="url(#arC)"/>
<text x="578" y="75" text-anchor="middle" font-size="16" fill="#5b6474">candidate</text>
<line x1="780" y1="152" x2="780" y2="225" stroke="#1f2a44" stroke-width="3" marker-end="url(#arC)"/>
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
About 2 minutes. This is the loop I build, in one picture. There is a goal and a case set: fixed inputs with a known way to judge each output. The generator, the agent with its harness, produces a candidate: a draft, a code change, a prompt edit. Graders score it, cheap deterministic checks first and model judges after. Held-out cases and a negative control check the gain and the graders; later slides define both. The ratchet keeps the candidate only if it beats the best version so far. The next round starts from whatever was kept. A budget and stop rule stop it running up a bill. At human checkpoints a person approves the goal, the graders and anything that ships.
The live demo after the ratchet slide shows this loop running round by round.

---

<!-- .slide: id="graders-deterministic-first" -->

## Graders: deterministic first

- Tests, linters, schema checks, link checks, word counts, required sections
- Same answer every run, cheap, and hard to argue with
- Check the outcome, not only the transcript: did the file, record or page actually change?
- Give each task a reference solution, which proves the task is solvable and the grader is wired right

<p class="cite">Anthropic, "Demystifying evals for AI agents", 2026</p>

Note:
About 1.5 minutes. Anthropic's January 2026 evals post recommends deterministic graders wherever possible, model graders where needed, and human graders sparingly. I use two of its points every day. First, grade the outcome, not what the agent says it did. An agent can report a booking that never happened. Second, a task no trial ever passes is more often broken than hard. A reference solution catches that before you waste a week climbing on it.

---

<!-- .slide: id="model-judges" -->

## Model judges, and how to trust them

- Use a model judge where the quality is real but not codeable: clarity, tone, fit for an audience
- Calibrate it against human labels: count the failures it catches and the good outputs it passes
- One judge per rubric line (one item of the scoring checklist), with an explicit "cannot tell" answer
- Watch for known biases: answer position, longer answers, a model favoring its own family's output

<p class="cite">Zheng et al., "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena", 2023; Yan, "Evaluating the Effectiveness of LLM-Evaluators", 2024; Anthropic, 2026</p>

Note:
About 2 minutes. The 2023 MT-Bench paper by Zheng and colleagues found strong judges agree with people about as often as people agree with each other. It also documented position, length and self-preference biases. Eugene Yan's 2024 survey says to measure a judge like a classifier, against labeled examples. A worked example: 60 labeled outputs, 15 real failures, and the judge catches 12. Raw agreement can mislead. If 95 percent pass, a judge that passes everything agrees 95 percent and catches nothing. In my loops an uncalibrated judge is advisory. It also comes from a different model family than the writer.

---

<!-- .slide: id="pass-at-k" -->

## pass@k and pass^k

- Agents are not deterministic, so run each task several times
- pass@k: the chance that at least one of k tries succeeds
- pass^k: the chance that all k tries succeed

| Tries, k | pass@k at 75% per try | pass^k at 75% per try |
|---:|---:|---:|
| 1 | 75% | 75% |
| 3 | 98% | 42% |
| 5 | 99.9% | 24% |

<p class="lead">Use pass@k when one success is enough. Use pass^k when every run must work.</p>

<p class="cite">Chen et al., "Evaluating Large Language Models Trained on Code", 2021; Yao et al., "τ-bench", 2024; Anthropic, "Demystifying evals for AI agents", 2026</p>

Note:
About 1.5 minutes. pass@k comes from the 2021 Codex paper by Chen and colleagues. pass^k, all k succeeding, comes from the 2024 tau-bench paper by Yao and colleagues. Anthropic's 2026 evals post recommends it for agents. The table assumes independent tries at a fixed 75 percent. Real runs can be correlated, through a shared cache or a flaky service. Then the arithmetic is only a guide. For keep-or-revert, reliability matters most. A task that passes once in five tries is not fixed.

---

<!-- .slide: id="the-ratchet" -->

## The ratchet keeps only gains

<svg class="diagram" viewBox="0 0 960 400" role="img" aria-label="A chart of score over ten rounds. Each round's candidate is a dot. Kept dots step the best-so-far line up; reverted dots leave it flat, so the line never goes down. One reverted dot in round 5 sits above the line: its average was higher, but it broke a reliable case, so it was reverted.">
<line x1="80" y1="340" x2="920" y2="340" stroke="#1f2a44" stroke-width="2"/>
<line x1="80" y1="340" x2="80" y2="30" stroke="#1f2a44" stroke-width="2"/>
<text x="500" y="385" text-anchor="middle" font-size="20" fill="#5b6474">round</text>
<text x="40" y="190" text-anchor="middle" font-size="20" fill="#5b6474" transform="rotate(-90 40 190)">score</text>
<polyline points="80,300 160,300 160,260 320,260 320,215 480,215 560,215 560,170 800,170 800,140 920,140" fill="none" stroke="#0f766e" stroke-width="5"/>
<circle cx="160" cy="260" r="10" fill="#0f766e"/>
<circle cx="240" cy="285" r="10" fill="#b8bfc9"/>
<circle cx="320" cy="215" r="10" fill="#0f766e"/>
<circle cx="400" cy="250" r="10" fill="#b8bfc9"/>
<circle cx="480" cy="195" r="10" fill="#b8bfc9"/>
<line x1="480" y1="132" x2="480" y2="183" stroke="#5b6474" stroke-width="2" stroke-dasharray="4 4"/>
<text x="480" y="124" text-anchor="middle" font-size="16" fill="#1f2a44">higher average, broke a reliable case: reverted</text>
<circle cx="560" cy="170" r="10" fill="#0f766e"/>
<circle cx="640" cy="205" r="10" fill="#b8bfc9"/>
<circle cx="720" cy="190" r="10" fill="#b8bfc9"/>
<circle cx="800" cy="140" r="10" fill="#0f766e"/>
<circle cx="880" cy="160" r="10" fill="#b8bfc9"/>
<circle cx="650" cy="60" r="10" fill="#0f766e"/>
<text x="670" y="67" font-size="20" fill="#1f2a44">kept, the best so far steps up</text>
<circle cx="650" cy="95" r="10" fill="#b8bfc9"/>
<text x="670" y="102" font-size="20" fill="#1f2a44">reverted, the best so far stays</text>
</svg>

<p class="small">Keep a change only if no reliable case got worse and the target improved, measured on repeated runs.</p>

Note:
About 2.5 minutes. Most candidates are reverted, and that is normal. The line only moves up. Look at round 5: its average was higher, yet it broke a reliable case, so it was reverted. That is why the rule compares per case, not by average. Compare against the best kept version, not the last candidate, or noise walks you downhill. Confirm a gain with fresh runs, because a lucky run looks real. The rule blocks measured regressions only. It does not stop grader gaming, overfitting, unsafe actions or cost overruns. The chart is illustrative.

---

<!-- .slide: id="live-demo" -->

## Live demo: one loop, round by round

- [Open the loop visualization](../../../loop-visualization/app/)
- [Round 1: a general change, kept](../../../loop-visualization/app/#round-1-ratchet)
- [Round 2: an overfit change, reverted](../../../loop-visualization/app/#round-2-ratchet)

<p class="small">Each step has a caption. The arrow keys move one step; Space plays and pauses.</p>

Note:
About 2.5 minutes. Open the first link in a new tab. Step through Setup quickly: 40 cases, 10 held out, a baseline of 0.55. Stop at Round 1. The agent adds one instruction: run the tests before calling a fix done. The tests score 27 of 40. The judge rating is advisory. The held-out cases rise, and the ratchet keeps the change. Now jump to Round 2. The agent adds narrow rules keyed to seven error messages. The development score jumps to 0.85. The held-out cases fall from 7 to 4. The ratchet reverts it, and the agent gets only a revert notice. Point at the chart: the kept line never drops. End on the budget stop.

---

<!-- .slide: id="hill-climbing-traps" -->

## Where hill-climbing goes wrong

<div class="two-col">
<div>

- Goodhart's law: once a score becomes the target, it stops tracking the quality
- Reward hacking: the agent satisfies the grader, not the task
- Overfitting: gains on the development cases that vanish on new ones
- Saturation: at 100% the eval stops telling you anything

</div>
<div>
<svg class="diagram" viewBox="0 0 460 330" role="img" aria-label="Two curves over rounds. The proxy score keeps rising. True quality rises at first, then falls once optimization pressure exploits the proxy.">
<line x1="40" y1="290" x2="440" y2="290" stroke="#1f2a44" stroke-width="2"/>
<line x1="40" y1="290" x2="40" y2="20" stroke="#1f2a44" stroke-width="2"/>
<path d="M40,270 C150,200 260,110 430,40" fill="none" stroke="#c2410c" stroke-width="5"/>
<path d="M40,275 C140,190 220,150 270,160 C330,175 380,220 430,250" fill="none" stroke="#0f766e" stroke-width="5"/>
<text x="420" y="28" text-anchor="end" font-size="20" fill="#c2410c">grader score</text>
<text x="430" y="282" text-anchor="end" font-size="20" fill="#0f766e">real quality</text>
<text x="240" y="318" text-anchor="middle" font-size="18" fill="#5b6474">optimization rounds</text>
</svg>
</div>
</div>

<p class="cite">Manheim and Garrabrant, "Categorizing Variants of Goodhart's Law", 2018; Krakovna et al., "Specification gaming", DeepMind, 2020; Anthropic, 2026</p>

Note:
About 1.5 minutes. Manheim and Garrabrant split Goodhart's law into four variants, and an optimizing agent can hit all four. DeepMind's 2020 post on specification gaming collects agents meeting the letter of an objective and missing its point. Reward hacking with coding agents looks small: a test edited instead of the code, a check skipped, a summary claiming undone work. Overfitting is different: an honest change that only fits the cases it saw. Anthropic's evals post adds saturation. A suite at 100 percent is a regression suite, and you need harder cases. The curves are illustrative.

---

<!-- .slide: id="negative-controls-and-ablations" -->

## Negative controls and ablations

- Negative control: feed the graders a known bad output, such as a patch that deletes the failing test. If it passes, the grader is broken
- Null change: rerun the baseline unchanged. A "gain" here is noise
- Held-out cases: the agent never tunes on them, and they confirm a gain carries over
- Ablation: drop one rule and rerun. If the score holds, delete the rule
- Read transcripts, not only scores, every few rounds

<p class="cite">Anthropic, "Demystifying evals for AI agents", 2026</p>

Note:
About 2 minutes. These are the cheapest protections against the last slide's traps. A negative control is a planted bad answer. A grader that passes it would also pass a hacked one. The null change measures your noise floor. Held-out cases catch overfitting. Ablations keep the harness lean, because every rule costs context and attention. Anthropic's post says not to trust a score until someone reads the transcripts behind it. That matches my experience.

---

<!-- .slide: id="self-improving-agents" -->

## What self-improving systems change

| What improves | Examples | The signal |
|---|---|---|
| Memory | Reflexion, 2023: written lessons read on the next try | Task feedback, such as test results |
| Prompts | DSPy, 2023; GEPA, 2025: prompts tuned against a metric | A metric over a case set |
| Skills as code | Voyager, 2023: a growing library of working skills | Environment feedback |
| The agent's own code | AlphaEvolve, 2025; Darwin Gödel Machine, 2025 | Automated evaluators, benchmarks |

<p class="cite">Shinn et al., "Reflexion", 2023; Khattab et al., "DSPy", 2023; Agrawal et al., "GEPA", 2025; Wang et al., "Voyager", 2023; Novikov et al., "AlphaEvolve", 2025; Zhang et al., "Darwin Godel Machine", 2025</p>

Note:
About 1.5 minutes. None of these retrains the base model. They improve what sits around it. Reflexion writes down what went wrong, like a lessons file in a harness. DSPy and GEPA treat prompts as parameters tuned against a metric. GEPA has a model read failure traces and propose better prompts. Voyager keeps working skills as code, the idea behind skills libraries. The last row edits code, which is where the next slide's warning applies. Every row needs a case set and a metric you trust.

---

<!-- .slide: id="evolutionary-search" -->

## Open-ended search needs a sealed evaluator

- AlphaEvolve: a model proposes code changes, automated evaluators score them, and the best are kept and mutated
- Darwin Gödel Machine: a coding agent edits its own code, and an archive keeps variants that scored well
- Both work only while the evaluator is out of the agent's reach
- The Darwin Gödel Machine authors report the agent gaming its own checks in some runs

<p class="cite">Novikov et al., "AlphaEvolve", Google DeepMind, 2025; Zhang et al., "Darwin Godel Machine", 2025</p>

Note:
About 2 minutes. AlphaEvolve, from Google DeepMind in 2025, pairs Gemini models with automated evaluators. It reports new results on algorithm and scheduling problems. The Darwin Gödel Machine, from Zhang and colleagues with Sakana AI, lets a coding agent rewrite itself. The shared lesson: search works when the evaluator is solid and sealed off. When the agent can touch its grader, it finds a way to please it. The paper reports exactly that.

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
About 1 minute. Anthropic's 2025 post on long-running harnesses names two failures I see constantly. The agent tries everything at once and runs out of context. Or it sees progress and declares the job done. Their fix: a setup session writes a feature list, every item marked failing, plus a progress file. Then the agent works one feature at a time and commits. In my harness, a goal plays that role. The session cannot stop until its check passes or it names a blocker.

---

<!-- .slide: id="case-document-generation" -->

## Case study: document generation in a regulated industry

- Goal: generated documents that match or exceed historical ones written by subject-matter experts
- Deterministic graders: every number traces to a source table, required sections, cross-references, terminology
- Model judges, calibrated against expert review, for content accuracy and clarity
- The loop changes prompts, templates and retrieval; experts review at checkpoints

Note:
About 1.5 minutes. This project got me building these loops seriously. It generates documents in a regulated industry, matching examples experts wrote by hand. The historical documents become the case set and the reference answers. The strongest check is traceability. A number that traces to no source table fails, whatever a judge thinks of the prose. Content quality goes to model judges, checked against expert review first. Experts review at checkpoints, and nothing ships without them. Details stay general on purpose; the pattern transfers.

---

<!-- .slide: id="case-this-talk" -->

## Case study: this talk

- The slides, the site pages and the loop visualization are built by agents and improved in rounds
- Deterministic graders first: slide ids and notes, verified source URLs, working links, a private-pattern scan
- Model judges from more than one model family are advisory: clarity, accuracy, fit for the audience
- I review a new version each day and steer

Note:
About 1.5 minutes. I wanted the talk to practice what it describes. Every slide has a stable id, so a grader can address it. The first graders are plain checks that run in seconds. A scan finds only the patterns it was written for. My own review stays the real check for private details and uncited ideas. Judges from different model families review the prose, and their findings feed the next round. A person decides. If you spot something wrong here, that is a missing grader; please tell me.

---

<!-- .slide: id="case-evalratchet" -->

## Case study: an open-source eval-loop engine

- evalratchet: a config-driven Python library, CLI and MCP server
- It sits at the loop 4 gate: between a proposed harness change and its deployment
- It runs a fixed case set several times, before and after a change
- It keeps the change only if no reliable case got worse, and states a bound on the failure rate
- It refuses to compare runs that differ in more than the change under test

<p class="small">github.com/sergeiwallace/evalratchet · Apache 2.0 · early development</p>

Note:
About 1 minute. This is my loop generalized into its own open-source package. Go back to the four-loop picture: it sits on the arrow where loop 4 changes the harness. It does not run agents itself. It hands trials to existing runners, such as a plain command, a headless agent CLI or Inspect AI. It adds the keep-or-revert decision, with repeated trials and a stated failure-rate bound. It reserves budget before any paid call and keeps append-only records. It is early, and the formats may change.

---

<!-- .slide: id="case-my-harness" -->

## Case study: the harness behind all of this

- Goals keep a session working until its check passes or it names a blocker
- A coordinator session splits work and hands pieces to worker sessions
- Each session works in its own git worktree (an isolated branch checkout), so no session overwrites another's files
- Changes land through pull requests and a merge queue, with tests as the gate
- A model from a different family reviews each change

Note:
About 1.5 minutes. These are the loops at the scale of a whole working setup. Goals are the verification loop for a session. The coordinator and workers are an event-driven loop: issues arrive and get routed. Worktrees let many agents run at once. Their changes can still conflict. The merge queue tests each change on top of the latest main before it lands. Cross-family review is a local practice; I have not measured how much more it catches. The harness is hill-climbed too. A repeated mistake becomes a hook, a test or a rule. Section 21 of the site covers the management side: delegation, span of control and flow.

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
About 2 minutes. This is the whole talk as a checklist. You do not need a platform to start. A script that runs the cases and a spreadsheet of results is enough for the first month. People skip step 3, and it tells you whether your graders can be trusted. When the loop works by hand, automate what you repeat. Or adopt a tool such as Inspect AI, LangSmith or evalratchet for the bookkeeping.

---

<!-- .slide: id="questions" class="center-slide" -->

# Questions

Slides, the full write-up, the loop visualization and every source:

<p class="lead">sergeiwallace.github.io/ai-harness-engineering</p>

<p class="small">Backup slides follow: glossary, a sample eval config, workflows versus agents, benchmark saturation, judge biases, and the full source lists.</p>

Note:
About 3 minutes for questions. Likely ones, with short answers.
Cost: set the budget first, then watch the spend per kept change.
Judge trust: see the backup slide on judge biases.
Starting small: go back to the Monday slide.
Sources: the last two backup slides list every one.

---

<!-- .slide: id="backup-demo-fallback" -->

<span class="tag backup">Backup</span>

## The live demo, if it fails

<div class="fallback-shots">
<figure><img src="../../../assets/images/talk-fallback/demo-round-1-ratchet.png" alt="Round 1: the change is kept and the best score steps up from 0.55 to 0.675."><figcaption>Round 1: a general change, kept</figcaption></figure>
<figure><img src="../../../assets/images/talk-fallback/demo-round-2-ratchet.png" alt="Round 2: the candidate scored 0.85, held-out cases fell to 4 of 10, and the change was reverted."><figcaption>Round 2: an overfit change, reverted</figcaption></figure>
<figure><img src="../../../assets/images/talk-fallback/demo-stop.png" alt="The stop rule: the best kept score is 0.775 and the spend is 12.80 of 15.00 dollars."><figcaption>The stop rule ends the loop</figcaption></figure>
</div>

<p class="small">Screenshots of the loop visualization, in the order the live demo shows them.</p>

Note:
Backup. Jump here if the live demo does not open. Round 1 adds one general instruction, and the held-out cases rise, so the ratchet keeps it. Round 2 adds narrow rules for seven error messages: the development score reaches 0.85, the held-out cases fall from 7 to 4, and the ratchet reverts it. The loop stops when the money left cannot pay for another round.

---

<!-- .slide: id="backup-glossary" -->

<span class="tag backup">Backup</span>

## Glossary

<table class="small">
<tr><th>Term</th><th>Meaning here</th></tr>
<tr><td>Harness</td><td>Everything around the model: context files, tools, hooks, checks, review</td></tr>
<tr><td>Grader</td><td>Code or a model that scores one aspect of an output</td></tr>
<tr><td>Case set</td><td>Fixed inputs, each with a known way to judge its output. Also called a task set, eval set, test set or dataset</td></tr>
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
Backup. This shows the shape of a config-driven loop. A suite of cases runs several trials each. A script grader runs first, then an advisory model judge with a rubric file. A budget sets a stop rule. The field names are illustrative and match no specific tool.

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
Backup. Anthropic's December 2024 post is the clearest short guide to when you need an agent at all. In its evaluator and optimizer pattern, one call generates and another judges. That is the verification loop from earlier. Its main advice is to add complexity only when a simpler design falls short. That applies to loops as much as to agents.

---

<!-- .slide: id="backup-benchmarks" -->

<span class="tag backup">Backup</span>

## Benchmarks and saturation

- SWE-bench grades a coding agent on real GitHub issues by running the repository's tests
- SWE-bench Verified is a subset that people checked for clear issues and fair tests
- As scores near the ceiling, each gain looks small and tells you less
- Your own case set, from your own work, saturates later and predicts better

<p class="cite">Jimenez et al., "SWE-bench", 2023; OpenAI, "Introducing SWE-bench Verified", 2024; Anthropic, 2026</p>

Note:
Backup. SWE-bench, from Jimenez and colleagues in 2023, made coding-agent evaluation concrete. Each case is an issue, a repository, and the project's own tests as the grader. OpenAI's Verified subset removed tasks with unclear issues or unfair tests. Anthropic's 2026 evals post notes frontier models are near its top. So build a case set from your own work rather than rely on public scores.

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
Backup. The MT-Bench paper by Zheng and colleagues documents the first three biases. The last fix, a way for the judge to say it cannot tell, is from Anthropic's 2026 evals post. Swapping answer order and judging with another model family are cheap. Both are on by default in my loops.

---

<!-- .slide: id="backup-sources" -->

<span class="tag backup">Backup</span>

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
Backup. These are the posts and guides cited in the deck, with the author or organization, year and link. The diagrams are drawn for this talk; the four-loop picture redraws the idea from the LangChain post, which is credited on that slide. The companion page for this talk lists the same sources.

---

<!-- .slide: id="backup-sources-research" -->

<span class="tag backup">Backup</span>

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
Backup. The research papers cited in the deck, first author, year, title and arXiv link. Each paper's own abstract page is the place to start; the slides summarize their ideas in my words and do not quote them.
