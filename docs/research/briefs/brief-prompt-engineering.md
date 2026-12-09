# Research brief: prompt engineering for agent task briefs in an improvement loop

Output: `docs/research/brief-prompt-engineering.md` in this repository. Commit on your own branch
and report the branch.

## Question

When a coordinating agent writes task briefs for worker agents that build and improve a teaching
site, deck and visualization over many rounds, what makes a brief produce better work, and how
can the loop itself improve the briefs? The answer feeds both the site's content on loop
engineering and the briefs used to build it.

## Cover

1. Current guidance from frontier labs and practitioners on prompts for agentic coding and
   writing models: objective, context, output contract, scope, definition of done, examples.
2. Evidence on what moves quality: carrying the requester's exact words, explicit success
   criteria, worked examples, asking for evidence-bearing returns, length caps, effort settings.
3. Failure modes: over-long briefs, contradictory instructions, escape hatches a worker uses to
   drop a requirement, paraphrase drift across delegation levels.
4. Automatic prompt improvement: DSPy, GEPA, TextGrad, OPRO and similar; what each optimizes,
   what it needs (a metric, a dataset), and whether it fits briefs graded by a quality loop.
5. How to run brief variants as an experiment: paired comparisons, enough trials, avoiding
   overfitting the brief to the grader.
6. A recommended brief template and an improvement procedure for this site's loop.

## Rules

- Cite every claim with title, author or organization, year and URL; verify each by opening it.
  Never invent a source. Quote at most a short phrase.
- Mark each finding with a confidence tag; separate established practice from exploratory ideas.
- This repository is public: no host names, private paths, tracking ids, company, client or
  colleague names. Plain prose, no em dashes.
