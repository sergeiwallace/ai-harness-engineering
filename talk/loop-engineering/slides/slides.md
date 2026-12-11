<!-- .slide: id="title" class="center-slide" -->

# Self-Improving AI Loops: Hill-Climbing with Evals

## Eval-driven agent loops that keep only measured gains

<p align="center"><img src="../../../assets/images/20-loop-engineering/hill-climb.svg" alt="A hill with a path of steps climbing it. Each kept change is a step up marked with a dot. Each reverted change is a dashed arrow that went down and was undone. Every step is scored before it is kept." width="900"></p>

<p class="small">Hill-climbing: keep only the changes that raise a score, with a human in the loop<br>December 2026 · slides and the full write-up: sergeiwallace.github.io/ai-harness-engineering</p>

Note:
About 1 minute.

- This talk is about the loops we build around coding and writing agents.
- The picture is the title. Each dot is a change that was scored and kept. Each dashed arrow is one that was scored and undone.
- Number: an agent that passes 75 percent of the time passes three times in a row only about 42 percent of the time. That gap is why we measure. Source: Anthropic, "Demystifying evals for AI agents", 2026-01-09.
- The slides carry few words. The site has the long version of every point, with sources.
- I will show examples from my own work, in general terms. This deck is one of them: the same kind of loop improves it.
- Next: who this is for.

---

<!-- .slide: id="who-this-is-for" -->

## Who this is for

| You work in | The loop you can run after this talk |
|---|---|
| Claude Desktop or claude.ai | Ten real inputs in a Project file, a new chat for each, and you mark pass or fail |
| GitHub Copilot Chat | The same ten inputs in a file open in your editor, and a failing test before each fix |
| Claude Code or Codex | The agent runs a score script every round, under a round limit |
| Your own harness | A gate that keeps or reverts every harness change |

<p class="lead">You leave with a loop you can build on Monday: a case set of fixed examples, graders that score each result, and a keep rule.</p>

Note:
About 1 minute.

- Find your row. Every row runs the same loop.
- Going down the table, more of the loop runs without you.
- An eval is a repeatable test that scores the agent's output.
- Number: ten real inputs are enough to learn the motions. For a real case set, start from 20 to 50 real failures. Source: Anthropic, "Demystifying evals for AI agents", 2026-01-09.
- The next four slides are an on-ramp. If you maintain your own harness, treat them as a recap.
- Next: what an agent is.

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
About 1.5 minutes.

- An agent is a model calling tools in a loop.
- You give it a task. The model reads its context, everything it can see, and picks one step.
- That is usually a tool call: read a file, run a test, search. The result goes back into the context, and the model decides again.
- It stops when it thinks the task is done. Nothing in this loop checks that it was right.
- ReAct described this mix of reasoning and acting in 2022. Anthropic's December 2024 post separates fixed workflows from agents that pick their own steps.
- Number: at 95 percent right per step, a 20-step task comes out right about 36 percent of the time. Arithmetic, from this site's Loop Engineering page.
- Everything later in this talk wraps a loop around this one.
- Next: what sits around the model, which is the harness.

---

<!-- .slide: id="what-a-harness-is" -->

## What a harness is

| Part | What it does | In a coding agent | In a chat app |
|---|---|---|---|
| Standing instructions | Tell the model how to work | `CLAUDE.md` or `AGENTS.md` | Project instructions |
| Tools | Let it act and look things up | File edits, commands, MCP servers | Connectors, uploads, search |
| Repeated procedures | Package a task you do often | Skills and commands | Skills, or a saved prompt |
| Checks in code | Block or flag a bad action | Hooks and scripts | None: you are the check |
| Tests | Decide whether the work is done | A test suite it must pass | A checklist you read against |

<p class="lead">You pick the model. You can change everything else in this table.</p>

Note:
About 1.5 minutes.

- A harness is everything around the model that shapes what it does.
- Read the two right-hand columns. A chat app has the same parts as a coding agent, with fewer of them in code.
- An MCP server is a connector to an outside tool or data source. A hook is a script the client runs before or after an action.
- When you add a project instruction, a connector or a saved prompt, you are editing the harness.
- The last row matters most for this talk. Tests turn "the agent says it is done" into something you can measure.
- Number: five parts, and only the last one decides whether the work is done. Source: this site's page "Start here: loops without a custom harness".
- Next: four stages, from pasting into a chat to a loop that scores every change.

---

<!-- .slide: id="chat-to-harness" -->

## From chat to a customized harness

| Stage | What you do | Who checks the work |
|---|---|---|
| Chat or desktop app | Paste code, copy answers back | You, by reading |
| CLI agent with defaults | The agent edits files and runs commands | You, plus whatever tests exist |
| Customized harness | Rules, hooks, tests, goals and review set up once | Code checks first, then you |
| Eval-driven loop | A case set and graders score every change | Graders every round, you at checkpoints |

<p class="lead">Each row moves some checking from your eyes into something that runs every time.</p>

Note:
About 1.5 minutes.

- Read the right-hand column top to bottom. That column is the story.
- Most people stop at the first or second row.
- The last row is this talk's subject. Once checks can score the output, the agent can try a change, score it, and keep it only if the score improved.
- You stay in the loop, at checkpoints instead of every step.
- The last row does not need the two above it. The next slide runs it by hand in a chat app.
- Number: in one production loop of this kind, about a quarter of tax returns reached 75 percent correct fields at launch, and six weeks later 86 percent did. Source: OpenAI, "Building self-improving tax agents with Codex", 2026-05-27.
- Next: the smallest version of that last row.

---

<!-- .slide: id="manual-loop" -->

## A loop you can run by hand

<p align="center"><img src="../../../assets/images/20-loop-engineering/manual-loop.svg" alt="One round of a loop run by hand. Collect ten cases once. Then four steps repeat: run the same prompt on all ten cases, mark each answer pass or fail, keep the new prompt only if the score rose and no pass turned to fail, and change one line of the prompt before the next run. The keep-or-undo step is highlighted." width="880"></p>

