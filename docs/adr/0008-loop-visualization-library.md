# 0008. Loop visualization library

Governs `viz/loop/`, the source of the animated loop visualization, and its static build in
`loop-visualization/app/`.

## Decision

The visualization is a plain Vite page with no UI framework. It draws the loop diagram as inline
SVG and animates the change between steps with the vanilla `animate()` function from
[Motion](https://motion.dev) (the `motion` package, MIT). Motion's React peers are optional, so
the page does not load React.

The page runs a real loop on a toy problem in the browser, so nothing on screen is typed in.
`viz/loop/src/problem.js` holds the labelled cases, the agent's proposed rules (a scripted stand-in
for a model) and the scoring function. `viz/loop/src/loop.js` runs the loop: it scores each rule on
the development and held-out cases, runs a negative control, applies the ratchet, spends the
budget and checks the stop rule, and writes every step, its caption included, from the computed
results. `viz/loop/src/graph.js` lays the diagram out on a two-row grid, so every arrow is
horizontal or vertical, and draws each arrowhead as a polygon of one fixed size in the diagram's
own units rather than as an SVG marker, whose size follows the stroke. Each step moves the highlight
along one drawn arrow.

A step is the unit of the page. Moving to a step sets the active node, the rule, the case
results, the rounds log and the budget from that step's state, then Motion tweens the visible
change. With `prefers-reduced-motion: reduce` the page sets the end state at once and starts no
tween, so every step stays readable without motion.

The evidence below was read on 2026-12-09 with
`npm view <package> version time.modified license repository.url` and
`npm view <package> dist.unpackedSize`. GitHub star counts were not measured, because web
pages and the GitHub API were out of reach from the build host; the last-publish date stands in
for maintenance.

| Package | Version | Last publish | Licence | Unpacked size |
|---|---|---|---|---|
| motion | 15.0.2 | 2026-12-08 | MIT | 1.1 MB |
| d3-transition (with d3 7.9.2) | 3.0.2 | 2026-11-03 | ISC | 77 KB |
| animejs | 5.0.1 | 2026-12-08 | MIT | 2.5 MB |
| gsap | 3.15.1 | 2026-11-30 | GSAP Standard "no charge" licence | 6.3 MB |
| @xyflow/react (React Flow) | 13.0.3 | 2026-11-23 | MIT | 1.3 MB |
| @motion-canvas/core | 3.17.2 | 2025-02-16 | MIT | 0.9 MB |
| remotion | 4.0.549 | 2026-12-07 | Remotion licence (see its LICENSE.md) | 2.2 MB |
| @theatre/core | 0.7.2 | 2024-05-19 | Apache-2.0 | 0.9 MB |
| scrollama | 3.2.0 | 2022-10-14 | MIT | 0.4 MB |
| mermaid | 12.4.1 | 2026-12-04 | MIT | 131 MB |

## Why

The page needs a step timeline with captions, keyboard control, a reduced-motion path and a
static build that GitHub Pages can serve from a subfolder. Motion meets each need. It is under
an OSI licence and was published the day before this record. Its `animate()` function tweens SVG
attributes and CSS values from plain JavaScript, and a Vite build of it is a few static files with
relative paths. Motion only moves things, so the loop, the controls and the accessibility stay in our own
small modules, and the end-to-end cases in ADR 0007 drive the built page itself.

The two runners-up were close. D3 with d3-transition is the lightest option and is ISC
licensed, but its selection and data-join model is more than a fixed diagram needs. anime.js 5
is MIT and has a timeline type of its own, but its package is twice the size of Motion's for the
same tweens here.

## Rejected

- GSAP, because its licence is the vendor's own "no charge" licence rather than an OSI licence,
  which a public MIT-licensed repository should not bundle.
- Remotion, because its licence requires a paid company licence for some organisations, and
  it renders video rather than an interactive page.
- Motion Canvas, because it renders to a canvas, which a screen reader cannot read, and its last
  publish was in February 2025.
- Theatre.js, because its last publish was in May 2024 and its strength is a visual keyframe
  editor this page does not need.
- Scrollama, because it drives steps from page scrolling, while a live talk needs play, pause and
  keyboard stepping. Its last publish was in 2022.
- React Flow, because it is a node-graph editor that brings React, while the loop diagram has
  eight fixed nodes.
- Mermaid, because it draws static diagrams from text and has no step animation, and its
  package is far larger than the page.
