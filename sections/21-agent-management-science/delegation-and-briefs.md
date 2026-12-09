---
title: "Delegation and briefs"
parent: "Agent management science"
nav_order: 1
last_updated: "2026-12-09"
---

{% include page_nav.html %}

# Delegation and briefs

Part of [Agent management science]({{ '/sections/21-agent-management-science/' | relative_url }}).

When you delegate to an agent, you are the principal and the agent is the agent in the economist's sense. It acts for you and knows only what you told it. It does what its instructions and checks reward. Economics calls the gap between what the principal wants and what the agent does the principal-agent problem. Economists treat monitoring, commitments and incentives as its remedies. For AI agents, one practical remedy is a detailed brief. A brief is a written statement of the goal, the limits, the evidence that shows the work is done, and what to do when blocked. Anthropic's account of its multi-agent research system recommends giving each sub-agent a detailed task description with an objective, an output format and clear boundaries.

## Contents
{: .no_toc .text-delta }

1. TOC
{:toc}

## The principal-agent problem

Jensen and Meckling's 1976 paper defined an agency relationship as one person engaging another to act on their behalf with some decision-making authority. They named the costs it creates:

| Agency cost | Between people | Between a person and an AI agent |
|---|---|---|
| Monitoring | the principal checks the agent's work | reviewing diffs, logs and test results |
| Bonding | the agent commits in advance to limits | permission rules, sandboxes, a tool allowlist |
| Residual loss | what is lost when the agent's choices still differ from the principal's | rework when the agent solved a different problem than the one meant |

The gap has two sources. Hidden information means one side knows things the other does not. Hidden action means the principal cannot observe how the work was done. With AI agents, hidden information mostly runs from principal to agent: you know the goal and the context, and the agent sees only its brief. Hidden action can be smaller than with people. A suitably instrumented harness can retain the agent's tool calls and their results, but that helps only if the trace is complete and someone reads it.

## The brief as a contract

A brief is to an agent what a contract or a statement of work is to a contractor. It should let the agent act correctly without asking.

| Part | Answers | Example for a bug fix |
|---|---|---|
| Objective | what outcome is wanted, and why | "Exports with an empty date column crash. Users lose their export." |
| Inputs | what the agent should read first | "The bug report, `export.py`, and `test_export.py`." |
| Limits | what it must not do | "Do not change the file format. Do not edit existing tests." |
| Evidence of done | how anyone can check the work | "A new test for an empty date column, failing before the fix and passing after; the full suite passes." |
| When blocked | what to do instead of guessing | "If the fix needs a format change, stop and report why." |
| Output | what to hand back | "The branch name, the commit, and the test output." |

### Before and after

A vague brief:

```text
Fix the export bug.
```

The same task, briefed:

```text
Objective: exports crash when the date column is empty (bug report attached).
Read first: export.py, test_export.py.
Do not change the file format or edit existing tests.
Done when: a new test for an empty date column fails before your fix and
passes after it, and the full suite passes.
If the fix needs a format change, stop and report why instead.
Return: branch name, commit, and the test output.
```

The second brief closes each gap the first left open. The agent knows which bug, where to look, which shortcuts are forbidden, and how its work will be checked.

## Specification and its limits

No brief is complete. Herbert Simon's idea of bounded rationality applies to both sides: the principal cannot foresee every case, and the agent acts on the part it was told. Two practices cover the gap.

- State the intent, not only the steps. An agent that knows why ("users lose their export") can handle a case the steps did not foresee.
- Name the stop condition for surprises. "If you find X, stop and report" turns an unforeseen case into a question instead of a guess.

### Example: intent covers a gap

The brief above says nothing about a date column that holds spaces. An agent that knows the goal is "exports must not crash" treats spaces as empty. An agent told only "handle the empty case" checks for an empty string and leaves the crash for spaces.

## Delegating to a delegate

A coordinator agent that briefs worker agents is a principal to them and an agent to you. Each hand-off loses detail. Two habits limit the loss:

1. Pass the original request through unchanged, alongside the coordinator's own brief, so the worker can check the brief against the source.
2. Ask each worker to report what it did not do, as well as what it did, so the coordinator can see a dropped requirement.

#### Example: a requirement lost in the relay

| | What the worker receives | What happens |
|---|---|---|
| Coordinator's summary only | "fix the empty dates in the export" | the worker rewrites the date column in a new format, and a downstream import breaks |
| Summary plus the original ask | the summary, and "fix empty dates; keep the CSV date format unchanged" | the worker keeps the format, and reports that it did not touch the header row |

[Agent profiles, sub-agents and delegation]({{ '/sections/08-delegation/' | relative_url }}) covers the mechanics of briefing sub-agents in Claude Code.

## Pitfalls

| Pitfall | What happens | Instead |
|---|---|---|
| A brief with no evidence of done | the agent stops when it believes it is finished | name the check that proves it |
| Steps with no intent | the agent follows them past the point they stop making sense | say what the steps are for |
| No instruction for surprises | the agent guesses, confidently | name what to stop and report |
| Re-summarising the request at each hand-off | requirements drop out one layer at a time | pass the original through |

## Sources

- Agency relationships and agency costs: Michael C. Jensen and William H. Meckling, [Theory of the Firm: Managerial Behavior, Agency Costs and Ownership Structure](https://doi.org/10.1016/0304-405X%2876%2990026-X), Journal of Financial Economics 3(4), 1976. Verified 2026-12-09.
- Hidden action and what a principal can observe: Bengt Holmström, [Moral Hazard and Observability](https://doi.org/10.2307/3003320), Bell Journal of Economics 10(1), 1979. Verified 2026-12-09.
- Bounded rationality: Herbert A. Simon, Administrative Behavior: A Study of Decision-Making Processes in Administrative Organization, Macmillan, 1947. Verified 2026-12-09.
- Detailed task descriptions for sub-agents, with objectives, output formats and boundaries: Anthropic, [How we built our multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system), 2025. Verified 2026-12-09.
- The bug-fix brief is illustrative.

{% include page_nav.html %}