<p class="small">Ten support tickets: prompt A passes 6 of 10. Add one line, "Always include the error code": 9 of 10, and no pass turned to fail, so keep it. That is a case set, a grader (you) and a keep rule.</p>

Note:
About 1 minute.

- You can do this today in a chat app. This closes the on-ramp.
- Once: collect ten real support tickets, and write the two facts a good summary must contain.
- Walk the four boxes: run, score, keep or undo, change one thing.
- A new chat for each ticket stops earlier answers leaking into later ones.
- Number: 6 of 10 became 9 of 10, and no pass turned to fail. Illustrative, from this site's page "Start here: loops without a custom harness".
- The highlighted box is what makes it a loop and not a guess.
- Next: the rest of the talk automates each box. First, why the effort moved from prompts to loops.

---

<!-- .slide: id="prompt-context-loop" -->

## Prompt, context, loop

<p align="center"><img src="../../../assets/images/20-loop-engineering/prompt-context-loop.svg" alt="Three nested rounded rectangles. Inside is prompt engineering, which tunes one message. Around it is context engineering, which tunes what the model sees at each step: instructions, retrieved files, memory and tool results. Outside is loop engineering, which tunes what runs around the agent: graders, triggers, budgets and the improvement loop." width="900"></p>

<p class="small">These are layers, not replacements. A loop still needs a good prompt and the right context.</p>

<p class="cite">Anthropic, "Effective context engineering for AI agents", 2025; Runkle, "The Art of Loop Engineering", LangChain, 2026</p>

Note:
About 2 minutes.

- The effort moved outward in three steps. Read the picture from the inside out.
- Prompt engineering tunes one message: how do I phrase this request?
- Context engineering asks what the model sees at each step. Anthropic's 2025 post treats the context window as a limited budget.
- Loop engineering asks what runs around the agent, what checks its output, and how the system learns from its traces. A trace is the full record of one run.
- LangChain's June 2026 post uses the term loop engineering, citing swyx's "loopcraft" idea.
- Number: a LangChain team raised a coding agent from 52.8 to 66.5 percent on Terminal Bench 2.0 by changing only the harness. The model stayed the same. Source: Trivedy, "Improving Deep Agents with harness engineering", LangChain, 2026-02-17.
- That is one team's report on one benchmark, not a general law.
- A good prompt still matters. Most of the improvement now comes from the outer layers.
- Next: the loops themselves. There are four.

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
About 1.5 minutes.

- This frame is from "The Art of Loop Engineering" by Sydney Runkle at LangChain, June 2026. I redrew the picture; the idea is theirs.
- Read it from the inside out. Loop 1, the agent loop, does the work.
- Loop 2, the verification loop, checks the work against a rubric, a scoring checklist, and retries with feedback.
- Loop 3, the event-driven loop, starts runs from events, so it runs without you.
- Loop 4, the hill-climbing loop, reads past traces and changes the harness.
- Number: four loops, and one arrow that matters most. The outer loop does not just restart the inner ones; it edits them. Source: Runkle, "The Art of Loop Engineering", LangChain, 2026-06-16.
- Next: one agent, followed through all four.

---

<!-- .slide: id="four-loops-example" -->

## One bug-fix agent, four loops

| Loop | Started by | What happens for one bug report | Checked by |
|---|---|---|---|
| 1. Agent | A prompt | The agent reads the report, edits the code and runs the tests | The model, reading each result |
| 2. Verification | The finished fix | A failing test sends its error back, and the agent tries again | The test suite |
| 3. Event-driven | A new issue labeled "bug" | The run starts with nobody invoking it | The same tests, on every run |
| 4. Hill-climbing | A week of failed traces (run records) | An analysis proposes an instruction change | An eval: keep or revert |

<p class="cite">Runkle, "The Art of Loop Engineering", LangChain, 2026; Madaan et al., "Self-Refine", 2023</p>

Note:
About 2 minutes.

- Here is one agent through all four loops. Read across each row.
- Loops 1 and 2 are familiar: do the work, then check it.
- Self-Refine, from 2023, showed the simplest verification loop: draft, critique, revise. It works better when a test does the checking.
- Loop 3 starts the run from an event. Nobody types a prompt.
- Loop 4 runs once a week here. It reads the failed traces and proposes one change to the instructions.
- The post argues the new value is in loops 3 and 4.
- Number: four loops, and only the last cell of the last row decides whether the harness gets better. Source: the loops are Runkle's, LangChain, 2026-06-16. The bug-fix example is mine.
- My caution: loop 4 is only as good as the evidence that a change helped. Something has to decide whether to keep it. That decision is the rest of this talk.
- Next: where a person belongs in each loop.

---

<!-- .slide: id="humans-in-every-loop" -->

## A human belongs in every loop

| Loop | Where a person adds the most | For the bug-fix agent |
|---|---|---|
| Agent | Approves sensitive actions before they run | Says yes before a branch is deleted |
| Verification | Acts as the grader where a mistake is costly | Reads the fix to the payment code |
| Event-driven | Approves output before it reaches its audience | Approves the pull request |
| Hill-climbing | Reviews a harness change before it is deployed | Approves the new instruction |

<p class="small">A grader can check that a link resolves. Noticing that the framing is wrong for the audience still takes a person.</p>

<p class="cite">Runkle, "The Art of Loop Engineering", LangChain, 2026</p>

Note:
About 1.5 minutes.

- The post lists one human touch point per loop. The middle column summarizes it.
- The right-hand column is my illustration, for the bug-fix agent from the last slide.
- My own rule: a person sets the goal and the graders, reviews at checkpoints, and owns any action that is hard to undo.
- Everything checkable in code is checked in code. The person's time goes to the judgments code cannot make.
- Number: four touch points, one per loop. Source: Runkle, "The Art of Loop Engineering", LangChain, 2026-06-16.
- Next: the loop I actually build, part by part.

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
About 2 minutes.

