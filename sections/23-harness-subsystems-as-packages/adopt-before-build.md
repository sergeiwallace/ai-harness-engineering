---
title: "Adopt before you build"
parent: "Harness subsystems as packages"
nav_order: 1
last_updated: "2026-12-09"
---

{% include page_nav.html %}

# Adopt before you build

Part of [Harness subsystems as packages]({{ '/sections/23-harness-subsystems-as-packages/' | relative_url }}).

An agent asked to solve a problem will usually write new code for it. Code is cheap for an agent to write, and expensive for a person to maintain. Most harness problems, such as merge queues, task tracking, link checking and process supervision, already have well-supported tools. The rule on this page is to survey what exists before building anything, and to use the lightest form of an existing tool that meets the need.

## Contents
{: .no_toc .text-delta }

1. TOC
{:toc}

## The survey comes first

Every new solution starts with a short research document that compares three classes of option:

1. Open-source and free tools, starting with popular, well-maintained ones.
2. Freemium and paid tools, with their price at the scale you need.
3. Building it yourself, with the cost of maintaining it named.

For each candidate the document records what it does, its licence and price, how well it fits, and what would need configuring, extending or forking. Only mechanical maintenance skips the survey: a rename, a version bump or a regenerated file. Customizing an existing mechanism is a solution choice, and gets the survey too.

An agent does this research well. It can read documentation, issue trackers and release histories quickly. The person's part is to check the recommendation, and to approve any purchase or new account.

## The order of preference

Once a tool is chosen, use it in the lightest way that works:

| Step | What it means | Example |
|---|---|---|
| 1. Use it as it is | install and run | a link checker over the built site |
| 2. Configure it | settings, rules, templates | merge queue rules for priorities and batch size |
| 3. Extend it | a plugin, a wrapper or your own code on top | a wrapper that adds a no-revert check before the host's merge command |
| 4. Fork it | carry your own change, and offer it upstream | a fork of an open-source coordination tool with changes for one setup |
| 5. Build it | write it from scratch | only when no candidate meets a stated requirement |

A choice at step 5 names each candidate it rejected and the requirement that candidate failed. A free option is preferred unless the comparison shows a paid one is clearly better. That happens when closing the gap in-house would cost more to build and maintain than the price.

### Example: choosing a merge queue

The requirement was concurrent testing of combined candidates: several queued changes tested at once, each on top of the ones ahead of it.

| Option | Class | Fit | Outcome |
|---|---|---|---|
| GitHub's native merge queue | free with the host | not available for a private repository on a personal account | not possible |
| Mergify, free plan | freemium | batching, parallel checks and priority rules; free for up to five contributors; the engine itself is proprietary | chosen and configured (step 2) |
| Kodiak | open source, AGPL-3.0 | its own queue tests one change at a time | rejected: fails the concurrency requirement |
| Zuul | open source | speculative gating that tests future states in parallel; widely used | strongest open-source option, but means running a gating service and its database |
| Aviator, Trunk, Graphite | paid or freemium | queues with batching or parallel lanes | kept as fallbacks |
| Keep the in-house serial runner | build | already existed, and was the measured bottleneck | kept only as the fallback route |

The harness later moved to parallel self-merge for its busiest repository. [Merging at agent speed]({{ '/sections/22-shipping-with-agents/merging-at-agent-speed.html' | relative_url }}) explains why. The queue stayed the reference design for repositories where it fits.

## A manual step is a bridge, not a design

A manual step in a pipeline is allowed only while its automated replacement is being built. Examples are a person saying "go" for each merge, or posting a status by hand. The replacement is filed as a task before the manual step goes live. When contention or overload is the reason for the manual step, the fix is to address the cause or add an automated control.

## Is an outside idea a best practice?

An outside tool or technique counts as a best practice only when there is recorded adoption, or a second independent source that corroborates it. A single blog post, however convincing, is exploratory until then. This keeps the harness from adopting each new idea it reads about.

## Pitfalls

| Pitfall | What happens | Instead |
|---|---|---|
| Building first because an agent can | a custom tool nobody else maintains | survey first |
| A paid tool by habit | spend without a comparison | compare free options on fit and upkeep |
| Forking when configuration would do | a fork to keep rebased forever | the lightest step that works |
| A second mechanism beside an existing one | two tools that drift apart | extend the existing one |
| One article taken as practice | churn with every new post | look for adoption or a second source |

## Sources

- Mergify's merge queue: [Mergify docs: Merge queue](https://docs.mergify.com/merge-queue/), read 2026-12-02 for [Merge queue]({{ '/sections/13-code-review/merge-queue.html' | relative_url }}).
- Zuul's speculative gating: [Zuul documentation: Gating](https://zuul-ci.org/docs/zuul/latest/gating.html). Kodiak's queue: [Kodiak docs](https://kodiakhq.com/docs/why-and-how). Both read in November 2026 by the harness's own design work. Not re-checked for this version.
- The survey rule, the order of preference and the merge queue comparison: the author's own harness and its build procedure, described conceptually. Plan limits and prices are as recorded in November 2026 and change often.

{% include page_nav.html %}
