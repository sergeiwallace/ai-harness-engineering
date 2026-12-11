# Page scores at `d4eef2e`

Judge `judge-593e49d653fa75cd`, model `us.anthropic.claude-opus-5-5`, mode `criterion`. 26 pages. Verdict files: `evals/quality/runs/d4eef2e/`.

A score is a band out of 5 and, inside it, the criteria passed out of 12. The judge alone
never gives more than 3/5. Each failed criterion carries the one sentence the judge wrote,
or, for a criterion decided by measurement, what the capture measured.

| Page | Score | Failed criteria |
|---|---|---|
| Self-Improving AI Loops: Hill-Climbing with Evals (`/talk/loop-engineering/`) | 2/5 (4 of 12) | 3 First screen: Screen 1 shows the title, a 15-card grid of talk stops and a three-row term table, but no 3-to-5 key-point list and no diagram.<br>4 Visual quality: No screen shows a diagram; screen 1 has only a grid of numbered talk-stop link cards and tables, which explain no idea with labelled parts or arrows.<br>6 Skimmable: The "Presenting from this site" section covers three things: site presenter mode in a paragraph, the deck's key table, and stable slide addresses. That is not one quickly grasped point.<br>7 Structure: In "Presenting from this site", a three-line paragraph of three sentences plus another sentence come before the key table, more than one sentence.<br>8 Detail behind links: The "Presenting from this site" and "Slides" sections end with a key table and expandable slide lists, and neither has a "Read more" line.<br>9 Depth: The page is a talk agenda with slide lists, a term table and sources; it has no worked example with concrete numbers and no table of what goes wrong.<br>10 Audience fit: The stop list on the first screens uses evals, pass@k and pass^k, ratchet, ablations and negative controls without explanation; the word list defines only harness, loop engineering and hill-climbing.<br>12 Story order: The page opens with a one-line description, then an agenda, a terms table, presenting keys, slide lists and sources; it has no why-it-matters, what-goes-wrong or try-it section. |
| Hill-climbing and quality ratchets (`/sections/10-orchestration/hill-climbing.html`) | 2/5 (7 of 12) | 4 Visual quality: The Local maxima surface image on screen 4 carries only an equation, with neither peak labelled as local or highest and no climb path shown.<br>6 Skimmable: In "Local maxima" the only figure is a formula over an unlabelled mesh with no peaks marked, so the point is not readable from the figure in seconds.<br>7 Structure: In the "Local maxima" section the only visual is a surface plot with a formula and no labels on the peaks, so no labelled figure, table or list.<br>10 Audience fit: Terms such as temperature, commit, branch, CI job, pre-commit hook, compaction, held-out set and turn clause appear unexplained; the word list covers only six terms.<br>11 Source support: In 'Running a climb in Claude Code', the 1,000-agent run cap is an outside number, but the Sources entry for the workflows docs covers only the prompt pattern. |
| Self-improving harness research (`/sections/17-building-a-harness/self-improving-harnesses.html`) | 2/5 (9 of 12) | 4 Visual quality: In the outer-loop diagram on screens 2–3, the note 'the evaluator is outside the loop' is set much smaller than the other labels, so the diagram is not uniform.<br>10 Audience fit: The word list leaves out terms a chat-app user would not know, such as inference cost, resolve rate, diff, merge, repository and revert the commit, used in later sections.<br>12 Story order: No why-it-matters section comes before how it works; the personal-harness stakes appear only after The common shape, evidence and counter-result sections. |
| Case studies (`/sections/20-loop-engineering/case-studies.html`) | 2/5 (10 of 12) | 6 Skimmable: "This site: every check passed and the page was broken" pairs a five-step timeline with a separate quote table, and "what changed" adds bullets to its table, so neither rests on one element.<br>10 Audience fit: The word list omits terms used later, such as suites, deterministic graders, merged, repository, baseline and candidate, and 95 percent confidence, which a chat-only user would not know. |
| From prompts to context to loops (`/sections/20-loop-engineering/from-prompts-to-loops.html`) | 2/5 (10 of 12) | 6 Skimmable: The section "The inner loop: one task" makes two points: a four-step list of how the loop runs and a separate table of when it ends.<br>10 Audience fit: Several terms a chat-only user would not know go unexplained, such as 'context map' and 'loop detection' in the four-changes section and 'hooks' in the tools table. |
| Hill-climbing and its traps (`/sections/20-loop-engineering/hill-climbing-traps.html`) | 2/5 (10 of 12) | 6 Skimmable: The "Why it matters" section stacks a chart and a six-row table covering several different traps, so it makes more than one point to absorb in seconds.<br>10 Audience fit: In the reward hacking worked example, SWE-bench, LiveCodeBench and "overloading comparison operators" are never explained, and Terminal-Bench 2.0 in the source notes is not explained either. |
| Long-running autonomy with a person in the loop (`/sections/20-loop-engineering/long-running-autonomy.html`) | 2/5 (10 of 12) | 6 Skimmable: The section "What a long run is" pairs a comparison table with a separate numbered list of four things to fix, so it makes two points.<br>10 Audience fit: Terms a chat-only user would not know, such as "compacted", "a climb", "case set", "promote" and "known-bad control", appear in the parts 1–4 and ironies sections unexplained and are missing from the word list. |
| The self-improving harness (`/sections/20-loop-engineering/self-improving-harness.html`) | 2/5 (10 of 12) | 6 Skimmable: The "Honest limits" section pairs a dense four-study table with a separate four-point takeaway list and a caveats block, so it cannot be grasped in seconds.<br>10 Audience fit: In 'The evaluator sits outside the loop', 'protected paths' is never explained, and 'the same budget' is undefined in the study tables, which loses chat-only users. |
| Self-improving systems (`/sections/20-loop-engineering/self-improving-systems.html`) | 2/5 (10 of 12) | 6 Skimmable: "Why it matters" stacks a bar chart, a dense five-row results table and an expandable block, and "What the loop edits" pairs a diagram with a four-column table.<br>10 Audience fit: Terms a chat-app user would not know, such as reward hacking (What goes wrong), preprint (Honest limits) and lineage (Where the evaluator sits), are neither explained nor in the word list. |
| Case study: green checks, broken page (`/sections/24-evaluations/case-study-green-checks-broken-page.html`) | 2/5 (10 of 12) | 4 Visual quality: The loop diagrams on screen 3 and in the opened block on screens 4–5 have arrows of clearly different lengths, short stubs beside long ones, which the page itself calls uneven.<br>10 Audience fit: The word list covers pull requests and checks, but 'repository', 'committed', 'eval-driven loop', 'model judge' and 'decision record' in later sections are never explained for chat-app users. |
| Test tampering and oracle integrity (`/sections/12-testing/oracle-integrity.html`) | 3/5 (9 of 12) | 7 Structure: The 'Putting it in a brief' section has no figure, table or list, only a sentence and a six-line paragraph of prose inside a code box.<br>10 Audience fit: The first-screen word list omits terms a chat-app user would not know, such as escalation channel, spec, fixture, branch, merge gate, PreToolUse hook and commit trailer, and none is explained where it first appears.<br>11 Source support: The 'exploratory approaches' aside cites Consort's quotation and SpecGuard's 72.8% figure, but neither preprint appears in the Sources list. |
| Verification, trust and incentives (`/sections/21-agent-management-science/verification-and-trust.html`) | 3/5 (10 of 12) | 10 Audience fit: The word list covers diff, CI and pull request, but 'refactor', 'exit code', 'merge' and 'the gate' appear in later sections and are never explained.<br>11 Source support: In the 'Verify the record' section's expandable block, the finding that agents report work they did not do points to another site page, not the Sources list. |
| Goals and loops (`/sections/10-orchestration/goals-and-loops.html`) | 3/5 (11 of 12) | 10 Audience fit: The word list covers turn, goal and Stop hook, but later sections use worktrees, unlanded work, exit code, standard input, cron and skill without explaining them to chat-app users. |
| Evaluating a harness change (`/sections/16-logging-and-evaluation/evaluating-changes.html`) | 3/5 (11 of 12) | 10 Audience fit: Terms a chat-app user would not know, such as hook (Key points), reasoning effort (Why it matters) and friction log (task set section), are never explained. |
| pass@k and pass^k (`/sections/16-logging-and-evaluation/pass-at-k.html`) | 3/5 (11 of 12) | 10 Audience fit: The word list covers k, p and pooled, but harness, test suite, patch, dirty working tree and sampling without replacement go unexplained in the later sections and aside. |
| Loop Engineering (`/sections/20-loop-engineering/`) | 3/5 (11 of 12) | 10 Audience fit: The 'Related pages' expandable block uses "Stop hooks", "/goal", "/loop", "local maxima" and "model judges" with no explanation, and the word list omits them. |
| Anatomy of an eval-driven loop (`/sections/20-loop-engineering/anatomy-of-an-eval-loop.html`) | 3/5 (11 of 12) | 10 Audience fit: Terms such as "hill-climbing" in the published-example section and "paired comparison" in the held-out check block are never explained, and neither appears in the word list. |
| Start here: loops without a custom harness (`/sections/20-loop-engineering/beginner-on-ramp.html`) | 3/5 (11 of 12) | 10 Audience fit: The first screen says "eval-driven loop", but "eval" is never defined there or in the word list, which covers only model, tool, context, agent, case set and grader. |
| The ratchet (`/sections/20-loop-engineering/the-ratchet.html`) | 3/5 (11 of 12) | 10 Audience fit: The word list skips terms a chat user meets early: 'case', 'run' and 'development cases' (Why it matters table), then 'baseline' and 'temperature', all used without explanation. |
| Negative controls and ablations (`/sections/24-evaluations/controls-and-ablations.html`) | 3/5 (11 of 12) | 10 Audience fit: Terms a chat-only user would not know are never explained: 'eval' throughout, and 'overloading comparison operators' and 'special-casing' in the ImpossibleBench shortcuts block. |
| Graders: deterministic first (`/sections/24-evaluations/graders.html`) | 3/5 (11 of 12) | 10 Audience fit: Terms such as "schema check", "parses", "sandbox", "the build" and "shell example" in the grader and tools tables are never explained and are missing from the word list. |
| Model judges and how to trust them (`/sections/24-evaluations/model-judges.html`) | 3/5 (11 of 12) | 10 Audience fit: Pipeline terms such as "grader", "block a release", "release gate" and "draft flag" are never explained for chat-only users, and the word list leaves them out. |
| Repeated runs: pass@k and pass^k (`/sections/24-evaluations/repeated-runs.html`) | 3/5 (11 of 12) | 10 Audience fit: The word list covers several terms, but "regression", "revert", "grader" and "95 percent confidence" in later sections are never explained for a chat-app user. |
| Harness habits in a chat app (`/sections/19-chat-and-desktop-clients/harness-habits-in-a-chat-app.html`) | 3/5 (12 of 12) | none |
| How to start on Monday (`/sections/20-loop-engineering/start-monday.html`) | 3/5 (12 of 12) | none |
| Evaluations (`/sections/24-evaluations/`) | 3/5 (12 of 12) | none |