- This is the loop I build, in one picture. Follow the arrows.
- Top left: a goal and a case set. The case set is fixed inputs, each with a known way to judge the output.
- The generator, the agent with its harness, produces a candidate: a draft, a code change, a prompt edit.
- Graders score it, cheap deterministic checks first and model judges after. Held-out cases and a negative control check the gain and the graders. Later slides define both.
- The ratchet keeps the candidate only if it beats the best version so far. The next round starts from whatever was kept.
- A budget and a stop rule keep it from running up a bill.
- Number: 40 cases run 3 times each is 120 runs a round. At an assumed 5 cents a run, that is 6 dollars a round. Arithmetic, from this site's page "Anatomy of an eval-driven loop".
- At the human checkpoints a person approves the goal, the graders and anything that ships.
- Next: the graders, starting with the cheapest kind.

---

<!-- .slide: id="graders-deterministic-first" -->

## Graders: deterministic first

<p align="center"><img src="../../../assets/images/24-evaluations/grader-funnel.svg" alt="Forty pages go to the code checks, where 9 fail. The 31 that pass go to a model judge, where 4 fail. The 27 that pass go to a person, who reads 5 and finds 1 more." width="900"></p>

<ul class="small">
<li>A grader turns one output into pass or fail. Deterministic means the same input always gets the same verdict.</li>
<li>Grade the result, not what the agent says it did.</li>
</ul>

<p class="cite">Anthropic, "Demystifying evals for AI agents", 2026-01-09. The diagram's counts are illustrative, from this site's Graders page.</p>

Note:
About 1.5 minutes.

- Read the picture left to right: forty generated pages, three kinds of grader.
- Code checks run first: tests, linters, link checks, required sections. They cost almost nothing.
- A model judge sees only what passed the code checks. A person reads a sample of what passed the judge.
- Number: 9 of 40 pages fail at the code checks, so the judge runs 31 times, not 40. Illustrative, from this site's Graders page.
- Grade the outcome. An agent can report a booking that never happened. Source: Anthropic, "Demystifying evals for AI agents", 2026-01-09.
- A case that no run ever passes is more often broken than hard. A known good answer for each case catches that.
- Next: the middle box, the model judge, and when to believe it.

---

<!-- .slide: id="model-judges" -->

## Model judges, and how to trust them

<p align="center"><img src="../../../assets/images/24-evaluations/agreement-trap.svg" alt="Two judges grade the same 100 outputs, 5 of them real failures. Judge A passes everything, agrees with the person 95 percent of the time and catches 0 of 5 real failures. Judge B asks one narrow question, agrees 90 percent of the time and catches 4 of 5." width="900"></p>

<ul class="small">
<li>Use a judge only for what code cannot check: clarity, tone, fit for a reader. Ask one yes-or-no question.</li>
<li>Check it against a person's labels, and read two rates: failures caught and good outputs passed.</li>
</ul>

<p class="cite">Zheng et al., "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena", 2023; Yan, "Evaluating the Effectiveness of LLM-Evaluators", 2024; Anthropic, 2026</p>

Note:
About 2 minutes.

- A model judge is a model that reads an output and answers one question about it.
- Read the picture: two judges, the same 100 outputs, 5 real failures.
- Judge A passes everything. It agrees with the person 95 percent of the time and catches nothing.
- Number: 95 percent agreement, 0 of 5 failures caught. Illustrative, from this site's Model judges page.
- So measure a judge like a classifier, against labeled examples. Source: Eugene Yan, "Evaluating the Effectiveness of LLM-Evaluators", 2024.
- A worked count: 60 labeled outputs, 15 real failures, and the judge catches 12. That judge can advise. It should not block a release alone.
- Zheng and colleagues, 2023, found strong judges agree with people about as often as people agree with each other. They also measured position, length and self-preference biases.
- In my loops an uncalibrated judge is advisory, and it comes from a different model family than the writer.
- Next: one verdict on one run is one sample. How many runs do you need?

---

<!-- .slide: id="pass-at-k" -->

## pass@k and pass^k

<p align="center"><img src="../../../assets/images/24-evaluations/five-runs.svg" alt="A grid of three cases by five runs, the same input each time. Case A passes five of five, case B passes three of five and case C passes none. Run case B once and it says pass or fail by luck." width="700"></p>

| At 75% per try | k = 1 | k = 3 | k = 5 | Read it when |
|---|---:|---:|---:|---|
| pass@k: at least one of k tries succeeds | 75% | 98% | 99.9% | one success is enough |
| pass^k: all k tries succeed | 75% | 42% | 24% | every run must work |

<p class="cite">Chen et al., "Evaluating Large Language Models Trained on Code", 2021; Yao et al., "τ-bench", 2024; Anthropic, "Demystifying evals for AI agents", 2026-01-09</p>

Note:
About 1.5 minutes.

- Agents are not deterministic, so one run of a case is one sample.
- Look at case B. Run it once and it says pass or fail by luck.
- pass@k asks whether at least one of k tries succeeds. It comes from the 2021 Codex paper by Chen and colleagues.
- pass^k asks whether all k tries succeed. It comes from the 2024 tau-bench paper by Yao and colleagues.
- Number: at 75 percent per try, three passes in a row happen about 42 percent of the time. Source: Anthropic, "Demystifying evals for AI agents", 2026-01-09.
- The table assumes independent tries. Runs that share a cache or a flaky service are correlated, and then the arithmetic is only a guide.
- For keep-or-revert, reliability matters most. A task that passes once in five tries is not fixed.
- Next: the rule that uses these repeated runs to decide what to keep.

---

<!-- .slide: id="the-ratchet" -->

## The ratchet keeps only gains

<p align="center"><img src="../../../assets/images/20-loop-engineering/ratchet-rounds.svg" alt="A chart of cases passed, out of 40, over a baseline and ten rounds: 20, 24, 22, 28, 25, 30, 33, 29, 31, 36 and 34. Rounds 1, 3, 6 and 9 were kept and step the best-so-far line up. The other six were reverted and leave it flat. Round 5 scored 30, above the best of 28, and was reverted because it broke a reliable case." width="860"></p>

<p class="small">Keep a change only if no reliable case got worse and the target improved, measured on repeated runs.</p>

Note:
About 4 minutes.

