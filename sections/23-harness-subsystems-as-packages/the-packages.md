---
title: "The packages"
parent: "Harness subsystems as packages"
nav_order: 4
last_updated: "2026-12-09"
---

{% include page_nav.html %}

# The packages

Part of [Harness subsystems as packages]({{ '/sections/23-harness-subsystems-as-packages/' | relative_url }}).

This page lists the packages that have come out of, or are planned to come out of, the harness described on this site. A package with a public repository is linked. A planned one is described only by what it does, because its name and shape may change before release. Each entry says what problem it solves and where on this site the problem is discussed.

## Contents
{: .no_toc .text-delta }

1. TOC
{:toc}

## Public

### eval-ratchet, an eval-loop engine

[eval-ratchet](https://github.com/sergeiwallace/eval-ratchet) checks changes to a coding-agent harness the way a test suite checks code. It runs a fixed set of recorded agent tasks several times, compares each task with the last kept run, and keeps a change only if no reliable task got worse. It is a small, configuration-driven Python library with a command-line tool, an MCP server and an agent plugin, in early development.

It runs trials through tools that already do that well, such as a plain subprocess, a headless agent command-line tool or Inspect AI. It adds what those leave out. A comparability key refuses to compare runs that differ in more than the change under test. Each case has a keep-or-revert rule, every claim states reliability bounds, a budget is reserved before any paid call, and records are append-only.

This site's own quality loop runs on it. [Case studies]({{ '/sections/20-loop-engineering/case-studies.html' | relative_url }}) describes both.

### A fork of a coordination tool

The harness's coordinator sessions build on [firstmate](https://github.com/kunchenguid/firstmate), an open-source project by GitHub user kunchenguid. They use [my own public fork](https://github.com/sergeiwallace/firstmate) with changes for one setup. It is an example of step 4 on [Adopt before you build]({{ '/sections/23-harness-subsystems-as-packages/adopt-before-build.html' | relative_url }}): fork and carry the change. [Coordinating several sessions]({{ '/sections/09-session-coordination/' | relative_url }}) covers how it is used.

## Planned for release

### aido, research and development workflows

aido is a Python command-line tool that coordinates AI-assisted research and software development with LangGraph, an open-source library for building agent workflows as graphs. It connects research, planning, implementation, verification and review into workflows. Runs keep saved state and human approval points, so a person can inspect progress and resume interrupted work. It also generates document stubs and validates documents against their templates offline. It is planned for public release.

### eve

eve is a small command-line tool from the same owner, installed and updated by the harness's bootstrap like any other optional tool. It is planned for public release, and here serves as an example of a project tool that the harness installs per machine without owning its code.

### A shared test foundation

A pytest plugin and fixture library used by every repository's tests. It gives each test its own temporary root and isolated settings. It fails a test that touches a machine-wide resource without a `serial` marker, and supplies the parallel-safety signal the test gate uses. It is staged as a package inside the harness. [Testing at agent speed]({{ '/sections/22-shipping-with-agents/testing-at-agent-speed.html' | relative_url }}) covers it.

### A host cleanup package

Cleanup for temporary files, stale processes, memory pressure and full disks. It composes the operating system's own services and resource controls, and adds only a proof that a file or process belongs to the job before it is removed. It is staged inside the harness, with a public repository as the exit gate of its last phase.

### An event dispatch framework

A small framework that replaces timed polling with events. Sources, routes, targets and delivery channels are base classes, so a new system plugs in by subclassing one and adding one config entry. Every event names the sessions it is for before anything is written, so one message wakes one session. [Coordinating several sessions]({{ '/sections/09-session-coordination/' | relative_url }}) covers why polling stopped scaling.

### A public core of the harness

The general parts of the harness itself, built by a release engine from a pinned private commit and checked by the gate on [Keeping private details out]({{ '/sections/23-harness-subsystems-as-packages/private-detail-gate.html' | relative_url }}). Once it is published, the private harness becomes a downstream of it and carries only private extensions.

## How to tell which form a subsystem should take

| Question | If yes | If no |
|---|---|---|
| Could someone outside this setup use it, in a general form? | its own public repository and package | keep it private |
| Does it replace live code? | stage it under `packages/` first, then split | it can start in its own repository |
| Is it small and used only by the harness? | a package inside the harness is enough | its own repository |
| Does it need private data to work? | the general part is public; the data and its adapter stay private | the whole thing can be public |

## Sources

- eval-ratchet's design and status: [eval-ratchet repository](https://github.com/sergeiwallace/eval-ratchet), its README, read for [Case studies]({{ '/sections/20-loop-engineering/case-studies.html' | relative_url }}).
- firstmate: [kunchenguid/firstmate on GitHub](https://github.com/kunchenguid/firstmate), as cited on [Coordinating several sessions]({{ '/sections/09-session-coordination/' | relative_url }}). My fork: Sergei Wallace and contributors, [firstmate](https://github.com/sergeiwallace/firstmate). Verified 2026-12-09.
- LangGraph: LangChain, [LangGraph overview](https://docs.langchain.com/oss/python/langgraph/overview). Verified 2026-12-09.
- aido's description: from its README in the author's private checkout, read 2026-12-09.
- The planned packages: the author's own harness and its designs, described by what they do. Names, scope and dates may change before release.

{% include page_nav.html %}
