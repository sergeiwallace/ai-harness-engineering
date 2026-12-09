---
title: "Keeping private details out"
parent: "Harness subsystems as packages"
nav_order: 3
last_updated: "2026-12-09"
---

{% include page_nav.html %}

# Keeping private details out

Part of [Harness subsystems as packages]({{ '/sections/23-harness-subsystems-as-packages/' | relative_url }}).

A private harness is full of names that must not leave it: machine names, session names, internal task identifiers, file paths, employer and client names, account numbers. A public package built from it has to ship none of them. Agents make this harder, because they copy names from the context they were given into code, comments, tests and commit messages without noticing. This page covers a gate that checks what may ship, and why it works from an allowlist rather than a list of forbidden words.

## Contents
{: .no_toc .text-delta }

1. TOC
{:toc}

## Why a denylist is not enough

A denylist is a list of forbidden terms, scanned for in every file. It is the obvious first gate, and it fails in two ways:

- It finds only the names someone remembered to list. A new machine, a new colleague or a new project is missing until someone adds it.
- The list itself is private. Shipping a scanner with its list publishes the very names it protects.

## The gate asks what explains each name

The harness's gate turns the question around. It extracts every identifier-like token from every file that would ship, and asks whether a public source explains it. A token is explained when it is:

- an ordinary word in a public dictionary or vocabulary,
- a name from the language's standard library or a declared dependency,
- a name born in the shipped code itself, or
- an entry in a reviewed vocabulary, with a reason and an expiry date.

Anything unexplained is a finding. A token is treated as private when it also occurs in the private corpus. The gate builds that corpus at run time from the owner's private repositories, task store, configuration and identities. The corpus is never written into the public tree.

### Example: three findings

| Token in a shipped file | Explained by | Verdict |
|---|---|---|
| `worktree` | git's documentation, a public source | passes |
| `export_rows` | defined in the shipped code | passes |
| `build-box-7` | nothing public; it appears in the private machine list | finding: rename it, or remove the line |

## Layers around the core check

| Layer | What it catches |
|---|---|
| Shape detectors | patterns such as account numbers, email addresses, home-directory paths and task identifiers |
| A secret scanner | credentials and tokens, with the scanner's own rules |
| A semantic review by a model | context a token check misses, such as a sentence that describes a client's project without naming it |
| Expiring exceptions | a reviewed reason to ship a flagged token, which lapses on a set date |
| A person signs the exact candidate | the tree, the commit message and the metadata that will be pushed, shown byte for byte |

The gate runs on every pull request that touches a file that would ship, and again before each release. A finding on a pull request is a report, not a block on the private repository. The release itself stops until every finding is resolved.

## How the public tree is built

The public tree is not the private repository with some files deleted. A release engine builds it:

1. It starts from a pinned commit of the private repository.
2. It selects files by an allowlist. A file is excluded unless it is listed.
3. It rewrites the private terms it knows about.
4. It runs the gate on the result.
5. It writes a manifest of what was included and a register of what changed since the last release.
6. A person reviews and signs that exact candidate, and only then is it pushed.

## The same rule for this site

This wiki is written from a private harness, so its pages pass a smaller version of the same check. Every added line is scanned for machine names, session names, internal identifiers, private paths and employer or client names before it is committed. The site's own text check refuses absolute home-directory paths and email addresses. Examples use made-up names such as `build-box` and `export-session`.

## Pitfalls

| Pitfall | What happens | Instead |
|---|---|---|
| A denylist only | new private names ship until someone lists them | require a public source for every name |
| Shipping the scanner's word list | the list publishes what it protects | build the private corpus at run time, outside the tree |
| A scan only at release | private names spread through many commits first | report on every pull request that touches shipped files |
| Exceptions with no expiry | the exception list becomes a second allowlist nobody reviews | a reason and a date on every exception |
| No human look at the final bytes | a rewrite rule mangles a file and nobody sees it | a person signs the exact candidate |

## Sources

- Secret scanning: Gitleaks contributors, maintained by Truffle Security, [Gitleaks](https://github.com/gitleaks/gitleaks), also cited in [Git hooks, CI and linters]({{ '/sections/06-hooks-scripts-and-linters/git-hooks-ci-and-linters.html' | relative_url }}). Verified 2026-12-09.
- The gate's design, its layers and the release engine: the author's own harness, described conceptually. The examples use invented names.

{% include page_nav.html %}
