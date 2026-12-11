---
title: "Hill-climbing and quality ratchets"
parent: "Goals and loops"
grand_parent: "Orchestration and workflows"
nav_order: 1
last_updated: "2026-12-11"
---

{% include page_nav.html %}

# Hill-climbing and quality ratchets

How to run a hill-climb and a quality ratchet yourself: the loop, the measure, the commands and the script.

**Key points**

- Hill-climbing is a loop with a measurement in it: run and measure, change one thing, keep the change only if the measure improved.
- A quality ratchet applies the same rule to a whole codebase: a number may improve, and a change that makes it worse is refused.
- A climb that accepts only improvements can stop on a local maximum.
- An agent can raise a measure without improving the behaviour behind it, so pair the measure with a check on the real behaviour.

![A classification prompt scored on 50 fixed examples over five rounds. The baseline is 38. Round 1 scores 42 and is kept. Round 2 scores 41 and is reverted. Round 3 scores 45 and is kept. Round 4 scores 45, no gain, and is reverted. Round 5 scores 44 and is reverted. A dashed line shows the best so far stepping from 38 to 42 to 45. After two rounds in a row with no gain the loop stops at 45 of 50.]({{ '/assets/images/10-orchestration/climb-rounds.svg' | relative_url }}){: style="width:100%;max-width:72rem"}

*The worked example on this page as a chart. Diagram drawn for this page.*

## Words on this page

| Word | Meaning |
|---|---|
| Hill-climbing | a loop that keeps a change only if a score improves |
| Baseline | the score before any change |
| Local maximum | a peak that is not the highest one |
| Ratchet | a check that lets a number improve and never worsen |
| Lint warning | a flag raised by a tool that checks code style |
| Revert | undo a change and return to the earlier version |

Read more: [Goals and loops]({{ '/sections/10-orchestration/goals-and-loops.html' | relative_url }}), the page this is a sub-topic of, [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }}), the talk page on what goes wrong.

## The loop: four rules

1. Measure before changing anything. Without a baseline there is no "better".
2. Change one thing per round, so a result has one cause.
3. Keep a change only if the measure improved and nothing else broke.
4. Stop at a limit: a round count, a target, or a run of rounds with no gain.

Read more: [the loop as a flow chart]({{ '/assets/images/diagrams/10-orchestration/hill-climb-flow.svg' | relative_url }}) (made with archify), [Anatomy of an eval-driven loop]({{ '/sections/20-loop-engineering/anatomy-of-an-eval-loop.html' | relative_url }}).

## Why it matters: one climb, round by round

A classification prompt is tested on 50 fixed examples with known answers, and after two rounds in a row with no gain the loop stops at 45/50.

| Round | Change | Pass rate | Kept? |
|---|---|---|---|
| 0 | Baseline | 38/50 | |
| 1 | Add two labelled examples to the prompt | 42/50 | Yes |
| 2 | Reword the category definitions | 41/50 | No, reverted |
| 3 | Ask for the reason before the label | 45/50 | Yes |
| 4 | Lower temperature | 45/50 | No gain, reverted |
| 5 | Split one ambiguous category in two | 44/50 | No, reverted |

<details markdown="1">
<summary>What the five remaining failures were</summary>

The loop reports the five remaining failures for a person to look at. They turn out to be examples with disputed answers.

</details>

Read more: [The ratchet]({{ '/sections/20-loop-engineering/the-ratchet.html' | relative_url }}), [Evaluations]({{ '/sections/24-evaluations/' | relative_url }}).

## How it works: what makes a good measure

An agent can raise a measure without improving the behaviour behind it, for example by special-casing the benchmark's examples, so pair every measure with a check that the real behaviour still works, such as the full test suite.

| Good measure | Why | Weak measure | Why |
|---|---|---|---|
| Test suite wall time | Objective, cheap to rerun | "Code looks cleaner" | No number |
| Pass rate of a prompt on 50 fixed examples | Fixed set, comparable | Pass rate on new examples each round | A change in score can come from the new examples |
| Count of lint warnings | Exact | Lines of code | Fewer lines can be worse code |

Read more: [Graders: deterministic first]({{ '/sections/24-evaluations/graders.html' | relative_url }}), [Test tampering and oracle integrity]({{ '/sections/12-testing/oracle-integrity.html' | relative_url }}).

