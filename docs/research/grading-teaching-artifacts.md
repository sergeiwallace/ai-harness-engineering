# Grading slides, visualizations and teaching prose

Status: draft, 2026-12-09. Sources marked "pending" have not yet been checked against the live page.

This note answers one question for the site's quality loop (decision record 0007): what can a
loop check, automatically and repeatably, about a slide deck, an animated visualization and a set
of teaching pages, and which of those checks may block a change. The answer shapes the suites in
`evals/`.

## Summary

Most of what makes teaching material wrong can be checked by a script: a broken link, a page
missing from the reading order, a slide with no speaker notes, a claim with no source, a private
name, a placeholder, a caption that does not match the step it describes. Those checks are
deterministic, cheap and may block a change. What makes teaching material good (clear
explanations, a sensible order, examples that teach) needs a judge, human or model. Model judges
are biased in known ways, so on this site they stay advisory until a calibration against human
grades shows they agree often enough to trust.

## What each artifact needs

| Artifact | Deterministic checks (may block) | Judged qualities (advisory) |
|---|---|---|
| Wiki pages | Front matter fields present; every page in `_data/pages.yml` exists and every page is listed; every internal link and image resolves; no placeholder text; no private identifiers; no em dashes; every outside claim carries a citation | Defines terms before use; one idea per paragraph; an example per concept; correct for the stated audience level |
| Slide deck | Every slide has a stable id and speaker notes; the slide count fits the talk length; no slide exceeds a word budget; every source slide entry resolves to a citation; the deck page lists every slide | Each slide makes one point; the arc builds; diagrams are readable at projector size |
| Visualization | The page loads with no console errors; the step data has a caption for every step and every caption names its step; play, pause and step controls change the shown step; it works with reduced motion | The animation shows the loop's behavior over time; captions explain why, not only what |

## Grader design choices

The checks run through the engine's `command` runner against one commit of the repository, so a
round grades exactly what would be published. Each check is one subcommand of one script, which
keeps the argv short and free of the admission vocabulary.

A word budget per slide and a sentence-length limit per paragraph are proxies. They are useful as
regression checks (a change that doubles a slide's words is worth a look) and harmful as targets,
so the loop records them as non-blocking measures and blocks only on the structural checks.

Readability formulas such as Flesch-Kincaid measure sentence and word length, not understanding.
They stay out of the blocking set for the same reason.

A model judge grades pairs, not single artifacts: given the baseline and the candidate version of
a page, which teaches the stated point better, with the order of the two shuffled across trials.
Pairwise grading with order swapping is the standard mitigation for the position bias that
LLM-as-a-judge studies report (Zheng et al., 2023, pending). The judge's verdicts are kept as
advisory records until a calibration set of human-graded pairs exists.

## Tools to adopt rather than build

| Need | Candidate | Note |
|---|---|---|
| Link checking | lychee (pending) | Fast, checks external links too; external checks stay advisory because outside sites change |
| Prose style rules | Vale (pending) | Rule files express the site's writing rules (no em dashes, banned phrases) |
| Markdown structure | markdownlint | Heading order, list style |
| Page load and console errors | Playwright | Only where a browser is installed; otherwise the check reports a host refusal |
| Accessibility | axe-core | Contrast and labels on the visualization controls |

The first version of the loop uses a small Python script for the structural checks, because each
check is a few lines over files the repository already parses, and adds the tools above as each
one is installed on the hosts that run the loop.

## Sources

- Zheng et al., "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena", 2023, https://arxiv.org/abs/2306.05685 (pending).
- "PPTAgent: Generating and Analyzing Presentations Beyond Text-to-Slides", 2025, https://arxiv.org/abs/2501.03936, for its slide grading dimensions of content, design and coherence (pending).
- Vale, https://vale.sh (pending). lychee, https://github.com/lycheeverse/lychee (pending).
- Hamel Husain, "Your AI Product Needs Evals", 2024, https://hamel.dev/blog/posts/evals/ (pending).