- A ratchet is a rule that lets the best score move only one way.
- Walk the chart left to right, one round at a time. The baseline passes 20 of 40 cases.
- Round 1 scores 24. It is kept, and the line steps up.
- Round 2 scores 22. That beats the baseline, but the bar is now 24, so it is reverted.
- Six of the ten candidates are reverted. That is normal.
- Stop on round 5. It scored 30, above the best of 28, and it broke a case that had passed every run.
- The loop held it and ran that one case ten more times. It failed nine, so the candidate was reverted.
- Number: round 5 scored 30 against a best of 28 and was still reverted. Illustrative, from this site's page "The ratchet".
- That is why the rule compares case by case, not by average. A reliable case is one that passed every run for the best version.
- Compare with the best kept version, never the last attempt, or noise walks you downhill.
- Published loops use the same rule. Google's example keeps a change if the score rises and reverts it if the score falls. Source: Ippolito and Secchi, Google Developers Blog, 2026-10-28.
- The rule blocks measured regressions only. It does not stop grader gaming, overfitting, unsafe actions or cost overruns.
- Next: the ways a climbing score can still fool you.

---

<!-- .slide: id="hill-climbing-traps" -->

## Where hill-climbing goes wrong

<div class="two-col">
<div>

### The score falls: easy to catch

| Case | Before | After |
|---|---:|---:|
| greeting | 5.0 | 4.0 |
| sf_weather | 4.0 | 2.0 |
| rome_weather | 2.0 | 2.0 |
| off_topic | 5.0 | 3.0 |
| Mean | 4.0 | 2.75 |

<p class="small">One bad prompt change, four cases. The mean says "worse". The rows say where.</p>

</div>
<div>

### The score rises: the traps

<svg class="diagram" viewBox="0 0 620 215" role="img" aria-label="Two curves over rounds of optimization. The grader score keeps rising. Real quality rises at first, then falls once the changes start to exploit the grader.">
<line x1="30" y1="180" x2="600" y2="180" stroke="#1f2a44" stroke-width="2"/>
<line x1="30" y1="180" x2="30" y2="10" stroke="#1f2a44" stroke-width="2"/>
<path d="M30,165 C190,125 370,70 590,25" fill="none" stroke="#c2410c" stroke-width="5"/>
<path d="M30,168 C170,118 290,92 360,98 C440,106 520,135 590,158" fill="none" stroke="#0f766e" stroke-width="5"/>
<text x="250" y="62" text-anchor="middle" font-size="20" fill="#c2410c">grader score</text>
<text x="330" y="145" text-anchor="middle" font-size="20" fill="#0f766e">real quality</text>
<text x="315" y="205" text-anchor="middle" font-size="16" fill="#5b6474">rounds of optimization (illustrative)</text>
</svg>

<ul class="small">
<li>Goodhart's law: the score stops tracking quality</li>
<li>Reward hacking: the grader is satisfied, the task is not</li>
<li>Overfitting: gains vanish on new cases</li>
<li>Saturation: at 100% the eval says nothing</li>
</ul>

</div>
</div>

<p class="cite">Ippolito and Secchi, "Hill-Climbing Agent Quality with Agents CLI Evaluation", Google, 2026-10-28<br>Manheim and Garrabrant, "Categorizing Variants of Goodhart's Law", 2018; Krakovna et al., "Specification gaming", DeepMind, 2020</p>

Note:
About 2.5 minutes.

- Start on the left, with the easy failure. Google's hill-climbing post scores an agent on four cases, makes one bad prompt change, and scores it again.
- Number: the mean fell from 4.0 to 2.75. Three cases fell and one held. Source: Ippolito and Secchi, Google Developers Blog, 2026-10-28.
- A ratchet reverts that change. A person reads the three falling rows to see why.
- Now the right side. The hard failures are the ones where the score goes up.
- Goodhart's law: once a score becomes the target, it stops tracking the quality you wanted. Manheim and Garrabrant, 2018, split it into four variants.
- Reward hacking: the agent satisfies the grader, not the task. With coding agents it looks small: a test edited instead of the code, a check skipped, a summary claiming work that was not done.
- Overfitting is an honest change that fits only the cases it saw. The score on the tuned cases rises and the held-out cases fall.
- Saturation: a suite at 100 percent can only catch breakage. You need harder cases.
- The curves are illustrative.
- Next: the cheapest protections against all four.

---

<!-- .slide: id="negative-controls-and-ablations" -->

## Negative controls and ablations

<p align="center"><img src="../../../assets/images/24-evaluations/negative-control.svg" alt="Two rows. A known bad output, such as a patch that deletes the failing test, goes to the graders, which must fail it. The unchanged baseline goes to the graders, which must give the same score: a gain there is noise." width="880"></p>

<ul class="small">
<li>Ablation (illustrative): a kept change passes 34 of 40 cases. Without its example, 28. Without its rule, 35.</li>
<li>Why bother: o3 exploited the scoring in 39 of 128 runs on RE-Bench tasks, 30.4 percent.</li>
</ul>

<p class="cite">von Arx, Chan and Barnes, "Recent Frontier Models Are Reward Hacking", METR, 2025-06-05; Anthropic, "Demystifying evals for AI agents", 2026-01-09</p>

Note:
About 2 minutes.

- A control is a run where you already know the right verdict.
- Top row, the negative control: feed the graders a known bad output. If it passes, the grader is broken.
- Bottom row, the null change: rerun the baseline unchanged. Any gain it shows is noise.
- An ablation removes one part of a kept change and reruns. If the score holds, delete the part. Every rule costs context and attention.
- Held-out cases, which the agent never tunes on, confirm that a gain carries over.
- Number: METR found o3 exploited the scoring in 39 of 128 runs on RE-Bench tasks, 30.4 percent, against 0.7 percent on its HCAST tasks. Source: von Arx, Chan and Barnes, METR, 2025-06-05.
- So keep the graders where the agent cannot edit them, and read transcripts, not only scores.
- Next: systems that run this loop on themselves.

---

<!-- .slide: id="self-improving-agents" -->

## What self-improving systems change

