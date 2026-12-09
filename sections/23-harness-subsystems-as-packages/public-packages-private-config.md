---
title: "Public packages, private config"
parent: "Harness subsystems as packages"
nav_order: 2
last_updated: "2026-12-09"
---

{% include page_nav.html %}

# Public packages, private config

Part of [Harness subsystems as packages]({{ '/sections/23-harness-subsystems-as-packages/' | relative_url }}).

A package is only reusable if it works without the harness that grew it. This page covers the rules that make that true. A module takes explicit inputs and never imports its host. The host reaches it through a small interface and an adapter, and enables it per machine in configuration. It moves out of the harness in stages, so there is always one live copy.

## Contents
{: .no_toc .text-delta }

1. TOC
{:toc}

## A module that runs alone

A module here means a unit of code with its own project file, its own declared dependencies and its own tests. Three rules keep it independent:

- It takes explicit inputs: arguments, a config file path, environment settings it documents. It never reads the host's config files directly or searches sibling folders to find the host.
- Its tests run with no host installed.
- Where its content is general, it is written ready to publish: generic names, no personal or employer detail, and a README that lets a stranger install and configure it.

A module that breaks any rule cannot be moved out later without a rewrite.

## Ports and adapters

Ports and adapters, also called hexagonal architecture, is a design pattern from Alistair Cockburn. A component exposes a port, which is an interface it defines, and each outside system connects through an adapter written for that port. Neither side depends on the other's internals.

In the harness, the package exposes the port: a command-line tool with a version probe that has no side effects, or a small Python API. The harness owns the adapter that calls it, and a capability entry that describes it. The adapter resolves everything at call time:

1. Read the current configuration.
2. Check the capability's mode: on, off or automatic.
3. Probe that the package is installed and the version is acceptable.
4. Only then call it.

A disabled capability gets no probes and no imports. An optional capability that is missing returns a named "unavailable" result with how to fix it, and unrelated work carries on. A required one that is missing refuses before any write.

### Example: an optional package on two machines

```toml
[capabilities.eval-runner]
mode = "auto"
machines = ["build-box", "laptop"]
```

| Machine | Listed | Installed | Result |
|---|---|---|---|
| build-box | yes | yes | the adapter calls the package |
| laptop | yes | no | "unavailable: install with `uv tool install evalratchet`"; other work continues |
| a third machine | no | yes | treated as undeclared; never called |

The third row matters. Installed does not mean enabled. Configuration decides, and enabling a capability grants it no extra authority: each part of the harness still checks its own permissions when it acts.

## Optional dependencies, per machine

The private harness declares each package as an optional dependency, so a machine that does not need it never installs it. A Python package goes in an extra in the project file; a command-line tool gets a capability entry. The machine's bootstrap installs what that machine enables, with the standard installer and its lockfile. For Python that is `uv`; the harness never uses `pip` directly.

On a machine where the package itself is being developed, the install is editable and points at the package's checkout. A change then takes effect there without a release.

## Moving a subsystem out in stages

A subsystem that replaces live code moves in four steps:

1. Stage it as a package inside the harness, under a `packages/` folder, with its own project file.
2. Move each caller to the staged package one at a time, through a local path dependency.
3. Retire the old code as its last caller leaves.
4. Split the package into its own public repository and publish it.

At no point do two copies of the behaviour run side by side. A new public repository running beside the code it replaces would mean two places to fix every bug.

Once split, a change to the subsystem lands in the package's repository. The harness picks it up through a version bump or a reinstall, not through a pull request to the harness. That keeps subsystem work out of the harness's busiest merge path.

## One shared core, extended per repository

The same reasoning applies one level up. The general parts of the harness itself can be one shared public core, and each private setup extends it. A setup adapts the core in a fixed order:

1. Configuration data first.
2. Then a declared extension module, injected where the core allows it.
3. Only as a last resort, a version-pinned replacement of a whole file.

A change every setup needs goes into the core. The private harness becomes a downstream of the public core, carrying only its private extensions. This direction is planned for the harness described on this site: the shared parts would be published from it, and the private parts kept as a layer on top.

## Pitfalls

| Pitfall | What happens | Instead |
|---|---|---|
| The module imports its host | it cannot run, test or move alone | explicit inputs only |
| A broad import-error catch as "optional" | a broken install looks like an absent one | catch only the exact missing names |
| Installed treated as enabled | a package runs where nobody chose it | the mode in configuration decides |
| A new repository beside the live code | two copies of every bug | stage, migrate callers, retire, then split |
| A plugin API before anyone needs one | a trust and versioning surface with no user | add it when the first integration must add a command |

## Sources

- Ports and adapters: Alistair Cockburn, "Hexagonal architecture", 2005, [alistair.cockburn.us/hexagonal-architecture](https://alistair.cockburn.us/hexagonal-architecture/). Not re-checked for this version.
- uv, the Python package installer: [uv documentation](https://docs.astral.sh/uv/). Not re-checked for this version.
- The module rules, the adapter sequence, the staging steps and the composition order: the author's own harness and its build procedure, described conceptually. The configuration example is illustrative.

{% include page_nav.html %}
