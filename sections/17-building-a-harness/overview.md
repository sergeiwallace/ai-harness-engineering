---
title: "Building your own harness"
nav_order: 27
has_children: true
has_toc: false
permalink: /sections/17-building-a-harness/
last_updated: "2026-12-11"
talk_stop: "12"
stop_minutes: "5"
---

{% include page_nav.html %}

# Building your own harness

You build a harness with a systems approach, in two directions:

- Proactively: encode how you want the output to be, such as conventions, structure, style and required sections, in workflows, hooks, checks and tests.
- Reactively: each time an agent's output falls short, find the part of the system that let it through and change that part, so the fix is enforced on every later run.

This overview covers:

1. How to start.
2. Where each fix belongs.
3. How to keep the harness from growing into something nobody can follow.
4. What changes once the harness is large.

Each part links to a topic page that goes deeper.

![Sequence diagram of the improvement loop on one real task. The agent reads the rule to run tests, runs them early, makes one more edit and reports done; review finds a failing test; you record it and find that the rule was in context, so the gap is a check; the agent writes a Stop hook; on the next task the hook blocks a finish with untested edits, and the agent re-runs the tests and fixes a real failure.]({{ '/assets/images/17-building-a-harness/reflexivity-loop-sequence.svg' | relative_url }}){: style="width:100%"}

*Figure 1. The improvement loop on one real task: friction, record, find the part, change the system, then measure on the next task. Diagram made with archify.*

| If you read only one thing | Where it goes deeper |
|---|---|
| Treat each failure as a gap in the system, and change the system | [The improvement loop]({{ '/sections/17-building-a-harness/reflexivity-loop.html' | relative_url }}) |
| Hooks, checks and tests: enforce how you want the output to be, and stop the mistakes you have seen; a context-file line is the second layer | [Hooks, scripts and linters]({{ '/sections/06-hooks-scripts-and-linters/' | relative_url }}) |
| Your first week can be four small files | [A first-week harness]({{ '/sections/17-building-a-harness/first-week.html' | relative_url }}) |
| A new context-file rule after every mistake is how complexity creep starts | [Complexity creep and pruning]({{ '/sections/17-building-a-harness/complexity-creep.html' | relative_url }}) |
| Agents can do most of the improvement work | [Self-improving harness research]({{ '/sections/17-building-a-harness/self-improving-harnesses.html' | relative_url }}) |

## 1. A systems approach to building a harness

The model and everything around it form one system. When the output is wrong, some part of that system let it through, and the improvement is a change to that part.

- The model, which you choose but do not change.
- Its context: context files, skills, prompts and the conversation so far.
- Its tools and workflows: the commands, scripts and procedures it runs.
- Its checks: hooks, linters, tests, gates and permission rules.
- You: the reviewer, and the person who approves outward and destructive actions.

### 1.1 The four layers

A harness has four layers. The first guides the model; the other three enforce.

<style>
  @media (max-width: 1000px) { .main-content table.fit-narrow .tf-spacer { width: 0 !important; } }
</style>

| Layer | What it contains | How it acts | Reliability over a long session |
|---|---|---|---|
| 1. Instructions | Context files, prompts, and the guidance text in skills | Guides the model while it reads them | Applied inconsistently when the model juggles several things, switches tasks or has a nearly full context window |
| 2. Workflows and tools | Commands and skills that run fixed steps, scripts, templates | Builds the right steps into how the work is done | Holds whenever the workflow is used |
| 3. Hooks, scripts and linters | Checks at the moment of action | Applies your conventions (formatting, structure, required sections) and refuses or flags a wrong action as it happens | Runs on every matching event |
| 4. Validation and tests | Test suites, merge gates, review | Checks that the result meets your standard, and catches what slipped through, before it lands | Runs before every change lands |
{: .fit-narrow }

Layers 2 to 4 do the enforcing. Layer 1 is the second line of defence: a context-file line can tell the agent about a guard, or cover knowledge that no check can encode, such as taste.

Research on coding agents points the same way:

- Corrections kept in memory still left 57.5% of the checked preferences violated; compiling them into runtime checks cut out-of-distribution violations to 2.0%.
- The share of instructions followed fell steeply as the count rose from one to twenty.