## Running a climb in Claude Code

Two ways run the loop without you driving each round.

| Way | How | Bound |
|---|---|---|
| A `/goal` | Command A below | The turn clause |
| A dynamic workflow | Prompt B below, typed in plain words | The no-progress rule, and the 1,000-agent run cap |

<details markdown="1">
<summary>Command A and prompt B</summary>

```text
# A: a /goal with a turn clause
/goal tests/test_classify.py pass rate printed after each change
reaches 46/50, keeping only changes that raise it; or stop after
8 turns

# B: a dynamic workflow prompt
use a workflow to run the benchmark, change one thing, keep it only
if the score rises, and stop when two rounds in a row make no
progress
```

The second phrasing follows an example prompt in the Claude Code workflows docs ("keep fixing the reported errors until the type check passes or two rounds in a row make no progress").

</details>

<details markdown="1">
<summary>Example: one round, step by step</summary>

1. Read the baseline from the last kept commit.
2. Make one change and commit it on a branch.
3. Run the benchmark and print the score.
4. Compare.
   - Better and nothing else broke: keep the commit; it is the new baseline.
   - Not better: `git revert` the commit.
5. Record the round in a results table, so the history survives a compaction.

</details>

Read more: [Goals and loops]({{ '/sections/10-orchestration/goals-and-loops.html' | relative_url }}), [Orchestrate subagents at scale with dynamic workflows](https://code.claude.com/docs/en/workflows.md) (Claude Code docs).

## Quality ratchets

A ratchet records the current value of a quality number (lint warnings, type errors, test coverage, complexity) and refuses any change that makes it worse, and improvements lower the recorded value, so the bar moves only one way.

```text
lint_warnings: 212 -> 209   improved, baseline lowered
type_errors:    37 -> 38    REFUSED: one new type error in export.py:88
```

<details markdown="1">
<summary>The baseline file the check compares against</summary>

`quality-baseline.json`, committed with the code and lowered automatically when a change improves a number:

```json
{
  "lint_warnings": 212,
  "type_errors": 37,
  "functions_over_complexity_15": 9
}
```

A check on every commit compares the new counts with the file.

</details>

Read more: [The ratchet]({{ '/sections/20-loop-engineering/the-ratchet.html' | relative_url }}), [Hooks, scripts and linters]({{ '/sections/06-hooks-scripts-and-linters/' | relative_url }}).

## Ratchet or target

| | Target ("zero warnings by June") | Ratchet |
|---|---|---|
| Asks of each change | Nothing until the deadline | Leave the number no worse |
| Failure mode | All or nothing; gets postponed | A legitimate regression needs an explicit exception |
| Progress | In one push near the deadline | A little with every improving change |
| Enforced by | A person remembering | A check on every commit |

Read more: [Complexity creep and pruning]({{ '/sections/17-building-a-harness/complexity-creep.html' | relative_url }}).

## Where the ratchet runs

The script does the enforcing, and a context-file line asking agents to "keep warnings down" is the second layer.

| Layer | Where | What it catches |
|---|---|---|
| Pre-commit hook | On the developer's or agent's machine | A regression before it is committed |
| CI job | On every pull request | A regression from any client, including one that skipped the hook |

<details markdown="1">
<summary>A minimal ratchet for one number</summary>

```python
#!/usr/bin/env python3
"""Fail if lint warnings rose; lower the baseline when they fell."""
import json
import pathlib
import subprocess
import sys

BASE = pathlib.Path("quality-baseline.json")
out = subprocess.run(["ruff", "check", ".", "--output-format", "json"],
                     capture_output=True, text=True)
count = len(json.loads(out.stdout or "[]"))
data = json.loads(BASE.read_text())
base = data["lint_warnings"]
if count > base:
    sys.exit(f"lint warnings rose from {base} to {count}: fix the new ones")
if count < base:
    data["lint_warnings"] = count
    BASE.write_text(json.dumps(data) + "\n")
    print(f"lint warnings fell from {base} to {count}: baseline lowered")
```

</details>

Read more: [Hooks, scripts and linters]({{ '/sections/06-hooks-scripts-and-linters/' | relative_url }}), [Context files]({{ '/sections/04-context-files/' | relative_url }}).

## Local maxima

Hill-climbing accepts only changes that improve the measure, one small step at a time, so a climb that starts near the lower peak stops on top of it.

![A surface with two peaks: a lower peak near the origin and a higher peak further along. A climb that starts near the lower peak and only accepts improvements stops on top of it.]({{ '/assets/images/10-orchestration/local-maximum.png' | relative_url }}){: style="width:100%;max-width:40rem"}

*Two peaks on one surface. Image by Headlessplatter, released into the public domain. Source: [File:Local maximum.png on Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Local_maximum.png).*

<details markdown="1">
<summary>Why the loop stops there, and two ways to respond</summary>

Starting near the lower peak, every small step away from its top makes the measure worse, so the loop stops there even though a higher peak exists. For agent work this shows up as a run of rounds with no gain, as in the prompt example above.

1. Try a larger change for one round.
   - For a prompt: a different structure, such as asking for the reason before the label, in place of another wording tweak.
2. Restart from a different baseline and climb again, then keep the better of the two results.

</details>

Read more: [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }}), [Negative controls and ablations]({{ '/sections/24-evaluations/controls-and-ablations.html' | relative_url }}).

