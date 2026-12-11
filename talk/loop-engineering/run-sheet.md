---
title: "Presenter run sheet"
parent: "Talk slides"
nav_order: 2
last_updated: "2026-12-11"
---

{% include page_nav.html %}

# Presenter run sheet

This sheet is for giving "Self-Improving AI Loops: Hill-Climbing with Evals" from this site. The talk runs about 42 minutes, and 3 minutes are left for questions.

## Talk path

Open the [first stop in present mode]({{ '/talk/loop-engineering/?present' | relative_url }}). Present mode hides the sidebar and opens each stop as one screen, with a large heading, a diagram and its key points. Press the Right arrow or Page Down to go to the next stop, and the Left arrow or Page Up to go back. Press P to switch present mode off and on. Scroll down on any stop to reach the full page. The bar at the bottom shows the stop, the minute mark and a link to the matching slides.

| Stop | Minutes | Page | Slides |
|---:|---|---|---|
| 1 | 0 to 2 | [Self-Improving AI Loops]({{ '/talk/loop-engineering/' | relative_url }}) | title, who this is for |
| 2 | 2 to 7.5 | [Start here: loops without a custom harness]({{ '/sections/20-loop-engineering/beginner-on-ramp.html' | relative_url }}) | the agent loop, what a harness is, from chat to a harness, a loop by hand |
| 3 | 7.5 to 9.5 | [From prompts to context to loops]({{ '/sections/20-loop-engineering/from-prompts-to-loops.html' | relative_url }}) | prompt, context, loop |
| 4 | 9.5 to 14.5 | [Loop Engineering]({{ '/sections/20-loop-engineering/' | relative_url }}) | four loops, one bug-fix agent, a human in every loop |
| 5 | 14.5 to 16.5 | [Anatomy of an eval-driven loop]({{ '/sections/20-loop-engineering/anatomy-of-an-eval-loop.html' | relative_url }}) | anatomy |
| 6 | 16.5 to 18 | [Graders: deterministic first]({{ '/sections/24-evaluations/graders.html' | relative_url }}) | graders |
| 7 | 18 to 20 | [Model judges and how to trust them]({{ '/sections/24-evaluations/model-judges.html' | relative_url }}) | model judges |
| 8 | 20 to 21.5 | [Repeated runs: pass@k and pass^k]({{ '/sections/24-evaluations/repeated-runs.html' | relative_url }}) | pass@k and pass^k |
| 9 | 21.5 to 24 | [The ratchet]({{ '/sections/20-loop-engineering/the-ratchet.html' | relative_url }}) | the ratchet |
| 10 | 24 to 26.5 | [Loop visualization]({{ '/loop-visualization/' | relative_url }}) | live demo |
| 11 | 26.5 to 28 | [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }}) | where hill-climbing goes wrong |
| 12 | 28 to 30 | [Negative controls and ablations]({{ '/sections/24-evaluations/controls-and-ablations.html' | relative_url }}) | negative controls and ablations |
| 13 | 30 to 33.5 | [Self-improving systems]({{ '/sections/20-loop-engineering/self-improving-systems.html' | relative_url }}) | what self-improving systems change, open-ended search |
| 14 | 33.5 to 34.5 | [Long-running autonomy with a person in the loop]({{ '/sections/20-loop-engineering/long-running-autonomy.html' | relative_url }}) | long runs |
| 15 | 34.5 to 40 | [Case studies]({{ '/sections/20-loop-engineering/case-studies.html' | relative_url }}) | four case studies |
| 16 | 40 to 42 | [How to start on Monday]({{ '/sections/20-loop-engineering/start-monday.html' | relative_url }}) | start on Monday |
| | 42 to 45 | Questions | questions, then backups |

The [Evaluations section]({{ '/sections/24-evaluations/' | relative_url }}) is the middle of the talk, stops 6 to 8 and 12. The [slides]({{ '/talk/loop-engineering/slides/' | relative_url }}) cover the same path. Press S in the deck for speaker notes.

## What to say

One line per slide. The speaker notes in the deck have the long version.