The figures and caveats are in [Evidence for enforcing over instructing]({{ '/sections/17-building-a-harness/self-improving-harnesses.html' | relative_url }}#evidence-for-enforcing-over-instructing).

A skill can sit in either layer:

- A skill whose text describes how to review code guides the model (layer 1).
- A skill that runs a script, fills a template or calls a fixed sequence of commands builds the steps in (layer 2).

<!-- IMAGE NEEDED: the four layers as a vertical stack around one agent action, such as an edit or a push, showing where each layer acts: instructions before the action, workflows shaping it, hooks at the moment it runs, tests before the result lands. -->

> Warning: adding a new, detailed rule to a context file every time an agent does something wrong is an anti-pattern. The rules pile up, the agent applies them less consistently as they grow, and the same failure returns in a long or busy session. Put the fix into a workflow, a tool, a hook or a test, and keep at most one context-file line that names it. The [complexity creep page]({{ '/sections/17-building-a-harness/complexity-creep.html' | relative_url }}#ad-hoc-rules-after-every-mistake) covers this in detail.

### 1.2 Applying it to each gap

1. Notice the gap.
   - A failure, a stall, or a correction you have given twice.
   - Rule of thumb: if you have typed the same correction or prompt twice, consider building it into the harness.
   - Use judgement to fix it the first time when the context shows it will recur, such as a mistake with generated files in a repository where most tasks touch the schema. Do the same when a repeat would be costly or risky, such as a force push to a shared branch.
   - The fix goes into the system first; see [When friction is worth a harness change]({{ '/sections/17-building-a-harness/reflexivity-loop.html' | relative_url }}#when-friction-is-worth-a-harness-change).
2. Record it.
   - One dated line in a friction log, with a count of how often it happened.
3. Find the layer that should have caught it.
   - Usually layer 2, 3 or 4. A missing line in a context file is rarely the whole answer.
4. Change that layer.
   - Build the step into the workflow, add a check, or add a test.
5. Measure.
   - Watch the next sessions for the same gap, and for correct work the change now blocks.
   - Keep the change if the gap closed and nothing else broke; revert it otherwise.

The [improvement loop page]({{ '/sections/17-building-a-harness/reflexivity-loop.html' | relative_url }}) takes one gap through all five steps, with the hook it produced.

## 2. Start from friction

Friction is the input to every change. A copied harness brings its author's friction and habits with it, so build from your own.

| Kind of friction | Example | Usual layer for the fix |
|---|---|---|
| Failure | Said "done" with a failing test | 3 or 4: a hook or a gate |
| Stall | Waited for an answer it could find itself | 2: a tool or a workflow step |
| Repeated correction | Edited a generated file twice | 3: a hook that refuses the edit |
| Your own repetition | Retyped the same review prompt | 2: a skill |

### 2.1 Keep a friction log

Start with a list:

1. Each time something goes wrong, write one line: the date, what happened, how often you have seen it, and what it cost.
2. Do not fix anything yet.
3. After a week, sort by count and cost.

An illustrative log:

```text
date        what happened                                     seen   cost
2026-11-02  agent pushed straight to main                      2      high
2026-11-03  agent forgot to run the tests before saying done   4      medium
2026-11-04  I retyped the same review prompt again             6      low each, adds up
2026-11-05  agent edited a generated file instead of its source 1     medium
```

### 2.2 Find the part of the system that let it through

| Symptom | Part that let it through | Where the fix goes |
|---|---|---|
| The agent did not know a project rule | Missing knowledge | A check or workflow step if the rule can be checked; a [context file]({{ '/sections/04-context-files/' | relative_url }}) line if it cannot |
| The agent knew the rule and broke it anyway | Missing check | A [hook or a test]({{ '/sections/06-hooks-scripts-and-linters/' | relative_url }}) |
| The output had the right content in the wrong shape | Missing structure | A [template or stub]({{ '/sections/07-templates-and-stubs/' | relative_url }}) |
| You typed the same long prompt again | Missing tool | A [skill or command]({{ '/sections/05-skills-and-plugins/' | relative_url }}) |
| The agent did something you would have refused | Missing approval | A [human gate]({{ '/sections/14-human-gates/' | relative_url }}) |

#### Worked example

The second row of the log, "forgot to run the tests before saying done", happened four times. Figure 1 shows the same case:

1. Find the part.
   - The rule was already in `CLAUDE.md`, and the transcripts showed the agent had read it.
   - So the missing part was a check at layer 3.
2. Change the system.
   - Add a `Stop` hook that refuses to end the session while the test command has not passed since the last edit.
   - Shorten the `CLAUDE.md` line so it names the hook.
3. Measure.
   - Watch the next week of sessions for the same failure, and for any correct finish the hook blocks.

The full walk through this example is on [the improvement loop page]({{ '/sections/17-building-a-harness/reflexivity-loop.html' | relative_url }}#a-full-worked-example).

## 3. Prefer a fix that a program enforces

A program enforces two kinds of rule the same way every time:

- How the output should be: formatting, structure, naming, required sections, a template's headings.
- What must not happen: a force push, an edit to a generated file, finishing with failing tests.

A rule in prose competes with everything else in the context window, so the agent follows it less reliably as a session grows long and busy.

![Sequence diagram of a never-force-push rule moving down the ladder. Step 1: the agent reads the instruction and force-pushes anyway. Step 2: the agent writes a PreToolUse hook; next session the hook refuses the force push with exit 2 and tells the agent to push a new branch, which it does. Step 3: a permission rule denies force pushes before the command runs.]({{ '/assets/images/17-building-a-harness/enforcement-ladder-sequence.svg' | relative_url }}){: style="width:100%"}

*Figure 2. One rule moving from an instruction to a hook to a permission rule. Diagram made with archify.*

### 3.1 The enforcement ladder

The ladder lists the mechanisms from softest to strictest.

- Put a rule on the softest rung that will hold it, and move it down when agents keep getting past it.
- A permission rule sits at the bottom even though it belongs to layer 3: the action cannot run at all, so nothing gets past it.

| Rung | Layer | Cost to write | How reliably it holds | Good for |
|---|---|---|---|---|
| Instruction in a context file | 1 | Minutes | Drifts in long sessions | Knowledge, conventions, taste |
| Skill or template | 2 | An hour | Holds when the agent loads it | Repeated procedures |
| Script or linter | 3 | An hour or two | Holds when it runs | Checks with a clear yes or no |
| Hook | 3 | An hour or two | Runs on every matching event | Rules agents keep breaking |
| Test or merge gate | 4 | Varies | Stops a bad result before it lands | Correctness of the output |
| Permission rule | 3 | Minutes | The action is unreachable | Destructive or outward actions |

### 3.2 Budget for the cost of each guard

Each guard has a cost:

- It can block correct work.
  - Count its false blocks; see [Measuring a guard's cost]({{ '/sections/17-building-a-harness/complexity-creep.html' | relative_url }}#measuring-a-guards-cost).
- It adds time to every matching tool call.
  - Set a `timeout` on each hook; 10 to 30 seconds covers most checks.
- Its refusal messages take context.
  - Keep each [refusal message]({{ '/sections/17-building-a-harness/refusal-messages.html' | relative_url }}) to two or three lines that name the next step.

## 4. Let agents do the improvement work

In a mature harness, an agent files the bug, writes the fix, adds the check and opens the pull request, and you review the result. An illustrative exchange, shortened:

```text
> This is the second time a session said "done" with a failing test.
  Fix the harness so it cannot happen again.

  Reading the last two transcripts...
  Both sessions ran the tests, then edited a file and did not re-run them.
  CLAUDE.md already has the rule, so another line there will not help.
  I will add a Stop hook that refuses to finish while any edit is newer
  than the last passing test run.

  Wrote: the hook script, its settings entry, and a test that feeds the
  hook a stale stamp.
  Test: the hook exits 2 on a stale stamp and 0 on a fresh one. Both pass.
  Shortened the CLAUDE.md line to point at the hook.
  Opened a pull request with the diff and the test output for your review.
```

### 4.1 Make prompting cheaper for both of you

Agents write most of the prompts in a large harness, so a short trigger helps them as much as it helps you.

- A coordinator briefs a sub-agent.
  - A template for the brief keeps the original request and the done criteria in every one.
- A skill expands into a procedure.
  - One word such as `/review-changes` replaces a paragraph, and the steps run the same way each time.
- You type the same paragraph twice.
  - Turn it into a [skill]({{ '/sections/05-skills-and-plugins/' | relative_url }}).

### 4.2 Keep a person on the decisions that matter

| Kind of decision | Who makes it | Example |
|---|---|---|
| Routine harness fix with a test | An agent, with your review of the pull request | A new hook for a rule agents broke |
| Outward action | You | A push to a shared branch, a message to someone |
| Destructive action | You | Deleting data, rewriting history |
| Architectural choice | You | Replacing a workflow, adding a new layer |

[Human gates, decisions and alignment]({{ '/sections/14-human-gates/' | relative_url }}) covers how to draw that line.

Decisions that depend on judgement, such as design, visual form and prose, stay with a person for a further reason: models are still weak at taste. See [Taste and spiky capabilities]({{ '/sections/18-trends/taste-and-spiky-capabilities.html' | relative_url }}).

### 4.3 What the research says

Studies of self-improving harnesses describe one outer loop:

1. Capture traces of real runs.
2. Mine one bounded weakness from them.
3. Propose a small edit.
4. Evaluate it against a protected task set, and keep it only if nothing regresses.
   - The evaluator stays outside what the loop may change.
5. Promote it through someone other than the proposer, usually a person, and keep a record so it can be rolled back.

Harness changes alone can move results a long way. LangChain kept the model fixed (gpt-5.2-codex) and changed only the harness of its deepagents-cli agent:

| Run | Model | Harness | Terminal Bench 2.0 |
|---|---|---|---|
| Before | gpt-5.2-codex | Original | 52.8% |
| After | gpt-5.2-codex | Changed, including a verification step before the agent may finish | 66.5% |

A wider comparison points at cost: across eight models in three harnesses, for a fixed model the harness changed the success rate little and the cost a lot.

One study of automatic harness changes found a weaker result: they did no better than simply running the model more.

- Compare any automatic loop against that baseline before trusting it.
- Details and sources: [Self-improving harness research]({{ '/sections/17-building-a-harness/self-improving-harnesses.html' | relative_url }}).

## 5. Complexity creep

Every fix adds a mechanism.

- Over months, a harness can become a patchwork of overlapping rules, hooks and scripts that nobody can hold in their head.
- A change in one place then breaks another.
- You balance keeping things simple against building more systems around the models.

| How it happens | What to do about it |
|---|---|
| A new context-file rule after each mistake | Put the fix into a workflow, hook or test; keep one line that names it |
| Two rules written for the same failure at different times | Merge them into one |
| A rule compensated for a weakness an older model had | Retire it and re-test (see [Trends and model changes]({{ '/sections/18-trends/' | relative_url }})) |
| A guard fires often on correct work | Narrow it, or move it to a later gate |
| Reusable parts and personal settings in one file | Split them, so each can be tested on its own |

## 6. A possible first week

![Sequence diagram of one session with a first-week harness. You type a review command; the agent loads CLAUDE.md and the review skill; each edit triggers a PostToolUse hook that runs the formatter and linter; when the agent runs git push, the approval rule asks you, you approve, and the push runs.]({{ '/assets/images/17-building-a-harness/first-week-session.svg' | relative_url }}){: style="width:100%"}

*Figure 3. One session using all four first-week files. Diagram made with archify.*

1. Write one `CLAUDE.md` (layer 1).
   - The five or six things you keep telling the agent that no check can encode.
2. Turn the prompt you type most into one skill (layer 1, moving to layer 2 as you script its steps).
3. Turn the rule an agent broke into one hook (layer 3).
4. Write one approval rule for what needs your say-so, such as `git push` (layer 3).

Each of the four is under a page long. The [first-week page]({{ '/sections/17-building-a-harness/first-week.html' | relative_url }}) has a complete, copyable version of each file, and what to watch for in the week after.

## 7. Since November: building at a larger size

The advice above is for a harness you are starting. Mine has since grown large, and four practices now shape how it is built. Each one answers a cost that appeared only at that size.

| Practice | What it means | The cost it answers |
|---|---|---|
| Adopt before you build | survey open-source, free and paid tools first; then use, configure, extend or fork; build from scratch last | custom code an agent writes in minutes and a person maintains for years |
| Fix the owning code | name the module that owns the behaviour, extend its existing mechanism, and find every other caller with the same defect | the same bug patched separately in five callers |
| Split general subsystems into packages | each in its own public repository with a template config; private config stays in the harness | every change queued behind unrelated harness work, and nothing shareable |
| Fix what you find, and look for bottlenecks | a failing test or a slow, serial or manual step met during any task is fixed in its own commit, or filed when the fix is out of proportion | red checks and slow paths that every session steps around |

One more lesson came from a script, not a design. A guard only protects anything when the dangerous step cannot run after it fails. Two lines in a script, a check and then a `git add`, are not a guard: the add runs whatever the check said. Write `check && mutate`, or let the check perform the change itself.

[Harness subsystems as packages]({{ '/sections/23-harness-subsystems-as-packages/' | relative_url }}) covers the first and third practices. [Shipping with agents]({{ '/sections/22-shipping-with-agents/' | relative_url }}) covers the delivery machinery that grew alongside them.

### Example: a fix that found its owner

A session finds that a merge script crashes when the host's command-line tool times out.

| Approach | What the session does | Result |
|---|---|---|
| Patch the caller | wraps the one call in a retry | the same crash remains in three other scripts that call the tool |
| Fix the owning code | moves the timeout handling into the shared client that wraps the tool, and searches for every caller | all four scripts report a timeout instead of crashing, and one test covers the shared client |

## Examples from my own harness

- Guards that started as written rules.
  - The rule about not printing secrets and the rule about running the tests before a merge both began as context-file lines that agents broke.
  - Each moved into a hook or a gate, and the written rule shrank to a line that names the guard.
- Agents run most of the improvement work.
  - When a session hits friction the harness should have prevented, it files an issue.
  - A later session fixes the harness and adds a regression test for the fix.

To start: keep a friction log for one week before you build anything.

## Pages in this section

- [The improvement loop]({{ '/sections/17-building-a-harness/reflexivity-loop.html' | relative_url }}), with the sub-topics [Self-improving harness research]({{ '/sections/17-building-a-harness/self-improving-harnesses.html' | relative_url }}) and [Writing refusal messages]({{ '/sections/17-building-a-harness/refusal-messages.html' | relative_url }})
- [A first-week harness]({{ '/sections/17-building-a-harness/first-week.html' | relative_url }})
- [Complexity creep and pruning]({{ '/sections/17-building-a-harness/complexity-creep.html' | relative_url }})

## Sources

- Self-improving harness research (mine failures, propose small bounded edits, keep only changes that do not regress, keep the evaluator outside the thing being changed): sources listed on [Self-improving harness research]({{ '/sections/17-building-a-harness/self-improving-harnesses.html' | relative_url }}); not yet verified against the primary sources.
- Automatic harness changes doing no better than running the model more: [Rethinking the Evaluation of Harness Evolution for Agents](https://arxiv.org/abs/2607.12227), verified 2026-11-09.
- LangChain's Terminal Bench 2.0 result with the model fixed: [LangChain, Improving Deep Agents with harness engineering](https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering) (2026-02-17), verified 2026-11-09. Found through [ShipWithAI's Complete Claude Code Harness Engineering Guide](https://dev.to/shipwithaiio/the-complete-claude-code-harness-engineering-guide-5-layers-8-deep-dives-3d4j).
- Eight models in three harnesses, success against cost: Melissa Z. Pan et al., [HarnessTax: How Much Does the Harness Matter for Coding Agents?](https://arxiv.org/abs/2612.05657), arXiv, 2026-12-03. Verified 2026-12-11.
- Claude Code hooks, including the `Stop` event, `timeout` and exit code 2: [Claude Code docs: Hooks](https://code.claude.com/docs/en/hooks.md), not re-checked for this page.

{% include page_nav.html %}
