# Research brief: grading slides, web visualizations and teaching prose

Output: refine `docs/research/grading-teaching-artifacts.md` in this repository (a draft is
already there). Commit on your own branch and report the branch.

## Question

How can an automated loop check the quality of three kinds of teaching material, and which
checks are safe to let block a change? The material is a slide deck for a talk, an animated
web visualization that steps through an agent loop with captions, and wiki pages written to teach
like documentation or a textbook. The site's quality loop (decision record 0007) runs cases on
the eval-ratchet engine with deterministic graders first and model judges advisory.

## Cover

1. Published rubrics and benchmarks for slide quality (for example PPTAgent's PPTEval) and for
   explanatory writing, and what they measure.
2. Instructional design evidence a grader could encode: multimedia learning principles,
   worked examples, cognitive load, and which of them can be checked by a script.
3. Model judges for teaching quality: pairwise versus single grading, position and verbosity
   bias, rubric design, calibration against human grades and how many human labels that needs.
4. Checks for interactive visualizations: page load and console errors, step and caption
   consistency, keyboard control, reduced motion, accessibility (axe-core), visual regression.
5. Open-source tools to adopt (Vale, lychee, markdownlint, html-proofer, Playwright, axe-core,
   Lighthouse and others): licence, popularity, maintenance, and how each would run as a
   command-runner case.
6. A recommended suite list for the site: suite, cases, grader type, blocking or advisory, and
   why.

## Rules

- Cite every claim with title, author or organization, year and URL; verify each by opening it.
  Never invent a source. Quote at most a short phrase.
- Keep the draft's structure where it holds, and replace every "pending" mark with a verified
  citation or remove the claim.
- This repository is public: no host names, private paths, tracking ids, company, client or
  colleague names. Plain prose, no em dashes.