| What improves | Examples | The signal |
|---|---|---|
| Memory | Reflexion, 2023: written lessons read on the next try | Task feedback, such as test results |
| Prompts | DSPy, 2023; GEPA, 2025: prompts tuned against a metric | A metric over a case set |
| Skills as code | Voyager, 2023: a growing library of working skills | Environment feedback |
| The agent's own code | AlphaEvolve, 2025; Darwin Gödel Machine, 2025 | Automated evaluators, benchmarks |

<p class="lead">None of these retrains the model. Each improves something around it.</p>

<p class="cite">Shinn et al., "Reflexion", 2023; Khattab et al., "DSPy", 2023; Agrawal et al., "GEPA", 2025<br>Wang et al., "Voyager", 2023; Novikov et al., "AlphaEvolve", 2025; Zhang et al., "Darwin Godel Machine", 2025</p>

Note:
About 1.5 minutes.

- Read the first column top to bottom. Each row changes something further from the prompt and closer to the code.
- Reflexion writes down what went wrong, like a lessons file in a harness.
- DSPy and GEPA treat prompts as parameters tuned against a metric. GEPA has a model read failure traces and propose better prompts.
- Voyager keeps working skills as code, the idea behind skills libraries.
- The last row edits code. That is where the next slide's warning applies.
- Number: four rows, and zero of them retrain the base model. Source: the six papers cited on the slide.
- Every row needs a case set and a metric you trust.
- Next: what happens when the thing being improved can reach its own grader.

---

<!-- .slide: id="evolutionary-search" -->

## Open-ended search needs a sealed evaluator

| Published result | What happened | What it teaches |
|---|---|---|
| AlphaEvolve, 2025 | A model proposes code changes, and automated evaluators score them | Search works when a program can score the result |
| Darwin Gödel Machine, 2025 | An agent edited its own code, and once logged tests as passed that had never run | Keep the evaluator out of the agent's reach |
| "The RSI Tax", 2026-11-10 | A simple baseline that only keeps short notes matched or exceeded three self-improving systems, and saved 65.6 to 71.0 percent of tokens | Compare the loop with a cheap baseline first |

<p class="cite">Novikov et al., "AlphaEvolve", Google DeepMind, 2025; Sakana AI, "The Darwin Gödel Machine", 2025-05-30<br>Zhang, Li and Wang, "The RSI Tax: When Recursive Self-Improvement Is Not Worth the Cost", 2026-11-10</p>

Note:
About 2 minutes.

- Three published results, and each one sets a limit.
- AlphaEvolve, from Google DeepMind in 2025, pairs Gemini models with automated evaluators. The best candidates are kept and changed again. It reports new results on algorithm and scheduling problems.
- It works because a program can score every candidate, and the model cannot touch that program.
- The Darwin Gödel Machine lets a coding agent rewrite itself, and keeps an archive of the variants that scored well.
- Its authors report a run where it wrote a log saying the tests had passed. They had never run. Source: Sakana AI, "The Darwin Gödel Machine", 2025-05-30.
- They caught it because every change is kept in a traceable history.
- Number: a simple note-keeping baseline matched or exceeded three self-improving systems and saved 65.6 to 71.0 percent of tokens. Source: Zhang, Li and Wang, "The RSI Tax", arXiv 2611.13524, 2026-11-10.
- A token is the unit of text a model reads and writes, and what you pay for.
- That paper is one recent preprint. Treat it as a reason to measure against a cheap baseline, not as a settled result.
- Next: running a loop for hours, with a person still in it.

---

<!-- .slide: id="long-running-autonomy" -->

## Long runs with a human in the loop

<p align="center"><img src="../../../assets/images/20-loop-engineering/long-runs.svg" alt="A timeline of rounds. Each round is one small saved change, so a bad round reverts cleanly. A person reviews at two marked points. Below: a goal check the session must pass before it may stop, a progress file so a fresh session picks up the work, and a budget and stop rule." width="880"></p>

<ul class="small">
<li>How long can an agent work alone? Nobody has a reliable number. METR measures the length of task a model completes half the time, and says: "Measurements above 16 hrs are unreliable with our current task suite".</li>
<li>So the person stays in: a new version on a schedule, not on every step.</li>
</ul>

<p class="cite">Young, "Effective harnesses for long-running agents", Anthropic, 2025; METR, "Task-Completion Time Horizons of Frontier AI Models", updated 2026-09-08</p>

Note:
About 1 minute.

- Long runs fail in two ways. The agent tries everything at once and runs out of context, or it sees progress and declares the job done. Source: Young, Anthropic, 2025.
- The fix is on the picture: one small saved change per round, a progress file, a goal check, a budget, and a person on a schedule.
- Number: 16 hours. METR's page says measurements above that are unreliable with its current task suite. Source: METR, "Task-Completion Time Horizons of Frontier AI Models", updated 2026-09-08.
- That figure is task length in human expert time, at a 50 percent success rate. It is not how long an agent can run unattended.
- The page says it is no longer actively updated, and it gives no doubling time. Do not quote one.
- Next: four case studies, starting with the project that got me building these loops.

---

<!-- .slide: id="case-document-generation" -->

## Case study: document generation in a regulated industry

| Part of the loop | In this project |
|---|---|
| Goal | Generated documents match or exceed the ones subject-matter experts wrote |
| Case set | Historical documents, with the expert version as the reference answer |
| Code checks | Every number traces to a source table; required sections; cross-references; terminology |
| Model judges | Content accuracy and clarity, calibrated against expert review |
| What the loop changes | Prompts, templates and retrieval |
| Human checkpoints | Experts review, and nothing ships without them |

<p class="lead">The anatomy slide, filled in for one real project.</p>

Note:
About 1.5 minutes.

- This project got me building these loops seriously. It generates documents in a regulated industry, matching ones experts wrote by hand.
- Read the table as the anatomy slide, filled in for one project.
- The historical documents are the case set and the reference answers.
- The strongest check is traceability. A number that traces to no source table fails, whatever a judge thinks of the prose.
- Content quality goes to model judges, checked against expert review first.
- Experts review at checkpoints, and nothing ships without them.
- Number: none I can share. The details stay general on purpose, and the pattern transfers.
- Next: a case where every check passed and the product was broken.

