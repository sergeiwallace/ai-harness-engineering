---
title: "Goals and loops"
parent: "Orchestration and workflows"
nav_order: 3
has_children: true
has_toc: false
redirect_from:
  - /sections/10-orchestration/detail.html
last_updated: "2026-12-11"
---

{% include page_nav.html %}

# Goals and loops

A goal keeps an agent working until a condition is met, a loop repeats a prompt on a schedule, and both need an exit and a limit.

**Key points**

- `/goal` starts turn after turn until a small model judges the condition met or impossible.
- That model reads only what was printed, so the condition has to name printed evidence.
- A Stop hook runs the check itself, for every session in its scope.
- `/loop` repeats a prompt on an interval or at Claude's own pace, for up to 30 days.
- Write the end state down, so the next session knows where things stand.

![Four boxes in a row. You set the condition. The agent works one turn and prints its output. The evaluator reads only what was printed. If the condition is not yet met, the agent gets another turn with the reason. If it is met or impossible, the goal clears.]({{ '/assets/images/10-orchestration/goal-loop.svg' | relative_url }}){: style="width:100%;max-width:72rem"}

*One goal, from condition to verdict. The evaluator is emphasised: it judges only what was printed. Diagram drawn for this page.*

## Words on this page

| Word | Meaning |
|---|---|
| Turn | one round of the agent working, then stopping |
| Goal | a condition the agent keeps working toward |
| Evaluator | a small model that judges whether the goal is met |
| Stop hook | a script that runs when the agent tries to stop |
| Loop | a prompt repeated on a schedule |
| Tracker | the list of tasks and their states |

Read more: [Orchestration and workflows]({{ '/sections/10-orchestration/' | relative_url }}), which is the short version, [Loop Engineering]({{ '/sections/20-loop-engineering/' | relative_url }}), for the loops built around a goal: graders, a keep-best ratchet, budgets, review cadence and self-improving systems.

## Why it matters: three ways to keep a session running

Each one turns a single answer into sustained work, so each needs an exit condition and a limit.

| Approach | Next turn starts when | Stops when | Lives in |
|---|---|---|---|
| `/goal` | The previous turn finishes | A model judges the condition met or impossible, a turn fails on an error you must fix, or you clear it | The current session only |
| `/loop` | An interval elapses, or one Claude picks | You stop it, Claude ends a self-paced loop, or 30 days pass | The current session; restored on resume |
| Stop hook | The previous turn finishes | Your script or prompt allows the stop | A settings file; every session in its scope |

<details markdown="1">
<summary>Where auto mode fits</summary>

Auto mode is a different thing: it approves tool calls inside a turn but never starts a new turn. It pairs with `/goal` for unattended runs.

</details>