## Pages per band

| Band | Pages |
|---|---|
| 1/5 | 0 |
| 2/5 | 10 |
| 3/5 | 16 |

## Pages failing each criterion

| Criterion | Pages failing, of 26 |
|---|---|
| 1 Renders | 0 |
| 2 Reflows under zoom | 0 |
| 3 First screen | 1 |
| 4 Visual quality | 4 |
| 5 Block text | 0 |
| 6 Skimmable | 8 |
| 7 Structure | 3 |
| 8 Detail behind links | 1 |
| 9 Depth | 1 |
| 10 Audience fit | 23 |
| 11 Source support | 3 |
| 12 Story order | 2 |

## Verdicts read more than once

Where the first reading of a criterion differed from the verdict stored for the last kept
version, it was read twice more, and twice more again if the three split. The majority is
the verdict counted above.

| Page | Criterion | Readings, in order | Counts as |
|---|---|---|---|
| `/talk/loop-engineering/` | 5 Block text | 3: pass, pass, pass | pass |
| `/sections/17-building-a-harness/self-improving-harnesses.html` | 4 Visual quality | 3: fail, fail, fail | fail |
| `/sections/17-building-a-harness/self-improving-harnesses.html` | 6 Skimmable | 3: pass, pass, pass | pass |
| `/sections/17-building-a-harness/self-improving-harnesses.html` | 12 Story order | 5: fail, pass, fail, pass, fail | fail |
| `/sections/20-loop-engineering/from-prompts-to-loops.html` | 6 Skimmable | 5: fail, fail, pass, fail, fail | fail |
| `/sections/20-loop-engineering/hill-climbing-traps.html` | 6 Skimmable | 5: fail, fail, pass, fail, fail | fail |
| `/sections/20-loop-engineering/long-running-autonomy.html` | 6 Skimmable | 5: pass, fail, fail, fail, pass | fail |
| `/sections/12-testing/oracle-integrity.html` | 5 Block text | 5: fail, pass, pass, pass, pass | pass |
| `/sections/12-testing/oracle-integrity.html` | 6 Skimmable | 3: pass, pass, pass | pass |
| `/sections/21-agent-management-science/verification-and-trust.html` | 11 Source support | 5: fail, fail, pass, fail, fail | fail |
| `/sections/10-orchestration/goals-and-loops.html` | 6 Skimmable | 5: fail, pass, pass, pass, fail | pass |
| `/sections/20-loop-engineering/` | 4 Visual quality | 5: fail, pass, pass, pass, pass | pass |
| `/sections/20-loop-engineering/` | 12 Story order | 3: pass, pass, pass | pass |
| `/sections/19-chat-and-desktop-clients/harness-habits-in-a-chat-app.html` | 9 Depth | 3: pass, pass, pass | pass |
| `/sections/19-chat-and-desktop-clients/harness-habits-in-a-chat-app.html` | 10 Audience fit | 3: pass, pass, pass | pass |
| `/sections/19-chat-and-desktop-clients/harness-habits-in-a-chat-app.html` | 11 Source support | 3: pass, pass, pass | pass |
| `/sections/19-chat-and-desktop-clients/harness-habits-in-a-chat-app.html` | 12 Story order | 3: pass, pass, pass | pass |
| `/sections/20-loop-engineering/start-monday.html` | 6 Skimmable | 3: pass, pass, pass | pass |
| `/sections/20-loop-engineering/start-monday.html` | 10 Audience fit | 3: pass, pass, pass | pass |

## Cost of the run

260 model calls, 402402 input tokens, 920126 written to the prompt cache, 1366920 read from it, 89603 output tokens: 9.10 US dollars at list price.
Further readings for the keep rule: 54 model calls, 1.63 US dollars.
Price source: AWS Pricing API, standard on-demand rows for the model in the us geography, read 2026-12-11.
