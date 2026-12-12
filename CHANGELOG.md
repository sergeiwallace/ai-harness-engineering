# Changelog

Every change to the published site, newest first. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

The whole site has one [semantic version](https://semver.org/), kept in `_data/site_version.yml`
with the digest of every rendered file. A patch release edits existing pages or slides. A minor
release adds or removes a page or section, or changes the navigation. A major release is the
owner's call. Each entry lists the rendered files it changed, with the page title where the file
is a page.

Write an entry with `python3 scripts/site_version.py bump --patch --pr <number> --summary "<one
line>"` (or `--minor`) after the change is committed. The `site/version` evaluation case refuses a
change to a rendered file that has no matching version and entry. Before pushing, run `python3
scripts/site_version.py check --base origin/main`, which also refuses a rewritten digest that
carries no new version.

## [0.12.0] - 2026-12-12T01:18:56Z

[Pull request #24](https://github.com/sergeiwallace/ai-harness-engineering/pull/24): The loop visualization runs a real spam-rule hill-climb: the steps go around the loop in order, and the chart shows development and held-out scores per round.

### Added

- `assets/images/loop-visualization/round-2-reverted.png`
- `loop-visualization/app/assets/index-BSJoGg2v.js`
- `loop-visualization/app/assets/index-DTU08kKr.css`

### Changed

- `loop-visualization/app/index.html`
- Loop visualization (`loop-visualization/index.md`)

### Removed

- `loop-visualization/app/assets/index-CqMO-llb.css`
- `loop-visualization/app/assets/index-DCE45M8Y.js`

## [0.11.9] - 2026-12-11T16:29:45Z

[Pull request #75](https://github.com/sergeiwallace/ai-harness-engineering/pull/75): The sequence diagram on the self-improving harness research page fills the content column, and its labels read at 12 px or more at 1920 wide.

### Changed

- `assets/images/17-building-a-harness/optimizer-round-sequence.svg`
- Self-improving harness research (`sections/17-building-a-harness/self-improving-harnesses.md`)

## [0.11.8] - 2026-12-11T16:12:13Z

[Pull request #72](https://github.com/sergeiwallace/ai-harness-engineering/pull/72): The talk page says its key terms in plain words and links to its word list; the self-improving harness research page shows one line per study; the building-a-harness overview log fits its box at 200 percent zoom.

### Changed

- Building your own harness (`sections/17-building-a-harness/overview.md`)
- Self-improving harness research (`sections/17-building-a-harness/self-improving-harnesses.md`)
- Self-Improving AI Loops: Hill-Climbing with Evals (`talk/loop-engineering/index.md`)

## [0.11.7] - 2026-12-11T15:48:46Z

[Pull request #70](https://github.com/sergeiwallace/ai-harness-engineering/pull/70): On the building-a-harness overview, the four-layer table and one code block no longer need a sideways scroll at 200 and 250 percent zoom.

### Changed

- Building your own harness (`sections/17-building-a-harness/overview.md`)

## [0.11.6] - 2026-12-11T15:36:44Z

[Pull request #71](https://github.com/sergeiwallace/ai-harness-engineering/pull/71): Traps page: one point per section. Trust page: the overstated-gains claim cites its source, and four terms join the word list.

### Changed

- Hill-climbing and its traps (`sections/20-loop-engineering/hill-climbing-traps.md`)
- Verification, trust and incentives (`sections/21-agent-management-science/verification-and-trust.md`)

## [0.11.5] - 2026-12-11T15:32:09Z

[Pull request #69](https://github.com/sergeiwallace/ai-harness-engineering/pull/69): Talk stop 1 now says the talk is for anyone using AI chat, Copilot or a coding agent on real work.

### Changed

- `_data/loop_talk.yml`

## [0.11.4] - 2026-12-11T15:19:44Z

[Pull request #66](https://github.com/sergeiwallace/ai-harness-engineering/pull/66): Round 3 on six pages: each section holds one figure, table or list, and the research page gains a Why it matters section.

### Changed

- `assets/images/17-building-a-harness/optimizer-round-sequence.svg`
- Self-improving harness research (`sections/17-building-a-harness/self-improving-harnesses.md`)
- Case studies (`sections/20-loop-engineering/case-studies.md`)
- From prompts to context to loops (`sections/20-loop-engineering/from-prompts-to-loops.md`)
- Long-running autonomy with a person in the loop (`sections/20-loop-engineering/long-running-autonomy.md`)
- The self-improving harness (`sections/20-loop-engineering/self-improving-harness.md`)
- Self-improving systems (`sections/20-loop-engineering/self-improving-systems.md`)

## [0.11.3] - 2026-12-11T15:09:08Z

[Pull request #68](https://github.com/sergeiwallace/ai-harness-engineering/pull/68): The talk page opens with three key points and a loop diagram, defines six more terms, and ends each section with a Read more line.

### Added

- `assets/images/talk-loop-engineering/hill-climbing-loop.svg`

### Changed

- Self-Improving AI Loops: Hill-Climbing with Evals (`talk/loop-engineering/index.md`)

## [0.11.2] - 2026-12-11T14:51:54Z

[Pull request #63](https://github.com/sergeiwallace/ai-harness-engineering/pull/63): Twelve talk pages explain the terms a chat-app user would not know, in the word list or where the term first appears.

### Changed

- Evaluating a harness change (`sections/16-logging-and-evaluation/evaluating-changes.md`)
- pass@k and pass^k (`sections/16-logging-and-evaluation/pass-at-k.md`)
- Anatomy of an eval-driven loop (`sections/20-loop-engineering/anatomy-of-an-eval-loop.md`)
- Start here: loops without a custom harness (`sections/20-loop-engineering/beginner-on-ramp.md`)
- From prompts to context to loops (`sections/20-loop-engineering/from-prompts-to-loops.md`)
- Hill-climbing and its traps (`sections/20-loop-engineering/hill-climbing-traps.md`)
- The ratchet (`sections/20-loop-engineering/the-ratchet.md`)
- Case study: green checks, broken page (`sections/24-evaluations/case-study-green-checks-broken-page.md`)
- Negative controls and ablations (`sections/24-evaluations/controls-and-ablations.md`)
- Graders: deterministic first (`sections/24-evaluations/graders.md`)
- Model judges and how to trust them (`sections/24-evaluations/model-judges.md`)
- Repeated runs: pass@k and pass^k (`sections/24-evaluations/repeated-runs.md`)

## [0.11.1] - 2026-12-11T14:35:50Z

[Pull request #64](https://github.com/sergeiwallace/ai-harness-engineering/pull/64): Two More reading backup slides at the end of the loop talk deck, with four posts and guides and four 2026 papers, each linking to the further reading page.

### Added

- `talk/loop-engineering/slides/screenshots/backup-more-reading-posts.png`
- `talk/loop-engineering/slides/screenshots/backup-more-reading-research.png`

### Changed

- Self-Improving AI Loops: Hill-Climbing with Evals (`talk/loop-engineering/index.md`)
- Presenter run sheet (`talk/loop-engineering/run-sheet.md`)
- `talk/loop-engineering/slides/screenshots/backup-benchmarks.png`
- `talk/loop-engineering/slides/screenshots/backup-eval-config.png`
- `talk/loop-engineering/slides/screenshots/backup-sources-2.png`
- `talk/loop-engineering/slides/screenshots/backup-sources-research.png`
- `talk/loop-engineering/slides/screenshots/backup-sources.png`
- `talk/loop-engineering/slides/screenshots/backup-workflows-vs-agents.png`
- `talk/loop-engineering/slides/screenshots/case-document-generation.png`
- `talk/loop-engineering/slides/screenshots/case-evalratchet.png`
- `talk/loop-engineering/slides/screenshots/case-my-harness.png`
- `talk/loop-engineering/slides/screenshots/case-this-talk.png`
- `talk/loop-engineering/slides/screenshots/chat-to-harness.png`
- `talk/loop-engineering/slides/screenshots/evolutionary-search.png`
- `talk/loop-engineering/slides/screenshots/four-loops-example.png`
- `talk/loop-engineering/slides/screenshots/graders-deterministic-first.png`
- `talk/loop-engineering/slides/screenshots/hill-climbing-traps.png`
- `talk/loop-engineering/slides/screenshots/humans-in-every-loop.png`
- `talk/loop-engineering/slides/screenshots/long-running-autonomy.png`
- `talk/loop-engineering/slides/screenshots/manual-loop.png`
- `talk/loop-engineering/slides/screenshots/model-judges.png`
- `talk/loop-engineering/slides/screenshots/negative-controls-and-ablations.png`
- `talk/loop-engineering/slides/screenshots/pass-at-k.png`
- `talk/loop-engineering/slides/screenshots/prompt-context-loop.png`
- `talk/loop-engineering/slides/screenshots/self-improving-agents.png`
- `talk/loop-engineering/slides/screenshots/start-monday.png`
- `talk/loop-engineering/slides/screenshots/the-ratchet.png`
- `talk/loop-engineering/slides/screenshots/title.png`
- `talk/loop-engineering/slides/screenshots/what-a-harness-is.png`
- `talk/loop-engineering/slides/screenshots/who-this-is-for.png`
- `talk/loop-engineering/slides/slides.md`

## [0.11.0] - 2026-12-11T14:03:25Z

[Pull request #58](https://github.com/sergeiwallace/ai-harness-engineering/pull/58): Add a further reading page to Loop Engineering: six themes, 47 verified sources, four of them woven into existing pages, and a stop-rule wording fix.

### Added

- `assets/images/20-loop-engineering/reading-map.svg`
- Further reading: loops, evals and self-improving harnesses (`sections/20-loop-engineering/further-reading.md`)

### Changed

- `_data/pages.yml`
- `assets/images/10-orchestration/climb-rounds.svg`
- Hill-climbing and quality ratchets (`sections/10-orchestration/hill-climbing.md`)
- Building your own harness (`sections/17-building-a-harness/overview.md`)
- Hill-climbing and its traps (`sections/20-loop-engineering/hill-climbing-traps.md`)
- Loop Engineering (`sections/20-loop-engineering/overview.md`)
- The self-improving harness (`sections/20-loop-engineering/self-improving-harness.md`)
- Benchmarks and saturation (`sections/24-evaluations/benchmarks.md`)
- Evaluations (`sections/24-evaluations/overview.md`)

## [0.10.13] - 2026-12-11T13:48:50Z

[Pull request #60](https://github.com/sergeiwallace/ai-harness-engineering/pull/60): Round 2 of the page quality climb: eight talk pages get one point a section, sourced claims and fuller word lists.

### Changed

- Self-improving harness research (`sections/17-building-a-harness/self-improving-harnesses.md`)
- Harness habits in a chat app (`sections/19-chat-and-desktop-clients/harness-habits-in-a-chat-app.md`)
- Case studies (`sections/20-loop-engineering/case-studies.md`)
- Long-running autonomy with a person in the loop (`sections/20-loop-engineering/long-running-autonomy.md`)
- Loop Engineering (`sections/20-loop-engineering/overview.md`)
- The self-improving harness (`sections/20-loop-engineering/self-improving-harness.md`)
- Self-improving systems (`sections/20-loop-engineering/self-improving-systems.md`)
- How to start on Monday (`sections/20-loop-engineering/start-monday.md`)

## [0.10.12] - 2026-12-11T13:16:49Z

[Pull request #59](https://github.com/sergeiwallace/ai-harness-engineering/pull/59): Loop visualization page: the body states the ratchet rule, a change is kept only when it beats the best version kept so far.

### Changed

- Loop visualization (`loop-visualization/index.md`)

## [0.10.11] - 2026-12-11T13:06:54Z

[Pull request #51](https://github.com/sergeiwallace/ai-harness-engineering/pull/51): Carries pull request #31: present mode shows each stop's content once and reflows at 100 to 250 percent zoom, the top bar names the slide's deck and the last-updated line drops its slide link. The talk page opens with its path as a numbered strip and three one-line definitions, and folds its slide tables and sources; the title slide's diagram is larger; the posts and guides sources take two slides; the slide screenshots are retaken.

### Added

- `talk/loop-engineering/slides/screenshots/backup-sources-2.png`

### Changed

- `_includes/head_custom.html`
- `_includes/page_meta.html`
- `_includes/page_nav.html`
- Self-Improving AI Loops: Hill-Climbing with Evals (`talk/loop-engineering/index.md`)
- Presenter run sheet (`talk/loop-engineering/run-sheet.md`)
- `talk/loop-engineering/slides/deck.css`
- `talk/loop-engineering/slides/screenshots/backup-benchmarks.png`
- `talk/loop-engineering/slides/screenshots/backup-eval-config.png`
- `talk/loop-engineering/slides/screenshots/backup-sources-research.png`
- `talk/loop-engineering/slides/screenshots/backup-sources.png`
- `talk/loop-engineering/slides/screenshots/backup-workflows-vs-agents.png`
- `talk/loop-engineering/slides/screenshots/case-document-generation.png`
- `talk/loop-engineering/slides/screenshots/case-evalratchet.png`
- `talk/loop-engineering/slides/screenshots/case-my-harness.png`
- `talk/loop-engineering/slides/screenshots/case-this-talk.png`
- `talk/loop-engineering/slides/screenshots/chat-to-harness.png`
- `talk/loop-engineering/slides/screenshots/evolutionary-search.png`
- `talk/loop-engineering/slides/screenshots/four-loops-example.png`
- `talk/loop-engineering/slides/screenshots/graders-deterministic-first.png`
- `talk/loop-engineering/slides/screenshots/hill-climbing-traps.png`
- `talk/loop-engineering/slides/screenshots/humans-in-every-loop.png`
- `talk/loop-engineering/slides/screenshots/long-running-autonomy.png`
- `talk/loop-engineering/slides/screenshots/manual-loop.png`
- `talk/loop-engineering/slides/screenshots/model-judges.png`
- `talk/loop-engineering/slides/screenshots/negative-controls-and-ablations.png`
- `talk/loop-engineering/slides/screenshots/pass-at-k.png`
- `talk/loop-engineering/slides/screenshots/prompt-context-loop.png`
- `talk/loop-engineering/slides/screenshots/self-improving-agents.png`
- `talk/loop-engineering/slides/screenshots/start-monday.png`
- `talk/loop-engineering/slides/screenshots/the-ratchet.png`
- `talk/loop-engineering/slides/screenshots/title.png`
- `talk/loop-engineering/slides/screenshots/what-a-harness-is.png`
- `talk/loop-engineering/slides/screenshots/who-this-is-for.png`
- `talk/loop-engineering/slides/slides.md`

## [0.10.10] - 2026-12-11T12:59:51Z

[Pull request #28](https://github.com/sergeiwallace/ai-harness-engineering/pull/28): The eval engine's new name, eval-ratchet, and its new address on every page and slide.

### Changed

- `_config.yml`
- `_data/loop_talk.yml`
- Anatomy of an eval-driven loop (`sections/20-loop-engineering/anatomy-of-an-eval-loop.md`)
- Case studies (`sections/20-loop-engineering/case-studies.md`)
- The ratchet (`sections/20-loop-engineering/the-ratchet.md`)
- Public packages, private config (`sections/23-harness-subsystems-as-packages/public-packages-private-config.md`)
- The packages (`sections/23-harness-subsystems-as-packages/the-packages.md`)
- Graders: deterministic first (`sections/24-evaluations/graders.md`)
- Self-Improving AI Loops: Hill-Climbing with Evals (`talk/loop-engineering/index.md`)
- Presenter run sheet (`talk/loop-engineering/run-sheet.md`)
- `talk/loop-engineering/slides/slides.md`

## [0.10.9] - 2026-12-11T12:47:13Z

[Pull request #57](https://github.com/sergeiwallace/ai-harness-engineering/pull/57): Loop visualization page shows a still of the visualization under its button.

### Added

- `assets/images/loop-visualization/round-1-kept.png`

### Changed

- Loop visualization (`loop-visualization/index.md`)

## [0.10.8] - 2026-12-11T12:03:50Z

[Pull request #54](https://github.com/sergeiwallace/ai-harness-engineering/pull/54): Four more linked pages reworked into the skim format: goals and loops, verification and trust, test tampering, hill-climbing. The case studies page says This site throughout.

### Added

- `assets/images/10-orchestration/climb-rounds.svg`
- `assets/images/10-orchestration/goal-loop.svg`
- `assets/images/12-testing/tamper-rates.svg`
- `assets/images/21-agent-management-science/trust-by-measurement.svg`

### Changed

- Goals and loops (`sections/10-orchestration/goals-and-loops.md`)
- Hill-climbing and quality ratchets (`sections/10-orchestration/hill-climbing.md`)
- Test tampering and oracle integrity (`sections/12-testing/oracle-integrity.md`)
- Case studies (`sections/20-loop-engineering/case-studies.md`)
- Verification, trust and incentives (`sections/21-agent-management-science/verification-and-trust.md`)

## [0.10.7] - 2026-12-11T11:33:24Z

[Pull request #49](https://github.com/sergeiwallace/ai-harness-engineering/pull/49): Four linked pages reworked into the skim format: evaluating a change, chat-app habits, self-improving research, pass@k.

### Added

- `assets/images/16-logging-and-evaluation/pass-at-k-two-stories.svg`
- `assets/images/17-building-a-harness/small-sample-noise.svg`
- `assets/images/19-chat-and-desktop-clients/who-enforces.svg`

### Changed

- Evaluating a harness change (`sections/16-logging-and-evaluation/evaluating-changes.md`)
- pass@k and pass^k (`sections/16-logging-and-evaluation/pass-at-k.md`)
- Self-improving harness research (`sections/17-building-a-harness/self-improving-harnesses.md`)
- Harness habits in a chat app (`sections/19-chat-and-desktop-clients/harness-habits-in-a-chat-app.md`)

## [0.10.6] - 2026-12-11T11:01:04Z

[Pull request #48](https://github.com/sergeiwallace/ai-harness-engineering/pull/48): The last five Loop Engineering pages get word lists and one-sentence section leads.

### Changed

- Case studies (`sections/20-loop-engineering/case-studies.md`)
- Long-running autonomy with a person in the loop (`sections/20-loop-engineering/long-running-autonomy.md`)
- The self-improving harness (`sections/20-loop-engineering/self-improving-harness.md`)
- Self-improving systems (`sections/20-loop-engineering/self-improving-systems.md`)
- How to start on Monday (`sections/20-loop-engineering/start-monday.md`)

## [0.10.5] - 2026-12-11T10:50:10Z

[Pull request #45](https://github.com/sergeiwallace/ai-harness-engineering/pull/45): Graders and the Evaluations overview get a word list and one block per section.

### Changed

- Graders: deterministic first (`sections/24-evaluations/graders.md`)
- Evaluations (`sections/24-evaluations/overview.md`)

## [0.10.4] - 2026-12-11T10:38:01Z

[Pull request #44](https://github.com/sergeiwallace/ai-harness-engineering/pull/44): Six Loop Engineering pages get word lists, one-screen sections and labelled diagrams.

### Changed

- `assets/images/20-loop-engineering/hill-climb.svg`
- `assets/images/20-loop-engineering/long-runs.svg`
- Anatomy of an eval-driven loop (`sections/20-loop-engineering/anatomy-of-an-eval-loop.md`)
- Start here: loops without a custom harness (`sections/20-loop-engineering/beginner-on-ramp.md`)
- From prompts to context to loops (`sections/20-loop-engineering/from-prompts-to-loops.md`)
- Hill-climbing and its traps (`sections/20-loop-engineering/hill-climbing-traps.md`)
- Loop Engineering (`sections/20-loop-engineering/overview.md`)
- The ratchet (`sections/20-loop-engineering/the-ratchet.md`)

## [0.10.3] - 2026-12-11T10:22:56Z

[Pull request #43](https://github.com/sergeiwallace/ai-harness-engineering/pull/43): Five Evaluations pages get a word list, one block per section and a reordered case study.

### Changed

- `assets/images/24-evaluations/ablation.svg`
- Benchmarks and saturation (`sections/24-evaluations/benchmarks.md`)
- Case study: green checks, broken page (`sections/24-evaluations/case-study-green-checks-broken-page.md`)
- Negative controls and ablations (`sections/24-evaluations/controls-and-ablations.md`)
- Model judges and how to trust them (`sections/24-evaluations/model-judges.md`)
- Repeated runs: pass@k and pass^k (`sections/24-evaluations/repeated-runs.md`)

## [0.10.2] - 2026-12-11T10:09:18Z

[Pull request #42](https://github.com/sergeiwallace/ai-harness-engineering/pull/42): Three tables fit the page at 200 percent zoom, and skim pages link the two newest depth pages.

### Changed

- `assets/images/20-loop-engineering/case-studies.svg`
- Case studies (`sections/20-loop-engineering/case-studies.md`)
- From prompts to context to loops (`sections/20-loop-engineering/from-prompts-to-loops.md`)
- Hill-climbing and its traps (`sections/20-loop-engineering/hill-climbing-traps.md`)
- Loop Engineering (`sections/20-loop-engineering/overview.md`)
- Self-improving systems (`sections/20-loop-engineering/self-improving-systems.md`)
- Graders: deterministic first (`sections/24-evaluations/graders.md`)
- Evaluations (`sections/24-evaluations/overview.md`)

## [0.10.1] - 2026-12-11T09:20:16Z

[Pull request #37](https://github.com/sergeiwallace/ai-harness-engineering/pull/37): Twelve more talk slides carry a diagram or a table.

### Added

- `talk/loop-engineering/slides/screenshots/backup-benchmarks.png`
- `talk/loop-engineering/slides/screenshots/backup-eval-config.png`
- `talk/loop-engineering/slides/screenshots/backup-sources-research.png`
- `talk/loop-engineering/slides/screenshots/backup-sources.png`
- `talk/loop-engineering/slides/screenshots/backup-workflows-vs-agents.png`
- `talk/loop-engineering/slides/screenshots/case-document-generation.png`
- `talk/loop-engineering/slides/screenshots/case-evalratchet.png`
- `talk/loop-engineering/slides/screenshots/case-my-harness.png`
- `talk/loop-engineering/slides/screenshots/case-this-talk.png`
- `talk/loop-engineering/slides/screenshots/chat-to-harness.png`
- `talk/loop-engineering/slides/screenshots/four-loops-example.png`
- `talk/loop-engineering/slides/screenshots/humans-in-every-loop.png`
- `talk/loop-engineering/slides/screenshots/prompt-context-loop.png`
- `talk/loop-engineering/slides/screenshots/start-monday.png`
- `talk/loop-engineering/slides/screenshots/title.png`

### Changed

- `talk/loop-engineering/slides/screenshots/evolutionary-search.png`
- `talk/loop-engineering/slides/screenshots/hill-climbing-traps.png`
- `talk/loop-engineering/slides/screenshots/self-improving-agents.png`
- `talk/loop-engineering/slides/slides.md`

## [0.10.0] - 2026-12-11T09:14:17Z

[Pull request #36](https://github.com/sergeiwallace/ai-harness-engineering/pull/36): Add the self-improving harness page and the green-checks case study.

### Added

- `assets/images/20-loop-engineering/self-improving-harness.svg`
- `assets/images/24-evaluations/case-study/before-step-01.png`
- `assets/images/24-evaluations/case-study/before-step-02.png`
- `assets/images/24-evaluations/case-study/before-steps-1-to-4.png`
- `assets/images/24-evaluations/green-checks-timeline.svg`
- The self-improving harness (`sections/20-loop-engineering/self-improving-harness.md`)
- Case study: green checks, broken page (`sections/24-evaluations/case-study-green-checks-broken-page.md`)

### Changed

- `_data/pages.yml`
- Self-improving harness research (`sections/17-building-a-harness/self-improving-harnesses.md`)
- Graders: deterministic first (`sections/24-evaluations/graders.md`)
- Evaluations (`sections/24-evaluations/overview.md`)

## [0.9.5] - 2026-12-11T08:57:41Z

[Pull request #35](https://github.com/sergeiwallace/ai-harness-engineering/pull/35): Record five page versions and the first slide batch.

### Changed

- Anatomy of an eval-driven loop (`sections/20-loop-engineering/anatomy-of-an-eval-loop.md`)
- The ratchet (`sections/20-loop-engineering/the-ratchet.md`)

## [0.9.4] - 2026-12-11T08:51:27Z

[Pull request #33](https://github.com/sergeiwallace/ai-harness-engineering/pull/33): Fill the talk deck's thin slides with diagrams, tables and stepwise notes.

### Added

- `talk/loop-engineering/slides/screenshots/evolutionary-search.png`
- `talk/loop-engineering/slides/screenshots/graders-deterministic-first.png`
- `talk/loop-engineering/slides/screenshots/hill-climbing-traps.png`
- `talk/loop-engineering/slides/screenshots/long-running-autonomy.png`
- `talk/loop-engineering/slides/screenshots/manual-loop.png`
- `talk/loop-engineering/slides/screenshots/model-judges.png`
- `talk/loop-engineering/slides/screenshots/negative-controls-and-ablations.png`
- `talk/loop-engineering/slides/screenshots/pass-at-k.png`
- `talk/loop-engineering/slides/screenshots/self-improving-agents.png`
- `talk/loop-engineering/slides/screenshots/the-ratchet.png`
- `talk/loop-engineering/slides/screenshots/what-a-harness-is.png`
- `talk/loop-engineering/slides/screenshots/who-this-is-for.png`

### Changed

- `talk/loop-engineering/slides/slides.md`

## [0.9.3] - 2026-12-11T08:45:51Z

[Pull request #29](https://github.com/sergeiwallace/ai-harness-engineering/pull/29): Rework five Loop Engineering pages as scrolling decks.

### Added

- `assets/images/20-loop-engineering/failure-groups.svg`
- `assets/images/20-loop-engineering/harness-cost.svg`
- `assets/images/20-loop-engineering/improvement-cost.svg`
- `assets/images/20-loop-engineering/lower-peak.svg`
- `assets/images/20-loop-engineering/reward-hacking-rates.svg`
- `assets/images/20-loop-engineering/setup-gains.svg`
- `assets/images/20-loop-engineering/tax-agent-gain.svg`
- `assets/images/20-loop-engineering/what-the-loop-edits.svg`

### Changed

- `_data/loop_talk.yml`
- Case studies (`sections/20-loop-engineering/case-studies.md`)
- Hill-climbing and its traps (`sections/20-loop-engineering/hill-climbing-traps.md`)
- Long-running autonomy with a person in the loop (`sections/20-loop-engineering/long-running-autonomy.md`)
- Self-improving systems (`sections/20-loop-engineering/self-improving-systems.md`)
- How to start on Monday (`sections/20-loop-engineering/start-monday.md`)

## [0.9.2] - 2026-12-11T08:14:00Z

[Pull request #23](https://github.com/sergeiwallace/ai-harness-engineering/pull/23): Rework five talk pages as scrolling decks.

### Added

- `assets/images/20-loop-engineering/inner-outer-loops.svg`
- `assets/images/20-loop-engineering/manual-loop.svg`
- `assets/images/20-loop-engineering/ratchet-rounds.svg`

### Changed

- `_data/loop_talk.yml`
- Anatomy of an eval-driven loop (`sections/20-loop-engineering/anatomy-of-an-eval-loop.md`)
- Start here: loops without a custom harness (`sections/20-loop-engineering/beginner-on-ramp.md`)
- From prompts to context to loops (`sections/20-loop-engineering/from-prompts-to-loops.md`)
- Loop Engineering (`sections/20-loop-engineering/overview.md`)
- The ratchet (`sections/20-loop-engineering/the-ratchet.md`)

## [0.9.1] - 2026-12-11T07:58:01Z

[Pull request #22](https://github.com/sergeiwallace/ai-harness-engineering/pull/22): Rework the six Evaluations pages as scrolling decks.

### Added

- `assets/images/24-evaluations/ablation.svg`
- `assets/images/24-evaluations/agreement-trap.svg`
- `assets/images/24-evaluations/benchmark-life.svg`
- `assets/images/24-evaluations/climb-held-out.svg`
- `assets/images/24-evaluations/eval-run.svg`
- `assets/images/24-evaluations/files-vs-screen.svg`
- `assets/images/24-evaluations/five-runs.svg`
- `assets/images/24-evaluations/grader-funnel.svg`

### Changed

- `_data/loop_talk.yml`
- Benchmarks and saturation (`sections/24-evaluations/benchmarks.md`)
- Negative controls and ablations (`sections/24-evaluations/controls-and-ablations.md`)
- Graders: deterministic first (`sections/24-evaluations/graders.md`)
- Model judges and how to trust them (`sections/24-evaluations/model-judges.md`)
- Evaluations (`sections/24-evaluations/overview.md`)
- Repeated runs: pass@k and pass^k (`sections/24-evaluations/repeated-runs.md`)

## [0.9.0] - 2026-12-11T07:51:11Z

[Pull request #26](https://github.com/sergeiwallace/ai-harness-engineering/pull/26): Move the loop visualization into an appendix.

### Added

- Appendix: work in progress (`sections/99-appendix/index.md`)

### Changed

- `_data/loop_slides.yml`
- `_data/loop_talk.yml`
- `_data/pages.yml`
- Loop visualization (`loop-visualization/index.md`)
- Introduction (`sections/00-landing-page/index.md`)
- Anatomy of an eval-driven loop (`sections/20-loop-engineering/anatomy-of-an-eval-loop.md`)
- Case studies (`sections/20-loop-engineering/case-studies.md`)
- Loop Engineering (`sections/20-loop-engineering/overview.md`)
- Self-Improving AI Loops: Hill-Climbing with Evals (`talk/loop-engineering/index.md`)
- Presenter run sheet (`talk/loop-engineering/run-sheet.md`)
- `talk/loop-engineering/slides/slides.md`

## [0.8.0] - 2026-12-11T06:29:55Z

[Pull request #17](https://github.com/sergeiwallace/ai-harness-engineering/pull/17): Present the talk from the site, run sheet, 42-minute timing.

### Added

- `_data/loop_talk.yml`
- `_includes/talk_stop.html`
- `assets/images/talk-fallback/demo-round-1-ratchet.png`
- `assets/images/talk-fallback/demo-round-2-ratchet.png`
- `assets/images/talk-fallback/demo-stop.png`
- Presenter run sheet (`talk/loop-engineering/run-sheet.md`)

### Changed

- `_data/pages.yml`
- `_includes/head_custom.html`
- `_includes/page_nav.html`
- Introduction (`sections/00-landing-page/index.md`)
- Self-Improving AI Loops: Hill-Climbing with Evals (`talk/loop-engineering/index.md`)
- `talk/loop-engineering/slides/deck.css`
- `talk/loop-engineering/slides/index.html`
- `talk/loop-engineering/slides/slides.md`

## [0.7.0] - 2026-12-11T06:09:12Z

[Pull request #16](https://github.com/sergeiwallace/ai-harness-engineering/pull/16): Split Evaluations out, add diagrams, fix deck layout.

### Added

- `assets/images/20-loop-engineering/agent-loop.svg`
- `assets/images/20-loop-engineering/case-studies.svg`
- `assets/images/20-loop-engineering/goodhart-curves.svg`
- `assets/images/20-loop-engineering/hill-climb.svg`
- `assets/images/20-loop-engineering/long-runs.svg`
- `assets/images/20-loop-engineering/prompt-context-loop.svg`
- `assets/images/20-loop-engineering/ratchet.svg`
- `assets/images/20-loop-engineering/self-improving.svg`
- `assets/images/20-loop-engineering/start-monday.svg`
- `assets/images/24-evaluations/case-set.svg`
- `assets/images/24-evaluations/grader-ladder.svg`
- `assets/images/24-evaluations/judge-calibration.svg`
- `assets/images/24-evaluations/negative-control.svg`
- `assets/images/24-evaluations/pass-at-k.svg`
- How to start on Monday (`sections/20-loop-engineering/start-monday.md`)
- The ratchet (`sections/20-loop-engineering/the-ratchet.md`)
- Benchmarks and saturation (`sections/24-evaluations/benchmarks.md`)
- Negative controls and ablations (`sections/24-evaluations/controls-and-ablations.md`)
- Graders: deterministic first (`sections/24-evaluations/graders.md`)
- Model judges and how to trust them (`sections/24-evaluations/model-judges.md`)
- Evaluations (`sections/24-evaluations/overview.md`)
- Repeated runs: pass@k and pass^k (`sections/24-evaluations/repeated-runs.md`)

### Changed

- `_data/loop_slides.yml`
- `_data/pages.yml`
- Goals and loops (`sections/10-orchestration/goals-and-loops.md`)
- Logging, observability and evaluation (`sections/16-logging-and-evaluation/overview.md`)
- Anatomy of an eval-driven loop (`sections/20-loop-engineering/anatomy-of-an-eval-loop.md`)
- Start here: loops without a custom harness (`sections/20-loop-engineering/beginner-on-ramp.md`)
- Case studies (`sections/20-loop-engineering/case-studies.md`)
- From prompts to context to loops (`sections/20-loop-engineering/from-prompts-to-loops.md`)
- Hill-climbing and its traps (`sections/20-loop-engineering/hill-climbing-traps.md`)
- Long-running autonomy with a person in the loop (`sections/20-loop-engineering/long-running-autonomy.md`)
- Loop Engineering (`sections/20-loop-engineering/overview.md`)
- Self-improving systems (`sections/20-loop-engineering/self-improving-systems.md`)
- Agent management science (`sections/21-agent-management-science/overview.md`)
- `talk/loop-engineering/slides/deck.css`
- `talk/loop-engineering/slides/index.html`
- `talk/loop-engineering/slides/slides.md`

### Removed

- Graders and judges (`sections/20-loop-engineering/graders-and-judges.md`)

## [0.6.0] - 2026-12-10T20:22:30Z

[Pull request #15](https://github.com/sergeiwallace/ai-harness-engineering/pull/15): Retitle the loop talk to "Self-Improving AI Loops: Hill-Climbing with Evals".

### Changed

- `_data/loop_slides.yml`
- `_data/pages.yml`
- Self-Improving AI Loops: Hill-Climbing with Evals (`talk/loop-engineering/index.md`)
- `talk/loop-engineering/slides/index.html`
- `talk/loop-engineering/slides/slides.md`

## [0.5.3] - 2026-12-09T16:14:28Z

[Pull request #11](https://github.com/sergeiwallace/ai-harness-engineering/pull/11): Split the longest prose sentences.

### Changed

- Harness context files (`sections/02-what-is-a-harness/context-files.md`)
- Harness hooks (`sections/02-what-is-a-harness/hooks.md`)
- What is a harness? (`sections/02-what-is-a-harness/overview.md`)
- Harness skills (`sections/02-what-is-a-harness/skills.md`)
- Claude Code and Codex compared (`sections/03-claude-code-and-codex/claude-code-and-codex-compared.md`)
- Configuration and permissions (`sections/03-claude-code-and-codex/configuration-and-permissions.md`)
- Plugins, marketplaces and mods (`sections/05-skills-and-plugins/plugins-and-mods.md`)
- Injected prompts (`sections/07-templates-and-stubs/injected-prompts.md`)
- Testing at the real entry point (`sections/12-testing/entry-point-testing.md`)
- Alignment with the original request (`sections/14-human-gates/alignment-and-drift.md`)
- Decision authority and escalation (`sections/14-human-gates/decision-authority.md`)
- Building your own harness (`sections/17-building-a-harness/overview.md`)
- Taste and spiky capabilities (`sections/18-trends/taste-and-spiky-capabilities.md`)
- Chat, Projects, Cowork, Code and mobile (`sections/19-chat-and-desktop-clients/tabs-and-surfaces.md`)

## [0.5.2] - 2026-12-09T14:29:27Z

[Pull request #10](https://github.com/sergeiwallace/ai-harness-engineering/pull/10): Harden the site case set and admit the reviewed cases.

### Changed

- Complexity creep and pruning (`sections/17-building-a-harness/complexity-creep.md`)

## [0.5.1] - 2026-12-09T14:06:53Z

[Pull request #9](https://github.com/sergeiwallace/ai-harness-engineering/pull/9): Rebuild the loop talk around a live demo and apply the teaching review.

### Added

- `assets/images/21-agent-management-science/automation-levels.svg`
- `loop-visualization/app/assets/index-DCE45M8Y.js`

### Changed

- `_data/loop_slides.yml`
- `loop-visualization/app/index.html`
- Loop visualization (`loop-visualization/index.md`)
- Anatomy of an eval-driven loop (`sections/20-loop-engineering/anatomy-of-an-eval-loop.md`)
- Start here: loops without a custom harness (`sections/20-loop-engineering/beginner-on-ramp.md`)
- Case studies (`sections/20-loop-engineering/case-studies.md`)
- From prompts to context to loops (`sections/20-loop-engineering/from-prompts-to-loops.md`)
- Graders and judges (`sections/20-loop-engineering/graders-and-judges.md`)
- Hill-climbing and its traps (`sections/20-loop-engineering/hill-climbing-traps.md`)
- Long-running autonomy with a person in the loop (`sections/20-loop-engineering/long-running-autonomy.md`)
- Loop engineering and eval-driven loops (`sections/20-loop-engineering/overview.md`)
- Self-improving systems (`sections/20-loop-engineering/self-improving-systems.md`)
- Delegation and briefs (`sections/21-agent-management-science/delegation-and-briefs.md`)
- Flow and throughput (`sections/21-agent-management-science/flow-and-throughput.md`)
- Splitting work between people and agents (`sections/21-agent-management-science/human-agent-teams.md`)
- Agent management science (`sections/21-agent-management-science/overview.md`)
- Span of control and coordinator structures (`sections/21-agent-management-science/span-of-control.md`)
- Verification, trust and incentives (`sections/21-agent-management-science/verification-and-trust.md`)
- CI for agent-written code (`sections/22-shipping-with-agents/ci-for-agent-code.md`)
- Isolation and cleanup (`sections/22-shipping-with-agents/isolation-and-cleanup.md`)
- Merging at agent speed (`sections/22-shipping-with-agents/merging-at-agent-speed.md`)
- Tasks, claims and handoffs (`sections/22-shipping-with-agents/tasks-claims-and-handoffs.md`)
- Testing at agent speed (`sections/22-shipping-with-agents/testing-at-agent-speed.md`)
- Adopt before you build (`sections/23-harness-subsystems-as-packages/adopt-before-build.md`)
- Keeping private details out (`sections/23-harness-subsystems-as-packages/private-detail-gate.md`)
- Public packages, private config (`sections/23-harness-subsystems-as-packages/public-packages-private-config.md`)
- The packages (`sections/23-harness-subsystems-as-packages/the-packages.md`)
- Loop engineering talk (`talk/loop-engineering/index.md`)
- `talk/loop-engineering/slides/slides.md`

### Removed

- `loop-visualization/app/assets/index-DJ5T-stW.js`

## [0.5.0] - 2026-12-09T13:19:21Z

[Pull request #7](https://github.com/sergeiwallace/ai-harness-engineering/pull/7): Sections on shipping with agents and harness subsystems.

### Added

- `assets/images/22-shipping-with-agents/delivery-path.svg`
- `assets/images/23-harness-subsystems-as-packages/public-package-private-config.svg`
- CI for agent-written code (`sections/22-shipping-with-agents/ci-for-agent-code.md`)
- Isolation and cleanup (`sections/22-shipping-with-agents/isolation-and-cleanup.md`)
- Merging at agent speed (`sections/22-shipping-with-agents/merging-at-agent-speed.md`)
- Shipping with agents (`sections/22-shipping-with-agents/overview.md`)
- Review after it is live (`sections/22-shipping-with-agents/review-after-live.md`)
- Tasks, claims and handoffs (`sections/22-shipping-with-agents/tasks-claims-and-handoffs.md`)
- Testing at agent speed (`sections/22-shipping-with-agents/testing-at-agent-speed.md`)
- Adopt before you build (`sections/23-harness-subsystems-as-packages/adopt-before-build.md`)
- Harness subsystems as packages (`sections/23-harness-subsystems-as-packages/overview.md`)
- Keeping private details out (`sections/23-harness-subsystems-as-packages/private-detail-gate.md`)
- Public packages, private config (`sections/23-harness-subsystems-as-packages/public-packages-private-config.md`)
- The packages (`sections/23-harness-subsystems-as-packages/the-packages.md`)

### Changed

- `_data/pages.yml`
- Loop visualization (`loop-visualization/index.md`)
- Coordinating several sessions (`sections/09-session-coordination/overview.md`)
- Owning shared actions (`sections/09-session-coordination/shared-action-ownership.md`)
- Testing agent-written code (`sections/12-testing/overview.md`)
- Merge queue (`sections/13-code-review/merge-queue.md`)
- Code review (`sections/13-code-review/overview.md`)
- Building your own harness (`sections/17-building-a-harness/overview.md`)
- Anatomy of an eval-driven loop (`sections/20-loop-engineering/anatomy-of-an-eval-loop.md`)
- Loop engineering and eval-driven loops (`sections/20-loop-engineering/overview.md`)
- `talk/loop-engineering/slides/slides.md`

## [0.4.1] - 2026-12-09T13:00:24Z

[Pull request #6](https://github.com/sergeiwallace/ai-harness-engineering/pull/6): Second version of the loop material, verified citations and deck navigation.

### Added

- `_data/loop_slides.yml`

### Changed

- `_includes/page_nav.html`
- `assets/images/20-loop-engineering/eval-loop-anatomy.svg`
- `assets/images/21-agent-management-science/flow-bottleneck.svg`
- Anatomy of an eval-driven loop (`sections/20-loop-engineering/anatomy-of-an-eval-loop.md`)
- Start here: loops without a custom harness (`sections/20-loop-engineering/beginner-on-ramp.md`)
- Case studies (`sections/20-loop-engineering/case-studies.md`)
- From prompts to context to loops (`sections/20-loop-engineering/from-prompts-to-loops.md`)
- Graders and judges (`sections/20-loop-engineering/graders-and-judges.md`)
- Hill-climbing and its traps (`sections/20-loop-engineering/hill-climbing-traps.md`)
- Long-running autonomy with a person in the loop (`sections/20-loop-engineering/long-running-autonomy.md`)
- Loop engineering and eval-driven loops (`sections/20-loop-engineering/overview.md`)
- Self-improving systems (`sections/20-loop-engineering/self-improving-systems.md`)
- Delegation and briefs (`sections/21-agent-management-science/delegation-and-briefs.md`)
- Flow and throughput (`sections/21-agent-management-science/flow-and-throughput.md`)
- Splitting work between people and agents (`sections/21-agent-management-science/human-agent-teams.md`)
- Agent management science (`sections/21-agent-management-science/overview.md`)
- Span of control and coordinator structures (`sections/21-agent-management-science/span-of-control.md`)
- Verification, trust and incentives (`sections/21-agent-management-science/verification-and-trust.md`)
- Loop engineering talk (`talk/loop-engineering/index.md`)
- `talk/loop-engineering/slides/slides.md`

## [0.4.0] - 2026-12-09T12:42:58Z

[Pull request #5](https://github.com/sergeiwallace/ai-harness-engineering/pull/5): Interactive loop visualization and the engine upgrade path.

### Added

- `loop-visualization/app/THIRD-PARTY-NOTICES.txt`
- `loop-visualization/app/assets/index-CqMO-llb.css`
- `loop-visualization/app/assets/index-DJ5T-stW.js`
- `loop-visualization/app/index.html`
- Loop visualization (`loop-visualization/index.md`)

### Changed

- `_config.yml`

## [0.3.1] - 2026-12-09T12:19:38Z

[Pull request #4](https://github.com/sergeiwallace/ai-harness-engineering/pull/4): Site quality loop on evalratchet.

### Changed

- `_config.yml`

## [0.3.0] - 2026-12-09T11:31:45Z

[Pull request #3](https://github.com/sergeiwallace/ai-harness-engineering/pull/3): Loop engineering deck and wiki sections, first version.

### Added

- `assets/images/20-loop-engineering/eval-loop-anatomy.svg`
- `assets/images/20-loop-engineering/four-loops.svg`
- `assets/images/21-agent-management-science/coordinator-workers.svg`
- `assets/images/21-agent-management-science/flow-bottleneck.svg`
- `assets/images/21-agent-management-science/problems-and-concepts.svg`
- Anatomy of an eval-driven loop (`sections/20-loop-engineering/anatomy-of-an-eval-loop.md`)
- Start here: loops without a custom harness (`sections/20-loop-engineering/beginner-on-ramp.md`)
- Case studies (`sections/20-loop-engineering/case-studies.md`)
- From prompts to context to loops (`sections/20-loop-engineering/from-prompts-to-loops.md`)
- Graders and judges (`sections/20-loop-engineering/graders-and-judges.md`)
- Hill-climbing and its traps (`sections/20-loop-engineering/hill-climbing-traps.md`)
- Long-running autonomy with a person in the loop (`sections/20-loop-engineering/long-running-autonomy.md`)
- Loop engineering and eval-driven loops (`sections/20-loop-engineering/overview.md`)
- Self-improving systems (`sections/20-loop-engineering/self-improving-systems.md`)
- Delegation and briefs (`sections/21-agent-management-science/delegation-and-briefs.md`)
- Flow and throughput (`sections/21-agent-management-science/flow-and-throughput.md`)
- Splitting work between people and agents (`sections/21-agent-management-science/human-agent-teams.md`)
- Agent management science (`sections/21-agent-management-science/overview.md`)
- Span of control and coordinator structures (`sections/21-agent-management-science/span-of-control.md`)
- Verification, trust and incentives (`sections/21-agent-management-science/verification-and-trust.md`)
- Loop engineering talk (`talk/loop-engineering/index.md`)
- `talk/loop-engineering/slides/THIRD-PARTY-NOTICES.txt`
- `talk/loop-engineering/slides/deck.css`
- `talk/loop-engineering/slides/index.html`
- `talk/loop-engineering/slides/slides.md`
- `talk/loop-engineering/slides/vendor/reveal/LICENSE`
- `talk/loop-engineering/slides/vendor/reveal/dist/plugin/markdown.js`
- `talk/loop-engineering/slides/vendor/reveal/dist/plugin/notes.js`
- `talk/loop-engineering/slides/vendor/reveal/dist/reset.css`
- `talk/loop-engineering/slides/vendor/reveal/dist/reveal.css`
- `talk/loop-engineering/slides/vendor/reveal/dist/reveal.js`
- `talk/loop-engineering/slides/vendor/reveal/dist/theme/white.css`

### Changed

- `_data/pages.yml`
- What is a harness? (`sections/02-what-is-a-harness/overview.md`)
- Goals and loops (`sections/10-orchestration/goals-and-loops.md`)
- Logging, observability and evaluation (`sections/16-logging-and-evaluation/overview.md`)

## [0.2.0] - 2026-12-09T06:53:01Z

[Pull request #1](https://github.com/sergeiwallace/ai-harness-engineering/pull/1): Land the vendor re-check and site additions pass.

### Added

- `assets/images/07-templates-and-stubs/self-healing-injection.svg`
- `assets/images/08-delegation/machine-budget.svg`
- `assets/images/09-session-coordination/event-wake.svg`
- `assets/images/09-session-coordination/no-manual-go.svg`
- `assets/images/10-orchestration/backlog-pickup.svg`
- `assets/images/11-context-window/one-task-record.svg`
- `assets/images/12-testing/selective-tests.svg`
- `assets/images/13-code-review/merge-queue.svg`
- `assets/images/14-human-gates/build-first.svg`
- `assets/images/14-human-gates/impact-order.svg`
- `assets/images/14-human-gates/sign-in-renewal.svg`
- `assets/images/16-logging-and-evaluation/event-log-alerts.svg`
- Merge queue (`sections/13-code-review/merge-queue.md`)

### Changed

- `_data/pages.yml`
- Background work and headless runs (`sections/03-claude-code-and-codex/background-work-and-headless-runs.md`)
- Claude Code and Codex compared (`sections/03-claude-code-and-codex/claude-code-and-codex-compared.md`)
- Configuration and permissions (`sections/03-claude-code-and-codex/configuration-and-permissions.md`)
- Goal and loop commands (`sections/03-claude-code-and-codex/goal-and-loop.md`)
- Native commands (`sections/03-claude-code-and-codex/native-commands.md`)
- Claude Code and Codex basics (`sections/03-claude-code-and-codex/overview.md`)
- Invocation and chaining (`sections/05-skills-and-plugins/invocation-and-chaining.md`)
- Mods and function hooks (`sections/05-skills-and-plugins/mods-and-function-hooks.md`)
- Skills, commands and plugins (`sections/05-skills-and-plugins/overview.md`)
- Plugins, marketplaces and mods (`sections/05-skills-and-plugins/plugins-and-mods.md`)
- Skill anatomy and loading (`sections/05-skills-and-plugins/skill-anatomy.md`)
- Writing skill descriptions (`sections/05-skills-and-plugins/skill-descriptions.md`)
- Hooks (`sections/06-hooks-scripts-and-linters/hooks.md`)
- Hooks, scripts and linters (`sections/06-hooks-scripts-and-linters/overview.md`)
- Injected prompts (`sections/07-templates-and-stubs/injected-prompts.md`)
- Nesting and concurrency (`sections/08-delegation/nesting-and-concurrency.md`)
- Message channels and fallbacks (`sections/09-session-coordination/message-channels.md`)
- Owning shared actions (`sections/09-session-coordination/shared-action-ownership.md`)
- Goals and loops (`sections/10-orchestration/goals-and-loops.md`)
- Orchestration and workflows (`sections/10-orchestration/overview.md`)
- Compaction and saving state (`sections/11-context-window/compaction.md`)
- A context supervisor (`sections/11-context-window/context-supervisor.md`)
- Testing at the real entry point (`sections/12-testing/entry-point-testing.md`)
- Testing agent-written code (`sections/12-testing/overview.md`)
- Code review (`sections/13-code-review/overview.md`)
- Decision authority and escalation (`sections/14-human-gates/decision-authority.md`)
- Held decisions and the review queue (`sections/14-human-gates/held-decisions.md`)
- Human gates, decisions and alignment (`sections/14-human-gates/overview.md`)
- Logging and observability (`sections/16-logging-and-evaluation/logging-and-observability.md`)
- Building a task set (`sections/18-trends/building-a-task-set.md`)
- Moving a harness between tools (`sections/18-trends/harness-portability.md`)
- Trends and model changes (`sections/18-trends/overview.md`)
- Re-testing after a model change (`sections/18-trends/retesting-after-a-model-change.md`)
- Harness habits in a chat app (`sections/19-chat-and-desktop-clients/harness-habits-in-a-chat-app.md`)
- MCP Apps: interactive UI in chat clients (`sections/19-chat-and-desktop-clients/mcp-apps.md`)
- Desktop, Web & Mobile Apps (`sections/19-chat-and-desktop-clients/overview.md`)
- Chat, Projects, Cowork, Code and mobile (`sections/19-chat-and-desktop-clients/tabs-and-surfaces.md`)

## [0.1.0] - 2026-11-21T12:48:03Z

Every page published before the first pull request.