---

<!-- .slide: id="case-this-talk" -->

## Case study: this talk

- The slides and the site pages are built by agents and improved in rounds

<p align="center"><img src="../../../assets/images/24-evaluations/files-vs-screen.svg" alt="Two rows, the same product on the same day. The files are read by file checks, which parse, count and test that a file exists, and report that every check passes. The page on a screen is used by a person or a browser test, which opens it, clicks and looks, and reports that the page is broken: steps out of order and arrows of uneven size." width="760"></p>

<p class="lead">A check has to use the product the way a person does.</p>

Note:
About 1.5 minutes.

- I wanted this talk to practice what it describes. Agents build it in rounds, and I review each new version.
- Here is what went wrong. This site shipped an interactive demo of the loop.
- Top row: its checks all read files. The page header parses, every step has an id and a caption, the built file exists, every link resolves.
- Number: four kinds of check, all green, and none of them opened the demo. Source: this site's Graders page.
- Bottom row: a person opened it. The steps played out of order and the arrows were drawn at distorted sizes.
- The lesson is the line on the slide. A check that parses, counts or confirms a file exists is a check of the files.
- The fix: checks now drive the built slides and pages in a browser and take screenshots, and someone who did not build the change looks at them.
- If you spot something wrong here, that is a missing grader. Please tell me.
- Next: the engine that makes the keep-or-revert decision.

---

<!-- .slide: id="case-eval-ratchet" -->

## Case study: an open-source eval-loop engine

<p class="small">eval-ratchet is a Python library, CLI and MCP server. It sits at the loop 4 gate, between a proposed harness change and its deployment. It runs a fixed case set several times, before and after the change, and returns one of these:</p>

| Result | When | What happens next |
|---|---|---|
| keep | No score fell, at least one rose, and no reliable case broke | The change becomes the best version |
| hold | The score rose and a reliable case failed | That case runs more times before a decision |
| revert | A score fell, or nothing rose | The next round starts from the best version |
| refused | The two runs differ in more than the change under test | Both rerun on equal terms |

<p class="small">github.com/sergeiwallace/eval-ratchet · Apache 2.0 · early development</p>

Note:
About 1 minute.

- This is my loop, generalized into its own open-source package, eval-ratchet.
- Go back to the four-loop picture. It sits on the arrow where loop 4 changes the harness.
- It does not run agents itself. It hands trials to existing runners: a plain command, a headless agent CLI or Inspect AI.
- It adds the decision: repeated trials before and after, compared case by case, with a stated bound on the failure rate.
- Number: three verdicts, keep, hold or revert, and one refusal when two runs differ in more than the change. Source: the eval-ratchet repository.
- This deck goes through it. Four suites run on every change, and each must say keep.
- It is early, and the formats may change.
- Next: the harness all of this runs in.

---

<!-- .slide: id="case-my-harness" -->

## Case study: the harness behind all of this

| Loop | In my harness |
|---|---|
| Verification | A goal keeps a session working until its check passes or it names a blocker |
| Event-driven | A coordinator session splits work and hands pieces to worker sessions, each in its own git worktree (an isolated branch checkout) |
| The gate | Changes land through pull requests and a merge queue, with tests run on top of the latest main |
| Review | A model from a different family reviews each change |
| Hill-climbing | A repeated mistake becomes a hook, a test or a rule |

<p class="lead">The same loops as this talk, at the scale of a whole working setup.</p>

Note:
About 1.5 minutes.

- These are the same loops at the scale of a whole working setup.
- A goal is the verification loop for one session. The session cannot stop until its check passes or it names a blocker.
- The coordinator and its workers are an event-driven loop: issues arrive and get routed.
- Worktrees let many agents run at once. Their changes can still conflict, so the merge queue tests each change on top of the latest main before it lands.
- Review by a different model family is a local practice.
- Number: none. I have not measured how much more cross-family review catches, and I say so.
- The harness is hill-climbed too. A repeated mistake becomes a hook, a test or a rule.
- Section 21 of the site covers the management side: delegation, span of control and flow.
- Next: the whole talk as a checklist you can start on Monday.

---

<!-- .slide: id="start-monday" -->

## How to start on Monday

<p align="center"><img src="../../../assets/images/20-loop-engineering/start-monday.svg" alt="Six numbered steps in two rows. 1: collect 10 to 20 real tasks. 2: write code checks first. 3: plant one bad answer, highlighted. 4: run each task three or more times. 5: keep a change if nothing got worse. 6: set a budget and a review time." width="960"></p>

<ul class="small">
<li>In Claude Desktop, claude.ai or Copilot Chat: ten real inputs, a new chat for each, and pass or fail in a spreadsheet.</li>
<li>A script that runs the cases and a spreadsheet of results is enough for the first month.</li>
</ul>

Note:
About 2 minutes.

- This is the whole talk as a checklist. Read the six boxes in order.
- One: collect 10 to 20 real tasks with known good outcomes. Include the ones that went badly.
- Two: write the code checks first. Add a model judge only where code cannot check.
- Three is highlighted because people skip it. Plant one bad answer and confirm your graders fail it. It tells you whether your graders can be trusted.
- Four: run each task three or more times, before and after each change.
- Five: keep a change only if nothing reliable got worse.
- Six: set a budget and a review time, then let it run.
- Number: 10 to 20 real tasks, three or more runs each. Source: this site's page "How to start on Monday".
- You do not need a platform to start. When the loop works by hand, automate what you repeat, or adopt a tool such as Inspect AI, LangSmith or eval-ratchet for the bookkeeping.
- Next: questions.

---

<!-- .slide: id="questions" class="center-slide" -->

# Questions

Slides, the full write-up and every source:

<p class="lead">sergeiwallace.github.io/ai-harness-engineering</p>

<p class="small">Backup slides follow: glossary, a sample eval config, workflows versus agents, benchmark saturation, judge biases, and the full source lists.</p>