## In a chat app and in a coding agent

The same loop works by hand on a prompt you reuse in a chat app.

| Step | In a coding agent | In Claude Desktop, claude.ai or Copilot Chat |
|---|---|---|
| Baseline | run the benchmark and print the score | run your prompt on five saved examples and count the good answers |
| One change | one commit on a branch | one edit to your instructions |
| Keep or revert | keep the commit, or `git revert` it | keep the edit, or paste the earlier instructions back |
| Stop | a turn clause or a no-progress rule | stop after two edits in a row with no gain |

Read more: [Harness habits in a chat app]({{ '/sections/19-chat-and-desktop-clients/harness-habits-in-a-chat-app.html' | relative_url }}), [Start here: loops without a custom harness]({{ '/sections/20-loop-engineering/beginner-on-ramp.html' | relative_url }}).

## What goes wrong

| Pitfall | What helps |
|---|---|
| Two changes in one round | One change per round, so the result has one cause |
| A measure the agent can game | Pair it with the full test suite or a held-out set |
| A climb that stalls on a local maximum | One larger change, or a restart from another baseline |
| A loop with no stop | A round cap, a target, or a no-progress rule |
| A ratchet with no exception path | Reviewed, counted exceptions in the code |

Read more: [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }}), [Verification, trust and incentives]({{ '/sections/21-agent-management-science/verification-and-trust.html' | relative_url }}).

## Try it

{: .new-title }
> Try this Monday
>
> 1. In Claude Desktop, claude.ai or Copilot Chat, save five example inputs for a prompt you reuse, and count how many answers are good today.
> 2. Change one thing in the prompt and run the five again. Keep the change only if the count rises.
> 3. In a codebase, record one number your linter prints today, and fail any change that raises it.

## Examples from my own harness

- A quality ratchet that lets code-quality numbers improve and refuses a change that makes them worse.
  - Agent-written changes run the same check as mine.
  - An agent cannot trade a passing feature for a new pile of warnings.
- To start: record one number your linter prints today, and fail any change that raises it.

Read more: [Building your own harness]({{ '/sections/17-building-a-harness/' | relative_url }}), [Hooks, scripts and linters]({{ '/sections/06-hooks-scripts-and-linters/' | relative_url }}).

## Next

- [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }}): what goes wrong when a loop climbs a score.
- [The ratchet]({{ '/sections/20-loop-engineering/the-ratchet.html' | relative_url }}): the keep-best rule inside an eval-driven loop.
- [Goals and loops]({{ '/sections/10-orchestration/goals-and-loops.html' | relative_url }}): `/goal`, `/loop` and Stop hooks.

## Sources

- Workflow prompt pattern ("until ... two rounds in a row make no progress"): [Orchestrate subagents at scale with dynamic workflows (Claude Code docs)](https://code.claude.com/docs/en/workflows.md), verified 2026-11-09.
- `/goal` turn clauses: [Keep Claude working toward a goal (Claude Code docs)](https://code.claude.com/docs/en/goal.md), verified 2026-11-09.
- Local maximum image: [File:Local maximum.png on Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Local_maximum.png), public domain, fetched 2026-11-09.
- The chat-app comparison is this site's own.

{% include page_nav.html %}