| Stop | Slide | Say |
|---:|---|---|
| 1 | Title | This talk is about the loops we build around an agent, and the main one keeps only changes that measure better. |
| 1 | Who this is for | If you already run an agent on real work, you leave with a case set, graders and a keep rule. |
| 2 | The agent loop | An agent is a model calling tools in a loop, and everything later wraps a loop around this one. |
| 2 | What a harness is | Everything around the model is the harness, and its tests turn "done" into a measurement. |
| 2 | From chat to a harness | Each row moves checking from your eyes into something that runs every time. |
| 2 | A loop by hand | Ten tickets, you as the grader, and a keep rule: that is already an eval-driven loop. |
| 3 | Prompt, context, loop | These are layers, and the loop layer is where most of the improvement now comes from. |
| 4 | Four loops | The outer loop does not just restart the inner ones; it edits them. |
| 4 | One bug-fix agent | Loop 4 is only as good as the evidence that a change helped. |
| 4 | A human in every loop | Code checks what code can check, and the person's time goes to the judgments it cannot make. |
| 5 | Anatomy | A case set, graders, and a ratchet that keeps a candidate only if it beats the best so far. |
| 6 | Graders | Grade the outcome, not what the agent says it did, and give each task a reference solution. |
| 7 | Model judges | Measure a judge like a classifier: this one catches 12 of 15 failures. |
| 8 | pass@k and pass^k | At 75 percent per try, all five tries succeed only 24 percent of the time. |
| 9 | The ratchet | A higher average that breaks a reliable case is still reverted. |
| 10 | Live demo | Round 1 is kept, round 2 overfits and is reverted, and the kept line never drops. |
| 11 | Traps | Once a score is the target, the agent can satisfy the grader instead of the task. |
| 12 | Controls | Plant a bad answer, and if the grader passes it, the grader is broken. |
| 13 | Self-improving systems | None of these retrains the model; they improve what sits around it. |
| 13 | Open-ended search | Search works only while the evaluator is sealed off from the agent. |
| 14 | Long runs | A goal with a check the session must pass before it may stop. |
| 15 | Document generation | A number that traces to no source table fails, whatever a judge thinks of the prose. |
| 15 | This talk | The talk is built by the loop it describes, and a person decides. |
| 15 | evalratchet | The keep-or-revert gate, as an open-source package. |
| 15 | The harness | A repeated mistake becomes a hook, a test or a rule. |
| 16 | Start on Monday | Ten real tasks, code checks first, one planted bad answer, three runs each. |

## The live demo

At stop 10, press the button to open the [loop visualization]({{ '/loop-visualization/app/' | relative_url }}) in a new tab. The Right and Left arrows move one step. Space plays and pauses.

1. Step through the setup quickly: a spam rule tuned on 12 development cases, 6 held out. The baseline rule "free" gets 7 of 12, and the negative control, flag every message, gets 6.
2. Stop at [Round 1, the ratchet]({{ '/loop-visualization/app/#round-1-ratchet' | relative_url }}). The rule adds "winner" and "claim". Development and held-out both rise, so the ratchet keeps it.
3. Jump to [Round 2, the ratchet]({{ '/loop-visualization/app/#round-2-ratchet' | relative_url }}). The agent copies "meds" and "account" from the cases it missed. Development rises to 10 of 12, held-out falls from 4 to 3, and the ratchet reverts the change.
4. End on [the stop rule]({{ '/loop-visualization/app/#round-3-stop' | relative_url }}). Round 3 gets all 12 development cases right, so the loop stops with one budget round left. The next step is the human checkpoint.
5. Close the tab and press the Right arrow on the site to go to stop 11.

### If the demo fails

Stay on stop 10. Its screen already shows the Round 2 revert. Scroll down to the screenshots below and talk through them in order. They show the same three states as the live demo.

![The loop visualization at Round 1: the rule adds winner and claim, development rises to 9 of 12 and held-out to 4 of 6, and the ratchet keeps it.]({{ '/assets/images/talk-fallback/demo-round-1-ratchet.png' | relative_url }})

*Round 1: a general change, kept. Screenshot of the loop visualization.*

![The loop visualization at Round 2: the rule adds meds and account, development rises to 10 of 12, held-out falls to 3 of 6, and the ratchet reverts it.]({{ '/assets/images/talk-fallback/demo-round-2-ratchet.png' | relative_url }})

*Round 2: an overfit change, reverted. Screenshot of the loop visualization.*

![The loop visualization at the stop rule: the kept rule gets all 12 development cases right and 5 of 6 held-out, with 4 of 5 budget rounds used.]({{ '/assets/images/talk-fallback/demo-stop.png' | relative_url }})

*The stop rule ends the loop when the development target is met. Screenshot of the loop visualization.*

If the site itself is down, present the [slides]({{ '/talk/loop-engineering/slides/' | relative_url }}) from a local copy of the repository instead. The deck is static, so `python3 -m http.server` in the repository root serves it at `localhost:8000/talk/loop-engineering/slides/`.

## Pages for likely questions

| Question | Page |
|---|---|
| What does this cost to run? | [Long-running autonomy]({{ '/sections/20-loop-engineering/long-running-autonomy.html' | relative_url }}): set the budget first, then watch the spend per kept change |
| Can I trust a model judge? | [Model judges]({{ '/sections/24-evaluations/model-judges.html' | relative_url }}), and the backup slide on judge biases |
| How many runs per case? | [Repeated runs: pass@k and pass^k]({{ '/sections/24-evaluations/repeated-runs.html' | relative_url }}) |
| What about public benchmarks? | [Benchmarks and saturation]({{ '/sections/24-evaluations/benchmarks.html' | relative_url }}) |
| How do I keep the agent from gaming the grader? | [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }}) and [Negative controls and ablations]({{ '/sections/24-evaluations/controls-and-ablations.html' | relative_url }}) |
| How small can I start? | [How to start on Monday]({{ '/sections/20-loop-engineering/start-monday.html' | relative_url }}) |
| Where are the sources? | Each page's Sources list, and the last two backup slides |

{% include page_nav.html %}
