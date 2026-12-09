---
title: "Harness subsystems as packages"
permalink: /sections/23-harness-subsystems-as-packages/
nav_order: 33
has_children: true
has_toc: false
last_updated: "2026-12-09"
---

{% include page_nav.html %}

# Harness subsystems as packages

A harness starts as a few context files and hooks. After a year of daily use it can hold a test framework, a messaging layer, a worktree reconciler, a merge tool and an eval engine. All of it sits in one private repository. This section is about splitting that into small packages. Each general subsystem goes in its own public repository with a template configuration. The private configuration stays in the private harness that installs it.

![Two columns. On the left, a public repository holds a general package, a template configuration and a README, and publishes releases to a public package registry. On the right, a private harness repository holds the private configuration, an adapter and a capability registry entry that says which machines enable the package. The private harness installs the package from the registry. Between them, a private-detail gate checks every file before it can move from private to public, and a person signs the exact candidate before it is published.]({{ '/assets/images/23-harness-subsystems-as-packages/public-package-private-config.svg' | relative_url }}){: style="width:100%"}

*A general package is public; the configuration that makes it yours stays private. Diagram drawn for this page.*

## Pages in this section

1. This overview.
2. [Adopt before you build]({{ '/sections/23-harness-subsystems-as-packages/adopt-before-build.html' | relative_url }}): survey existing tools first, then use, configure, extend or fork, and build from scratch last.
3. [Public packages, private config]({{ '/sections/23-harness-subsystems-as-packages/public-packages-private-config.html' | relative_url }}): how a subsystem becomes a package, and how the harness plugs it in per machine.
4. [Keeping private details out]({{ '/sections/23-harness-subsystems-as-packages/private-detail-gate.html' | relative_url }}): a gate that keeps names, paths and identifiers out of public repositories.
5. [The packages]({{ '/sections/23-harness-subsystems-as-packages/the-packages.html' | relative_url }}): short descriptions of the public and planned packages from this harness.

## Contents
{: .no_toc .text-delta }

1. TOC
{:toc}

## Why split a harness

Three problems grew with the size of one private harness.

| Problem | How it showed up |
|---|---|
| Every change waits in one queue | a fix to the test framework queued behind unrelated harness changes, in the busiest repository there was |
| Nobody else can use it | the general parts were mixed with private names and configuration, so none of it could be shared |
| Boundaries erode | each new tool imported the harness directly, so it could not run, or be tested, without the whole harness installed |

A package fixes all three. Its changes land in its own repository, at its own pace. Its public form has no private detail, so others can install it. And it can only reach the harness through a declared interface, so the boundary holds.

## The model in one paragraph

A major subsystem that could be useful on its own is its own package, in its own public repository, published to the language's public registry. The package holds general code, a template configuration and a README. The private harness declares it as an optional dependency, installs it with the standard installer, layers its private configuration on the template, and enables it per machine in configuration. The harness reaches the package only through a small interface, such as a command-line tool or a Python API, and an adapter on the harness side. Anything that can be general goes in the public package. Only private customization stays behind.

## Example: moving one subsystem out

The harness's host cleanup jobs, which clear old temporary files, stale processes and full disks, were scripts inside the private repository. The plan for them:

1. Survey existing tools first: the operating system's own cleanup services and resource controls cover most of the work.
2. Stage a package inside the repository, under `packages/`, with its own project file. It composes the existing mechanisms and adds only what none of them covers: a proof that a file or process belongs to the job before it is removed.
3. Move each caller to the package one machine at a time, while the old jobs keep running.
4. When the last caller has moved, split the package into its own public repository.

At every step there is one live copy of the behaviour.

## Related pages elsewhere on this site

| Page | Covers |
|---|---|
| [Building your own harness]({{ '/sections/17-building-a-harness/' | relative_url }}) | starting a harness from friction, and keeping it small |
| [Complexity creep]({{ '/sections/17-building-a-harness/complexity-creep.html' | relative_url }}) | what happens when every fix adds a mechanism |
| [Skills and plugins]({{ '/sections/05-skills-and-plugins/' | relative_url }}) | packaging instructions and tools for agent clients |
| [Shipping with agents]({{ '/sections/22-shipping-with-agents/' | relative_url }}) | the delivery machinery several of these packages come from |

## Sources

- The model, the three problems and the cleanup example: the author's own harness and its build procedure, described conceptually. The cleanup package is planned, not released.

{% include page_nav.html %}
