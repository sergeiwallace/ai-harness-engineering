# Research brief: loop engineering and eval-driven agent loops

Output: `docs/research/loop-engineering.md` in this repository. Write it there, commit it on your
own branch and report the branch.

## Question

What is current practice and research on loop engineering: running coding and writing agents in
an outer loop that generates a change, grades it, keeps it only when it improves and repeats,
with a human reviewing at set points? The site's new section 20 and the loop engineering deck
for a 45-minute talk build on the answer, for an intermediate technical audience.

## Cover

1. "The Art of Loop Engineering" (LangChain, https://www.langchain.com/blog/the-art-of-loop-engineering):
   its main ideas section by section, in your own words, and what it leaves out.
2. The progression from prompt engineering to context engineering to loop engineering, as
   practitioners and frontier labs describe it.
3. The parts of an eval-driven loop: generator, graders, keep-best ratchet, budget, stop rule,
   human checkpoints. How published systems implement each.
4. Graders: deterministic checks, model judges and their known biases and calibration, pass@k
   and pass^k.
5. Hill-climbing failure modes: Goodhart's law, specification gaming and reward hacking,
   overfitting the case set, contamination, and the controls against them (held-out or sealed
   cases, negative controls, ablations).
6. Self-improving systems: Reflexion, Self-Refine, Voyager, DSPy and GEPA, AlphaEvolve, the
   Darwin Godel Machine, and agent harnesses that edit their own instructions. Where each breaks.
7. Long-running autonomy with a human in the loop: goals that keep a session working, review
   cadence, budgets and stop conditions.
8. Open-source tools for running such loops (eval frameworks, agent harnesses, experiment
   trackers): popularity, licence and maintenance evidence.

## Rules

- Cite every claim with title, author or organization, year and URL; verify each by opening it.
  Never invent a source. Quote at most a short phrase; write everything else in your own words.
- Mark each finding with a confidence tag and separate established practice from exploratory
  ideas (an idea counts as established only with recorded adoption or independent corroboration).
- This repository is public: no host names, private paths, tracking ids, company, client or
  colleague names. Plain prose, no em dashes.
- End with a section of open questions the site should answer and a list of every source.
