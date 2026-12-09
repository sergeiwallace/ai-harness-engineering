---
title: "Splitting work between people and agents"
parent: "Agent management science"
nav_order: 5
last_updated: "2026-12-09"
---

{% include page_nav.html %}

# Splitting work between people and agents

Part of [Agent management science]({{ '/sections/21-agent-management-science/' | relative_url }}).

Give agents the work where their output can be checked. Keep people on the decisions that set direction, the acts that are hard to undo, and the judgement no check captures. The person's attention is the scarcest resource in a mixed team, so the split should spend it where nothing else can substitute for it. Write the split down per kind of work, as a level of automation, and change it as measured reliability changes.

## Contents
{: .no_toc .text-delta }

1. TOC
{:toc}

## Comparative advantage

David Ricardo's principle of comparative advantage, from trade economics, says two parties gain by each specialising in what costs them least. That holds even when one is better at everything. Applied to a team, the question is not "can the agent do this?" but "what does the person's hour cost, and what can only the person do with it?"

### Example: an hour of the person's time

| Task | Agent can do it | Person's hour best spent here? |
|---|---|---|
| Write the code for a well-specified fix | yes, reliably, with tests | no |
| Decide which of two designs to build | it can recommend | only if the choice is hard to reverse |
| Review a change to authentication | it can pre-check | yes |
| Read a sample of generated documents for tone | it cannot judge the audience as well | yes |

The person could write the fix faster than reviewing two agent attempts. They still delegate it, because the hour is worth more on the last two rows.

## Levels of automation

Human-factors research describes automation in levels, from the machine offering no help to the machine acting alone. Parasuraman, Sheridan and Wickens's 2000 model uses a ten-level scale and applies it separately to each of four stages of a task: gathering information, analysing it, deciding, and acting. The table below is this page's own four-level adaptation, inspired by their model. It is not their scale. A team can set one level for each kind of work:

| Level | The agent | The person | Example |
|---|---|---|---|
| 1 | suggests | decides and acts | the agent drafts a reply; the person sends it |
| 2 | acts after approval | approves each act | the agent opens a pull request; the person merges |
| 3 | acts, then reports | reviews after the fact and can revert | the agent merges documentation fixes; the person reads a daily summary |
| 4 | acts within limits, reports exceptions | sets the limits | the agent lands changes that pass every gate; it stops and asks on any failure |

### Example: one team's table

| Kind of work | Level | Why |
|---|---|---|
| Typo and link fixes | 4 | checkable by script, trivially reversible |
| Bug fixes with a failing test | 3 | measured reliable, reversible by revert |
| New features | 2 | reliability lower, and the scope needs a person's agreement |
| Spending money, deleting data, messages to customers | 1 | hard or impossible to undo |

![A two by two grid. The horizontal axis is the measured pass rate, low or high. The vertical axis is how easy the work is to undo. Hard to undo with a low pass rate is level 1. Hard to undo with a high pass rate is level 2, or level 1 if it cannot be undone at all. Easy to undo with a low pass rate is level 2. Easy to undo with a high pass rate is level 3, or level 4 when a script checks every result.]({{ '/assets/images/21-agent-management-science/automation-levels.svg' | relative_url }}){: style="width:100%"}

*A rough guide to choosing a level from two questions. Diagram drawn for this page.*

The level rises as the measured pass rate for that kind of work rises, and falls after an incident. [Verification, trust and incentives]({{ '/sections/21-agent-management-science/verification-and-trust.html' | relative_url }}) covers the measurement.

## Decide first, review after

For reversible work at level 3, the agent can make its own decisions, record why, build, and leave one review item listing every decision for the person. This keeps the person's attention off the critical path: the work moves while they are busy, and their review happens on the live result. Acts that cannot be undone stay at level 1 or 2. [Human gates, decisions and alignment]({{ '/sections/14-human-gates/' | relative_url }}) describes this pattern and the gates that remain.

## Practices for mixed teams

| Practice | What it prevents | Example |
|---|---|---|
| One task record for people and agents | work tracked in two places drifts apart | every task, whoever does it, is an issue in the same tracker |
| A named owner for each task | two agents doing the same work, or none doing it | an agent claims an issue before starting |
| Hand-offs the receiver confirms | a task assigned to someone who never saw it | ownership moves only after the receiver says it has taken the task |
| Written decisions | the same question re-argued in every session | a decision record with options and the choice |
| A review queue the person sees | finished work waiting unseen | one list of items awaiting the person, shown at a fixed time |

## Pitfalls

| Pitfall | What happens | Instead |
|---|---|---|
| Delegating by ability alone | the person's time goes to tasks an agent could do | delegate by what only the person can do |
| One level for all work | either everything waits on approval or risky acts go unchecked | a level per kind of work |
| Levels that never change | trust drifts from reliability | raise and lower levels on measured results |
| Agents tracked outside the team's tracker | nobody can see what is in progress | one task record |

## Sources

- Comparative advantage: David Ricardo, [On the Principles of Political Economy and Taxation](https://www.loc.gov/item/05020722/), John Murray, 1817. Verified 2026-12-09.
- Levels and stages of automation: Raja Parasuraman, Thomas B. Sheridan and Christopher D. Wickens, [A Model for Types and Levels of Human Interaction with Automation](https://doi.org/10.1109/3468.844354), IEEE Transactions on Systems, Man, and Cybernetics, Part A 30(3), 2000. Verified 2026-12-09.
- The tables are illustrative.

{% include page_nav.html %}