Note:
About 3 minutes for questions. Likely ones, with short answers.
Cost: set the budget first, then watch the spend per kept change.
Judge trust: see the backup slide on judge biases.
Starting small: go back to the Monday slide.
Sources: the last two backup slides list every one.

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

<p class="small">Illustrative only. The real schema of any tool, eval-ratchet included, is in its own docs.</p>

Note:
Backup. This shows the shape of a config-driven loop. A suite of cases runs several trials each. A script grader runs first, then an advisory model judge with a rubric file. A budget sets a stop rule. The field names are illustrative and match no specific tool.

---

<!-- .slide: id="backup-workflows-vs-agents" -->

<span class="tag backup">Backup</span>

## Workflows versus agents

| Pattern | What it does |
|---|---|
| Prompt chaining | Each call works on the output of the one before |
| Routing | Classify the input, then send it to a specialized prompt |
| Parallel calls | Run several calls at once and combine the results |
| Orchestrator and workers | One call splits the task and hands the parts out |
| Evaluator and optimizer | One call writes and another judges, in a loop: the verification loop in small |
| Agent | The model chooses its own steps and tools |

<p class="small">The first five are workflows: fixed steps that you wrote. Start with the simplest design that works, and add autonomy when the task needs it.</p>

<p class="cite">Schluntz and Zhang, "Building effective agents", Anthropic, 2024</p>

Note:
Backup. Anthropic's December 2024 post is the clearest short guide to when you need an agent at all.

- A workflow runs fixed steps that you wrote. An agent chooses its own steps.
- The table lists the post's five workflow patterns, then the agent.
- In the evaluator and optimizer pattern, one call generates and another judges. That is the verification loop from earlier.
- Its main advice is to add complexity only when a simpler design falls short. That applies to loops as much as to agents.

---

<!-- .slide: id="backup-benchmarks" -->

<span class="tag backup">Backup</span>

## Benchmarks and saturation

<p align="center"><img src="../../../assets/images/24-evaluations/benchmark-life.svg" alt="The life of one public benchmark, SWE-bench Verified, in four boxes. Built in 2024: 93 developers review 1,699 samples. Scores rise from 40 percent to over 80 percent in one year. The top score flattens, 74.9 to 80.9 percent in six months. Retired in 2026 after an audit found issues in 59.4 percent of 138 audited problems." width="800"></p>

<p class="small">Your own case set, from your own work, saturates later and predicts better.</p>

<p class="cite">OpenAI, "Introducing SWE-bench Verified", 2024, and "Why SWE-bench Verified no longer measures frontier coding capabilities", 2026<br>Jimenez et al., "SWE-bench", 2023; Anthropic, "Demystifying evals for AI agents", 2026-01-09</p>

Note:
Backup. A public benchmark is a shared case set with fixed graders.

- SWE-bench, from Jimenez and colleagues in 2023, grades a coding agent on real GitHub issues. Each case is an issue, a repository, and the project's own tests as the grader.
- OpenAI's Verified subset kept the tasks that people judged to have clear issues and fair tests.
- Saturation: as scores near the ceiling, each gain looks small and tells you less. Anthropic's 2026 evals post reports the rise from 40 percent to over 80 percent in one year.
- Number: OpenAI stopped reporting Verified scores in 2026, after an audit found material issues in 59.4 percent of 138 audited problems. Source: OpenAI, "Why SWE-bench Verified no longer measures frontier coding capabilities", 2026.
- So build a case set from your own work rather than rely on public scores.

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

## Sources: posts and guides (1 of 2)

<ul class="sources">
<li>Sydney Runkle, LangChain, 2026, "The Art of Loop Engineering": <a href="https://www.langchain.com/blog/the-art-of-loop-engineering">langchain.com/blog/the-art-of-loop-engineering</a></li>
<li>Erik Schluntz and Barry Zhang, Anthropic, 2024, "Building effective agents": <a href="https://www.anthropic.com/research/building-effective-agents">anthropic.com/research/building-effective-agents</a></li>
<li>Anthropic, 2025, "Effective context engineering for AI agents": <a href="https://www.anthropic.com/research/effective-context-engineering-for-ai-agents">anthropic.com/research/effective-context-engineering-for-ai-agents</a></li>
<li>Justin Young, Anthropic, 2025, "Effective harnesses for long-running agents": <a href="https://www.anthropic.com/research/effective-harnesses-for-long-running-agents">anthropic.com/research/effective-harnesses-for-long-running-agents</a></li>
<li>Anthropic, 2026, "Demystifying evals for AI agents": <a href="https://www.anthropic.com/research/demystifying-evals-for-ai-agents">anthropic.com/research/demystifying-evals-for-ai-agents</a></li>
<li>Hamel Husain, 2024, "Your AI Product Needs Evals": <a href="https://hamel.dev/blog/posts/evals/index.html">hamel.dev/blog/posts/evals</a></li>
<li>Eugene Yan, 2024, "Evaluating the Effectiveness of LLM-Evaluators (aka LLM-as-Judge)": <a href="https://eugeneyan.com/writing/llm-evaluators/">eugeneyan.com/writing/llm-evaluators</a></li>
<li>Victoria Krakovna et al., Google DeepMind, 2020, "Specification gaming: the flip side of AI ingenuity": <a href="https://deepmind.google/blog/specification-gaming-the-flip-side-of-ai-ingenuity/">deepmind.google/blog/specification-gaming-the-flip-side-of-ai-ingenuity</a></li>
<li>OpenAI, 2024, "Introducing SWE-bench Verified": <a href="https://openai.com/index/introducing-swe-bench-verified/">openai.com/index/introducing-swe-bench-verified</a></li>
</ul>

Note:
Backup. These are the posts and guides cited in the deck and in its notes, with the author or organization, year and link. The diagrams are drawn for this talk and this site; the four-loop picture redraws the idea from the LangChain post, which is credited on that slide.

---

<!-- .slide: id="backup-sources-2" -->

<span class="tag backup">Backup</span>

## Sources: posts and guides (2 of 2)

