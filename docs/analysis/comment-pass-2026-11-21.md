# Comment pass, 2026-11-21

This is the evidence for the first comment-deletion pass on this repository, run with the
`delete-comment` skill against `docs/procedures/comment-ratchet.md`. Line numbers are at
the commit the pass started from, 157b907.

## Result

The ratchet counts YAML here. HTML, CSS, Liquid and SVG comments are outside what it
lexes, so the four HTML includes were categorised by hand under the same rules.

| Measure | Before | After |
|---|---|---|
| `comment_ratchet.py --list` | `total: 26 comments in 3 files; 26 comment-only lines` | `total: 0 comments in 0 files; 0 comment-only lines` |
| Comment lines deleted, YAML | | 27 |
| Comment lines deleted, includes | | 28 |

The pass deleted 55 comment-only lines and shortened two code lines: the funding line in
`.github/FUNDING.yml` and the `<script>` line in `_includes/head_custom.html`.

## Comments by kind

| path:line | Kind | Action | Reason |
|---|---|---|---|
| `.github/FUNDING.yml:1` | Tautology | Deleted | GitHub's template header |
| `.github/FUNDING.yml:3` (after the marker) | Tautology | Deleted the text after `public-hygiene: allow` | GitHub's template placeholder text |
| `.github/FUNDING.yml:4-15` | Stale | Deleted | Twelve commented-out platforms the repository does not use |
| `_data/pages.yml:1-2` | Decision record | Moved to `docs/adr/0001-page-reading-order.md` | Meaning of `level`, which the data does not show |
| `_data/slides.yml:1-11` | Decision record | Moved to `docs/adr/0002-talk-slide-mapping.md` | Keep the deck list in step with the deck by hand |
| `_includes/head_custom.html:6` | Tautology | Deleted | Restates the rule below it |
| `_includes/head_custom.html:8-9` | Tautology | Deleted | Restates `max-width: 100%; height: auto` |
| `_includes/head_custom.html:15-17` | Decision record | Moved to `docs/adr/0004-sidebar-header-height.md` | The theme's fixed header height is not visible here |
| `_includes/head_custom.html:22` | Tautology | Deleted | Restates the `.page-meta` rule |
| `_includes/head_custom.html:25` | Excuse | Deleted | Patch label `tables-fit v2` |
| `_includes/head_custom.html:33` | Excuse | Deleted | Patch label `site-qa v1` |
| `_includes/head_custom.html:46` | Excuse | Deleted | Patch label `tables-fit v3` |
| `_includes/head_custom.html:52` | Excuse | Deleted | Patch label `site-qa v2` |
| `_includes/head_custom.html:63-66` | Decision record | Moved to `docs/adr/0005-phone-and-tablet-layout.md` | The theme's 14px root font under 500px |
| `_includes/head_custom.html:78` | Decision record, low confidence | Moved to `docs/adr/0006-table-fit-order.md` | Half label, half summary; kept as the more reversible choice |
| `_includes/page_meta.html:1-6` | Decision record | Moved to `docs/adr/0003-page-metadata-line.md` | Front matter keys and the dependency on `page_nav.html`. Its "first call only" clause was stale and is corrected in the record |
| `_includes/page_nav.html:1-7` | Decision record | Moved to `docs/adr/0002-talk-slide-mapping.md` | Slide resolution order |

Totals: 5 tautology, 1 stale, 4 excuses, and 7 decision records in 6 files under
`docs/adr/`.

## The excuse

The four patch labels cover one hack. `_includes/head_custom.html` stacks later rule sets
over earlier ones with `!important` instead of keeping one rule set. For example `td code`
is set to `white-space: normal` at line 29, to `overflow-wrap: anywhere !important` at
line 35, then to `white-space: nowrap !important` at line 48. The `min-width: 1600px`
media block is written twice, at lines 41-44 and 59-62. The CSS was not changed in this
pass.

## Kept on purpose

- `public-hygiene: allow` in `.github/FUNDING.yml` is a guard marker that allows the
  username on that line. It is listed in `comment-directives.txt`, so the ratchet does not count it.
- Files listed in `comment-skip.local.txt` are generated: the Vite build of the talk deck
  under `talk/slides/`, and the 82 SVG diagrams the archify tool wrote. One hand-added
  comment sits inside a generated diagram,
  `assets/images/diagrams/01-agentic-ai-fundamentals/agent-loop-map-surfaces.svg:887`
  (`<!-- Surfaces the agent can act on (added) -->`). It was left in place.
- HTML comments in Markdown pages are prose, not code, and were not part of this pass.
