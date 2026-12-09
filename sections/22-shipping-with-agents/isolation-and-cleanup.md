---
title: "Isolation and cleanup"
parent: "Shipping with agents"
nav_order: 5
last_updated: "2026-12-09"
---

{% include page_nav.html %}

# Isolation and cleanup

Part of [Shipping with agents]({{ '/sections/22-shipping-with-agents/' | relative_url }}).

Many sessions editing one repository need separate working copies, or they overwrite each other's files. Git worktrees give each session its own copy cheaply. The cost moves to cleanup: hundreds of worktrees and branches pile up, and deleting one by hand risks losing work that never merged. This page covers one worktree per session and the rules that let a program delete a worktree safely, without asking a person each time.

[Worktree isolation]({{ '/sections/08-delegation/worktree-isolation.html' | relative_url }}) covers how a sub-agent gets its own worktree. This page covers the whole lifecycle across many sessions.

## Contents
{: .no_toc .text-delta }

1. TOC
{:toc}

## One worktree per session

A git worktree is a second working directory attached to the same repository, checked out on its own branch. Worktrees share the repository's object store, so creating one is fast and uses little disk.

The harness rule is that every session that edits any file works in its own worktree, branched from a fresh copy of main. The repository's main working tree is read-only to sessions. That includes one-line documentation edits: two sessions editing the main tree at once can silently overwrite each other.

| Kind of worktree | Created by | Lives for | Cleaned up |
|---|---|---|---|
| A session's home worktree | the launcher, when the session starts | the session's whole life | never by a program; only when the person asks for that one |
| A task or sub-agent worktree | the session, for one task | until its work merges | automatically, once proved merged |
| A scratch worktree in another repository | the session, for a cross-repository change | one change | automatically, once proved merged |

Each new worktree also needs its own environment for tools, such as a Python virtual environment. Without one, a test run in the worktree may silently use another checkout's code.

### Example: starting a task

```bash
git fetch origin
git worktree add -b wt/export-fix/regression-test \
  .worktrees/export-fix-agents/regression-test origin/main
```

The branch name records which session owns it and what the task is. The path puts it under that session's folder, which tells the cleanup program whose it is.

## Proving a worktree is merged

Deleting a worktree is safe when nothing in it is unique: every commit on its branch is already on main, and the directory holds no uncommitted change. "Already on main" is harder to prove than it sounds. A squash merge creates a new commit with a different identifier, so the branch's commits never appear on main by name.

The harness proves it by content. For each file the branch changed, it checks that the exact content exists on main, or in a commit main can reach. A worktree whose branch holds only content main already has can go. One with any unique content is kept and reported.

The proof has known edges, and each one is a refusal rather than a guess:

| Edge | Why content comparison is unsure | What the program does |
|---|---|---|
| A clean filter rewrites files on commit | the stored bytes differ from the working file | keeps the worktree |
| A file mode or a symlink changed | content alone does not show it | keeps it unless the mode change is also on main |
| An ignored file holds work | git does not track it | keeps it and names the file |
| The proof itself cannot finish | a timeout or an unreadable object | keeps it |

## Anchor before delete

Before it deletes anything, the program writes a backup reference to the branch's last commit in a separate store. A reference is a name that points at a commit, so the commit stays reachable even after the branch and worktree are gone. If the proof was wrong, the work can be restored from the anchor.

## A reconciler, not an exit hook

The first idea was to clean up when a session exits. Sessions do not always exit cleanly: they crash, are killed, or lose context before they merge their work. A cleanup that depends on the exit misses exactly those cases.

The harness uses a reconciler instead. A reconciler is a program that repeatedly compares the desired state with the actual state and acts on the difference, the pattern Kubernetes controllers use. Each pass rederives everything from scratch: which worktrees exist, which are proved merged, which are live. It trusts no earlier result. It runs on hook events and on a timer.

Safety limits common to mature reconcilers apply:

- It writes a journal entry with the full evidence before every deletion.
- It caps how many items one pass may delete, so a bug cannot empty the repository's worktrees in one run.
- An item that fails repeatedly is set aside and reported, instead of retried forever.
- It checks after each deletion that the result is what it expected.
- A session's home worktree is never a candidate, however stale it looks.

### Example: one reconcile pass

```text
reconcile pass 14:30Z  repository: web
  .worktrees/export-fix-agents/regression-test  merged by content   anchor written  removed
  .worktrees/export-fix-agents/docs-update      2 unique files      kept, reported to owner
  .worktrees/export-fix                          session home        never a candidate
  branch wt/export-fix/regression-test           anchored, retired
pass summary: 1 removed, 1 branch retired, 1 kept, 0 errors (cap 25)
```

## Branches pile up too

A worktree removal can keep its branch as a recovery anchor. In the harness that meant one more stale branch per cleanup, because the branch-retirement tool could only be run by a session. Branch retirement then moved into the same reconcile pass: anchor first, journal first, and a cap on how many branches one pass retires.

## Who owns an unmerged worktree

A worktree with unique content gets a merge-readiness verdict:

| Verdict | Meaning | What happens |
|---|---|---|
| Ready | its change is complete and its checks pass | the owner, or any session, lands it and then it is cleaned up |
| Needs work | unique content that is not ready | its live owner gets one message; after a grace period another session may take it over |
| Owner unknown | no live session claims it | it is kept and listed for a coordinator |

## Pitfalls

| Pitfall | What happens | Instead |
|---|---|---|
| Sessions editing the main working tree | silent overwrites between sessions | one worktree per session, main tree read-only |
| Cleaning up on session exit | crashed sessions leave their worktrees forever | a reconciler that rederives state each pass |
| "Merged" checked by commit identifiers | squash merges look unmerged, or the reverse | prove by content |
| Deleting without a backup reference | a wrong proof loses work for good | anchor before delete |
| A name pattern as the only sign of a session home | a feature worktree with a similar name is never cleaned | a marker written by the launcher |

## Sources

- `git worktree`: Git project, [git-worktree Documentation](https://git-scm.com/docs/git-worktree), also cited in [Worktree isolation]({{ '/sections/08-delegation/worktree-isolation.html' | relative_url }}). Verified 2026-12-09.
- The controller pattern: Kubernetes Authors, [Controllers](https://kubernetes.io/docs/concepts/architecture/controller/), Kubernetes documentation, 2020. Verified 2026-12-09.
- The proof edges, the anchor store, the reconcile limits and the branch pile: the author's own harness, described conceptually. The transcripts are illustrative.

{% include page_nav.html %}