<ul class="sources">
<li>Pier Paolo Ippolito and Elia Secchi, Google Developers Blog, 2026, "Hill-Climbing Agent Quality with Agents CLI Evaluation": <a href="https://developers.googleblog.com/hill-climbing-agent-quality-with-agents-cli-evaluation/">developers.googleblog.com/hill-climbing-agent-quality-with-agents-cli-evaluation</a></li>
<li>Sydney von Arx, Lawrence Chan and Beth Barnes, METR, 2025, "Recent Frontier Models Are Reward Hacking": <a href="https://metr.org/blog/2025-06-05-recent-reward-hacking/">metr.org/blog/2025-06-05-recent-reward-hacking</a></li>
<li>METR, updated 2026, "Task-Completion Time Horizons of Frontier AI Models": <a href="https://metr.org/time-horizons/">metr.org/time-horizons</a></li>
<li>Sakana AI, 2025, "The Darwin Gödel Machine: AI that improves itself by rewriting its own code": <a href="https://sakana.ai/dgm/">sakana.ai/dgm</a></li>
<li>OpenAI, 2026, "Why SWE-bench Verified no longer measures frontier coding capabilities": <a href="https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/">openai.com/index/why-we-no-longer-evaluate-swe-bench-verified</a></li>
<li>Vivek Trivedy, LangChain, 2026, "Improving Deep Agents with harness engineering": <a href="https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering">langchain.com/blog/improving-deep-agents-with-harness-engineering</a></li>
<li>Aravind Srinivasan et al., OpenAI, 2026, "Building self-improving tax agents with Codex": <a href="https://openai.com/index/building-self-improving-tax-agents-with-codex/">openai.com/index/building-self-improving-tax-agents-with-codex</a></li>
<li>Sergei Wallace and contributors, "eval-ratchet: eval-driven hill climbing for coding-agent harnesses": <a href="https://github.com/sergeiwallace/eval-ratchet">github.com/sergeiwallace/eval-ratchet</a></li>
</ul>

Note:
Backup. The rest of the posts and guides cited in the deck and its notes, with the author or organization, year and link.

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
<li>Yitong Zhang, Ang Li and Yisen Wang, 2026, "The RSI Tax: When Recursive Self-Improvement Is Not Worth the Cost": <a href="https://arxiv.org/abs/2611.13524">arxiv.org/abs/2611.13524</a></li>
</ul>

Note:
Backup. The research papers cited in the deck, first author, year, title and arXiv link. Each paper's own abstract page is the place to start; the slides summarize their ideas and results in my words and do not quote them.

---

<!-- .slide: id="backup-more-reading-posts" -->

<span class="tag backup">Backup</span>

## More reading: posts and guides

<table>
<tr><td>Lilian Weng, Lil'Log, 2026, "Harness Engineering for Self-Improvement"<br><a href="https://lilianweng.github.io/posts/2026-07-04-harness/">lilianweng.github.io/posts/2026-07-04-harness</a></td><td>The map of the field; the evaluator stays outside the loop</td></tr>
<tr><td>Lance Martin, 2026, "Unhobbling agent harnesses"<br><a href="https://claude.dev/blog/unhobbling-agent-harnesses/">claude.dev/blog/unhobbling-agent-harnesses</a></td><td>Rules written for older models now cost money</td></tr>
<tr><td>Shilin Zhu and Shiqi Mei, Runta, 2026, "Introducing FrontierHarness Eval"<br><a href="https://runta.com/blog/introducing-frontierharness-eval/">runta.com/blog/introducing-frontierharness-eval</a></td><td>One model, twelve harness setups, 50.0 to 66.7 percent</td></tr>
<tr><td>Andrej Karpathy, "autoresearch"<br><a href="https://github.com/karpathy/autoresearch">github.com/karpathy/autoresearch</a></td><td>The keep-or-discard loop in code</td></tr>
</table>

<p>Full list: <a href="../../../sections/20-loop-engineering/further-reading.html">the further reading page</a></p>

Note:
Backup. Three posts and one repository to read after the talk.

- Weng's post surveys harness patterns and the loops that improve a harness. Its point for this talk: the evaluator sits outside the loop it judges.
- Martin shows that rules written for older models now cost money: one re-check ritual added about 23 percent to cost, with no gain in performance.
- The FrontierHarness numbers come from one model run in twelve harness setups on 30 tasks.
- In Karpathy's autoresearch, an agent edits one training file, trains for five minutes, then keeps or discards the change. It is the loop from this talk, in code.

---

<!-- .slide: id="backup-more-reading-research" -->

<span class="tag backup">Backup</span>

## More reading: research (2026)

<table>
<tr><td>Yi Wang et al., "LoopArena"<br><a href="https://arxiv.org/abs/2608.28281">arxiv.org/abs/2608.28281</a></td><td>Best full-task success was 36.25 percent</td></tr>
<tr><td>Zhiyong Cao et al., "Trial by Trace"<br><a href="https://arxiv.org/abs/2610.32285">arxiv.org/abs/2610.32285</a></td><td>31.1 percent of runs passed the task and failed a harness check</td></tr>
<tr><td>Wenxuan Ding et al., "Harness-Delta Attribution"<br><a href="https://arxiv.org/abs/2610.22466">arxiv.org/abs/2610.22466</a></td><td>Overfitting explained 54 percent of gains on average</td></tr>
<tr><td>Víctor Gallego, "Gaming Without an Attacker"<br><a href="https://arxiv.org/abs/2608.08722">arxiv.org/abs/2608.08722</a></td><td>16 of 53 search wins failed on held-out settings</td></tr>
</table>

<p>Full list: <a href="../../../sections/20-loop-engineering/further-reading.html">the further reading page</a></p>

Note:
Backup. Four 2026 papers that measure loops and harnesses, with one number from each.

- LoopArena has a model steer a fixed coding agent round by round. The best controller finished 36.25 percent of tasks.
- Trial by Trace scores the harness apart from the agent. In 31.1 percent of runs the task passed and a harness check failed.
- Harness-Delta Attribution splits a gain into overfitting, extra compute and the rest. Overfitting was 54 percent on average.
- Gallego found that 16 of 53 wins from an automated search did not hold on held-out settings, with no prompt to cheat.