Read more: [Long-running autonomy with a person in the loop]({{ '/sections/20-loop-engineering/long-running-autonomy.html' | relative_url }}), [Keep Claude working toward a goal](https://code.claude.com/docs/en/goal.md) (Claude Code docs).

## How `/goal` works

Under the hood, `/goal` is a session-scoped prompt-based Stop hook.

1. You set the goal: `/goal <condition>`. Setting it starts a turn at once, with the condition as the instruction.
2. The agent works a turn and ends it.
3. Claude Code sends the condition and the conversation to the configured small fast model.
   - It calls no tools and reads no files.
   - It returns one of three verdicts, each with a short reason.
4. The verdict decides what happens next.

Read more: [one run as a sequence diagram]({{ '/assets/images/10-orchestration/goal-run.svg' | relative_url }}) (made with archify), [Anatomy of an eval-driven loop]({{ '/sections/20-loop-engineering/anatomy-of-an-eval-loop.html' | relative_url }}), [Hooks, scripts and linters]({{ '/sections/06-hooks-scripts-and-linters/' | relative_url }}).

## The three verdicts

| Verdict | What happens |
|---|---|
| Not yet met | The agent starts another turn, with the reason as guidance |
| Met | The goal clears and an achieved entry is recorded |
| Impossible | The goal clears and a failed entry is recorded with the reason |

Read more: [Graders: deterministic first]({{ '/sections/24-evaluations/graders.html' | relative_url }}), [Model judges and how to trust them]({{ '/sections/24-evaluations/model-judges.html' | relative_url }}).

## Managing a goal

A goal is restored when you resume the session, with its turn count, timer and token baseline reset.

| Command | Does |
|---|---|
| `/goal <condition>` | Sets a goal (one per session; a new one replaces the old) |
| `/goal` | Shows the condition, running time, turns evaluated, token spend and the evaluator's last reason |
| `/goal clear` | Removes it; `stop`, `off`, `reset`, `none` and `cancel` also work, and `/clear` removes it too |
| `claude -p "/goal <condition>"` | Runs the whole loop in one non-interactive call; add `--output-format stream-json --verbose` to watch it |

<details markdown="1">
<summary>Settings: the evaluator model and the check-in interval</summary>

| Setting | Effect |
|---|---|
| `ANTHROPIC_DEFAULT_HAIKU_MODEL` | Picks the evaluator model; it also changes every other use of the small fast model |
| `CLAUDE_CODE_GOAL_CHECKIN_MINUTES` | First check-in interval while background work keeps a goal waiting (30 by default); `0` turns off check-ins and automatic retries |

</details>

Read more: [Keep Claude working toward a goal](https://code.claude.com/docs/en/goal.md) (Claude Code docs), [Claude Code and Codex basics]({{ '/sections/03-claude-code-and-codex/' | relative_url }}).

## What the evaluator can and cannot see

So the condition has to name evidence the agent will print.

| Can see | Cannot see |
|---|---|
| Everything printed in the conversation | Files on disk |
| Command output the agent showed | Whether a command was really run, if its output was not shown |
| The agent's own claims | Whether those claims are true |

<details markdown="1">
<summary>Compare two conditions</summary>

- "The bug is fixed" invites the agent to say so.
- "The regression test's output, shown after the last change, reports it passing" asks for output the evaluator can read.

</details>

Read more: [Verification and trust]({{ '/sections/21-agent-management-science/verification-and-trust.html' | relative_url }}), [Test tampering and oracle integrity]({{ '/sections/12-testing/oracle-integrity.html' | relative_url }}).

## Writing a condition

A condition the evaluator can judge has five properties.

| Property | Question it answers | Missing it looks like |
|---|---|---|
| One measurable end state | What does done look like? | "Improve the docs" |
| A stated check | What printed output proves it? | "The bug is fixed" |
| Constraints | What must not change on the way? | Tests "fixed" by editing them |
| A bound | When should it stop trying? | It runs until it stops making progress |
| A way out | What if it cannot finish? | It spins to the bound |

<details markdown="1">
<summary>Length, bounds and three rules</summary>

A condition can be up to 4,000 characters. To bound a goal, put a turn or time clause in the condition, such as "or stop after 20 turns"; Claude reports progress against it and the evaluator judges it.

- Name the evidence. Say which output proves the condition, and that it must appear after the last change.
- Make it finite. "All tasks done" needs a list of tasks. Name the list or the place it lives.
- Say what counts as blocked. Tell the agent what to report when it cannot finish, so a blocked goal ends with a report and does not spin.

</details>

Read more: [Prompting Claude Opus 5.5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5) (Claude Platform docs), [How to start on Monday]({{ '/sections/20-loop-engineering/start-monday.html' | relative_url }}).

## A weak condition and a checkable one

| Weak | Checkable |
|---|---|
| Fix the flaky test | `test_upload_retry` has passed 20 times in a row, shown by the loop's printed output after the last change; or stop after 10 turns |
| Finish the docs | Every page listed in `docs/index.md` exists and the link checker's printed output shows 0 broken links |
| Work through the backlog | Every in-progress task in the tracker is closed or marked blocked with its reason, shown by the tracker's printed list |

<details markdown="1">
<summary>Example: a full goal</summary>

```text
/goal Every in-progress task in the tracker is either closed with
its commit named, or marked blocked with what unblocks it. Print
the tracker's list of in-progress tasks as the last thing you do;
it must be empty or contain only blocked tasks with reasons. No
test file may be edited to make a test pass. Or stop after 30
turns and report what is left.
```

</details>

Read more: [Hill-climbing and quality ratchets]({{ '/sections/10-orchestration/hill-climbing.html' | relative_url }}), [The ratchet]({{ '/sections/20-loop-engineering/the-ratchet.html' | relative_url }}).

## A Stop hook as an enforced goal

`/goal` relies on a model reading what the agent printed, and a Stop hook can run the check itself.

- "Done" is decided by the check, and not by the agent's account of it.
- The hook lives in a settings file, so it applies to every session in that scope without anyone typing it.
- It is the systems approach applied to finishing: the condition is enforced by a tool, and a written "run the tests before you stop" becomes the second layer.

Read more: [Hooks, scripts and linters]({{ '/sections/06-hooks-scripts-and-linters/' | relative_url }}), [Automate actions with hooks](https://code.claude.com/docs/en/hooks-guide.md) (Claude Code docs).

## How a Stop hook works

1. Claude finishes a turn and is about to stop.
2. Claude Code runs the hook, passing JSON on standard input, including `stop_hook_active` (true when an earlier Stop hook already kept Claude going).
3. The hook decides.
   - Exit code 0: Claude stops.
   - Exit code 2: Claude does not stop; the hook's standard error is given to Claude as the reason, and it keeps working.
4. Claude Code overrides a hook that blocks eight times in a row with no tool call in between; `CLAUDE_CODE_STOP_HOOK_BLOCK_CAP` raises the cap.

<details markdown="1">
<summary>Example: do not stop while tests fail</summary>

```bash
#!/usr/bin/env bash
# Stop hook: keep working while the export tests fail.
# Allows the stop on a second consecutive block, so a
# stuck run ends and reports.
input="$(cat)"
if [[ "$(jq -r '.stop_hook_active' <<<"$input")" == "true" ]]; then
  exit 0
fi
# No change in this area since main: no check needed.
if git diff --quiet origin/main -- src/export; then
  exit 0
fi
if ! out="$(pytest tests/export -q 2>&1)"; then
  printf 'tests/export still fails:\n%s\n' \
    "$(tail -n 20 <<<"$out")" >&2
  exit 2
fi
exit 0
```

Registered in `.claude/settings.json`:

```json
{
  "hooks": {
    "Stop": [
      { "hooks": [
        { "type": "command", "command": "tools/stop-tests.sh" }
      ] }
    ]
  }
}
```

</details>

Read more: [Hooks reference](https://code.claude.com/docs/en/hooks.md) (Claude Code docs), [Hooks, scripts and linters]({{ '/sections/06-hooks-scripts-and-linters/' | relative_url }}).

## `/goal` or a Stop hook

| | `/goal` | Stop hook running a script |
|---|---|---|
| Who judges | A small model reading the conversation | Your script |
| Sees | Only printed output | The repository, the tests, anything a script can run |
| Scope | One session, typed each time | Every session in the settings scope |
| Best for | Ad hoc, judgment-shaped conditions | Checks that must always hold |

Read more: [Graders: deterministic first]({{ '/sections/24-evaluations/graders.html' | relative_url }}), [Verification and trust]({{ '/sections/21-agent-management-science/verification-and-trust.html' | relative_url }}).

## `/loop` and scheduled tasks

`/loop` repeats a prompt while the session stays open.

| You type | What happens |
|---|---|
| `/loop 5m check the deploy` | Runs on a fixed schedule; units `s`, `m`, `h`, `d`, rounded to cron's one-minute steps |
| `/loop check whether CI passed and address review comments` | Self-paced: Claude picks a delay between one minute and one hour each time, and says why |
| `/loop` | Runs a built-in maintenance prompt, or your `.claude/loop.md` (project) or `~/.claude/loop.md` (user) |
| `/loop 20m /review-pr 1234` | Re-runs a skill each time, if Claude is allowed to invoke it |

<details markdown="1">
<summary>Three uses, with the words to type</summary>

| Use | Example |
|---|---|
| Watch a deploy | `/loop 5m check the deploy status and stop when it is live or failed` |
| Follow a pull request | `/loop 30m read new review comments and answer the ones you can` |
| A one-time reminder | `in 45 minutes, check whether the integration tests passed` (plain words, no `/loop`) |

</details>

Read more: [Run prompts on a schedule](https://code.claude.com/docs/en/scheduled-tasks.md) (Claude Code docs), [Long-running autonomy with a person in the loop]({{ '/sections/20-loop-engineering/long-running-autonomy.html' | relative_url }}).

## Stopping a loop

- A self-paced loop: press `Esc` while it waits, or let Claude end it when the work is done.
- A fixed-interval loop: ask Claude to cancel it ("cancel the deploy check loop"); `Esc` does not stop it.
- Any recurring task expires 30 days after creation, after one final run (7 days before Claude Code v2.1.330).

Read more: [Run prompts on a schedule](https://code.claude.com/docs/en/scheduled-tasks.md) (Claude Code docs).

## Loop limits and behaviour

For work that should run without an open session, use cloud scheduled tasks, Desktop scheduled tasks or a scheduled CI job.

| Item | Value |
|---|---|
| Scheduled tasks per session | Up to 50 |
| When a task fires | Between your turns, never mid-response |
| Missed runs | No catch-up: one run when Claude becomes idle |
| Timing | Recurring tasks run a little late on purpose (jitter), up to half the interval and at most 30 minutes |
| Underlying tools | `CronCreate`, `CronList`, `CronDelete` |
| Turning it off | `CLAUDE_CODE_DISABLE_CRON=1` |

Read more: [Chat, Projects, Cowork, Code and mobile]({{ '/sections/19-chat-and-desktop-clients/tabs-and-surfaces.html' | relative_url }}), [Run prompts on a schedule](https://code.claude.com/docs/en/scheduled-tasks.md) (Claude Code docs).

## How goals and loops end

In each case, write the end state to the tracker or a notes file, so the next session knows where things stand.

| Ending | `/goal` | `/loop` | Stop hook |
|---|---|---|---|
| Work done | Evaluator says met | Claude ends a self-paced loop | Script exits 0 |
| Cannot be done | Evaluator says impossible | You cancel it | Block cap reached |
| Stalled | No tool calls for several turns: control returns to you, goal still set | 30-day expiry | Block cap reached |
| Error | Auth, credit, unrecoverable context overflow or unavailable model clears it; other errors retry or pause | | |
| You end it | `/goal clear` | `Esc` or ask to cancel | Remove the hook |

<details markdown="1">
<summary>What a good stop report says</summary>

```text
Stopped at the turn limit (30).
Done: 4 of 6 tasks closed (commits named above).
Left: task 5 waits on a credential only a person can renew;
      task 6 fails a test that also fails on main (output above).
Next: renew the credential, then rerun task 5.
```

</details>

Read more: [Long-running autonomy with a person in the loop]({{ '/sections/20-loop-engineering/long-running-autonomy.html' | relative_url }}), [Human gates, decisions and alignment]({{ '/sections/14-human-gates/' | relative_url }}).

## Backlog pickup: the next task without a prompt

A goal ends when its condition is met and a session left alone then waits for the person, so backlog pickup has it take the next ready task itself.

![A flow from own work settled, to a script that finds a workable task, to a check that the task is still worth doing, to claiming and working it, and back for the next task. Nudges remind an idle session, first after two minutes and then less often. A task that is done, duplicated or stale is closed with evidence; an unclear one is held for the owner.]({{ '/assets/images/10-orchestration/backlog-pickup.svg' | relative_url }}){: style="width:100%;max-width:60rem"}

*Backlog pickup, from a settled session to its next task.*

<details markdown="1">
<summary>The whole idea in four sentences</summary>

What the session does after a goal ends is a separate question from the goal. Backlog pickup answers it in the harness. A session whose own work is finished takes the next ready task from the tracker by itself, highest priority first. It is reminded until nothing it may work on is left.

</details>

Read more: [Coordinating several sessions]({{ '/sections/09-session-coordination/' | relative_url }}), [Agent management science]({{ '/sections/21-agent-management-science/' | relative_url }}).

## When a session picks up

Two conditions, both checked by code at the end of each turn.

1. The session is settled. It has no task in progress, every task it owns that is blocked records an attempt to unblock it, and none of its worktrees holds unlanded work.
2. A script finds a task it may take.

<details markdown="1">
<summary>When the session is not settled</summary>

A session that is not settled but has work waiting is told what to finish first: land the change, or work the blocker and record the attempt.

</details>

Read more: [Coordinating several sessions]({{ '/sections/09-session-coordination/' | relative_url }}).

## What a session may take

A script decides, so the session never reasons about eligibility itself.

| Rule | Why |
|---|---|
| Its own repository's ready tasks come first | The session already has that context |
| Personal repositories may share work when one runs dry | Idle capacity goes where work is |
| A repository that belongs to someone else offers its work only to its own sessions | That work has its own owners and rules |
| Tasks marked for a person, epics, and tasks needing approval are not offered | They are not a session's to start |
| A task another live session updated recently is not offered | No two sessions on one task |

Read more: [Human gates, decisions and alignment]({{ '/sections/14-human-gates/' | relative_url }}), [Coordinating several sessions]({{ '/sections/09-session-coordination/' | relative_url }}).

## Grooming before claiming

Before a session claims the top task, it checks the task is still worth doing.

| Verdict | What happens |
|---|---|
| Relevant | The session claims it and works it |
| Done, superseded, duplicate or stale | Closed, with the evidence in a comment |
| Ambiguous | Held for the owner as a decision, and the session moves to the next task |

Read more: [Human gates, decisions and alignment]({{ '/sections/14-human-gates/' | relative_url }}).

## The reminders

- An idle session with work available gets a nudge two minutes after it goes idle, then every fifteen minutes, doubling up to an hour.
- The nudges stop on their own when the session claims a task or nothing workable is left.
- They start again when new work appears.
- Sub-agents never get them.

<details markdown="1">
<summary>Example: an afternoon of pickup</summary>

```text
15:02  export-fix lands its change; no task in progress
       -> settled
15:02  turn ends; workable tasks found
       -> nudge: run pickup
15:03  top task: "retry flaky upload test"
       -> already fixed on main; closed with the commit
15:03  next: "add CSV header option"
       -> relevant; claimed
16:40  change merged; next task is in another person's repository
       -> not offered
16:40  nothing else workable
       -> no nudge; session stays idle
```

</details>

Read more: [Agent profiles, sub-agents and delegation]({{ '/sections/08-delegation/' | relative_url }}).

## In a chat app and in a coding agent

A chat app has no `/goal`, and the same four parts still make a request finish cleanly.

| Part | In Claude Code | In Claude Desktop, claude.ai or Copilot Chat |
|---|---|---|
| The condition | typed after `/goal` | the first lines of your message: what done looks like |
| The evidence | printed output the evaluator reads | ask the model to show the output or the list, and read it yourself |
| The bound | "or stop after 20 turns" | "stop after three tries and tell me what is left" |
| The way out | a blocked case in the condition | "if you cannot finish, say what blocks you" |
| The end state | written to the tracker or a notes file | a notes block you save to the project |

Read more: [Harness habits in a chat app]({{ '/sections/19-chat-and-desktop-clients/harness-habits-in-a-chat-app.html' | relative_url }}), [Start here: loops without a custom harness]({{ '/sections/20-loop-engineering/beginner-on-ramp.html' | relative_url }}).

## What goes wrong

| Pitfall | What helps |
|---|---|
| The evaluator accepts a confident summary | Name printed output in the condition, or move the check into a Stop hook |
| A goal with no way to say "blocked" spins until its bound | Put the blocked case in the condition |
| A Stop hook that blocks forever | Check `stop_hook_active`; the block cap is eight |
| A Stop hook that runs the full suite after every turn | Run it only when relevant files changed |
| A loop that reports every check, including "nothing changed" | Report only changes |
| A forgotten fixed loop | It expires after 30 days; cancel it sooner when the work is done |
| A finished session waits for the person | Backlog pickup: take the next workable task, checked first |

Read more: [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }}), [Test tampering and oracle integrity]({{ '/sections/12-testing/oracle-integrity.html' | relative_url }}).

## Try it

{: .new-title }
> Try this Monday
>
> 1. Pick one task and write its finish condition as one sentence that names what you will see when it is done.
> 2. Add what must not change on the way, and when to stop trying.
> 3. In Claude Code, type that sentence after `/goal`, with a turn clause. In Claude Desktop, claude.ai or Copilot Chat, put it at the top of your message.

## Examples from my own harness

- Goal templates, such as "work every task in progress to the end", started and ended through skills.
  - Starting through a skill means the condition always names the tracker's printed list as its evidence.
  - Ending through a skill means every run closes with the same report: what landed, what is blocked, what needs me.
- Backlog pickup: a settled session takes the next workable task itself, checks it is still worth doing, and is nudged until nothing it may take is left.
- To start: one `/goal` with a clear finish condition, the printed output that proves it, and a turn clause.

Read more: [Building your own harness]({{ '/sections/17-building-a-harness/' | relative_url }}), [Skills, commands and plugins]({{ '/sections/05-skills-and-plugins/' | relative_url }}).

## Next

- [Hill-climbing and quality ratchets]({{ '/sections/10-orchestration/hill-climbing.html' | relative_url }}): loops that keep only improvements.
- [Long-running autonomy with a person in the loop]({{ '/sections/20-loop-engineering/long-running-autonomy.html' | relative_url }}): the loops built around a goal.
- [Orchestration and workflows]({{ '/sections/10-orchestration/' | relative_url }}): the short version of this section.

## Sources

- `/goal`, verdicts, settings and the comparison with `/loop` and Stop hooks: [Keep Claude working toward a goal (Claude Code docs)](https://code.claude.com/docs/en/goal.md), verified 2026-11-09.
- Stop hook behaviour, `stop_hook_active` and the block cap: [Automate actions with hooks (Claude Code docs)](https://code.claude.com/docs/en/hooks-guide.md) and [Hooks reference (Claude Code docs)](https://code.claude.com/docs/en/hooks.md), verified 2026-11-09.
- `/loop` and scheduled tasks: [Run prompts on a schedule (Claude Code docs)](https://code.claude.com/docs/en/scheduled-tasks.md), verified 2026-11-09; the 30-day expiry read 2026-12-02.
- Backlog pickup, its eligibility rules, grooming and nudges: from the author's own harness, described conceptually. The transcript is an illustration written for this page.
- Opus 5.5 harness guidance: [Prompting Claude Opus 5.5 (Claude Platform docs)](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5), verified 2026-11-08.
- The chat-app comparison is this site's own.

{% include page_nav.html %}
