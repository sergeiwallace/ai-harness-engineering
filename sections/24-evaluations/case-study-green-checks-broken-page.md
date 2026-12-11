---
title: "Case study: green checks, broken page"
parent: "Evaluations"
nav_order: 4.5
last_updated: "2026-12-11"
---

{% include page_nav.html %}

# Case study: green checks, broken page

This site shipped a demo with steps out of order and uneven arrows, while every check in its suite said pass.

**Key points**

- Every check in the suite read files. None opened the page.
- The change merged 32 seconds after its pull request opened, with no review.
- The first press of Next showed the defect. A person found it.
- A check that reads files can pass while the thing a person uses is broken.
- The fix is to use the product: drive it in a browser, and have someone look at the screenshots.

![Four boxes in a row. Merged on 2026-12-09, 32 seconds after the pull request was opened, with no review. All checks pass, and every check in the suite read files. A person uses the page and finds it broken, with steps out of order and arrows of uneven size. Changed on 2026-12-11: the demo is moved out and pages are checked in a browser.]({{ '/assets/images/24-evaluations/green-checks-timeline.svg' | relative_url }}){: style="width:100%;max-width:72rem"}

*The emphasised box is what a person saw. Diagram drawn for this page from this repository's history.*

## Words on this page

| Word | Meaning |
|---|---|
| Pull request | a proposed change, shown for review before it is merged in |
| Check, or grader | a program that turns a result into pass or fail |
| Unit test | a small program that tests one piece of code |
| Merge queue | the line of approved changes waiting to be merged |
| Console | the browser panel where a page reports its errors |
| Eval-driven loop | a loop where a measured score decides which changes are kept |
| Model judge | a second model asked one question about an answer |
| Calibration | measuring a model judge against a person's verdicts |
| Keep rule | the rule that decides whether a change stays |
| Decision record | a dated note of one decision and the reasons for it |

Read more: [Evaluations]({{ '/sections/24-evaluations/' | relative_url }}), [Graders: deterministic first]({{ '/sections/24-evaluations/graders.html' | relative_url }}).

## What happened

The demo was an animated walk through one eval-driven loop, written by AI coding agents as its pull request states, and all times here are UTC.

| When | What happened |
|---|---|
| 2026-12-09 12:19 | The site's quality loop lands with three site checks: `pages`, `links` and `text` |
| 2026-12-09 12:42:26 | The demo's pull request opens: 3,171 added lines in 17 files |
| 2026-12-09 12:42:58 | It merges 32 seconds later, with 0 reviews |
| 2026-12-09 14:06 | A second change rebuilds the demo's steps. Its description says the rendered app was not checked in a browser |
| 2026-12-09 14:29 | Two more site checks land: `steps` and `checker` |
| 2026-12-10 | The published site presents the demo as a live part of the talk |
| 2026-12-11 06:48 | The owner's verdict is recorded: the demo did not work |
| 2026-12-11 07:51 | The demo is moved to an appendix |

Read more: [the demo's pull request](https://github.com/sergeiwallace/ai-harness-engineering/pull/5), [the change that rebuilt its steps](https://github.com/sergeiwallace/ai-harness-engineering/pull/9), [the recorded verdicts](https://github.com/sergeiwallace/ai-harness-engineering/blob/main/evals/quality/labels/verdicts.md).

## Why it matters: the same shape as reward hacking

Reward hacking is when a score goes up and the work does not get better; here no agent gamed anything, and the result was the same.

| What | A reward-hacking agent | This site |
|---|---|---|
| The target | "the tests pass" | "the checks pass" |
| What the target measured | the test files | the page files |
| What people wanted | working code | a demo that makes sense on a screen |
| What was delivered | passing tests | passing checks |
| Who noticed | a person reading the result | a person pressing Next |

A loop climbs toward whatever its grader measures. If the grader reads files, the loop delivers good files.

Read more: [Hill-climbing and its traps]({{ '/sections/20-loop-engineering/hill-climbing-traps.html' | relative_url }}), [Negative controls and ablations]({{ '/sections/24-evaluations/controls-and-ablations.html' | relative_url }}).

## How it showed: what a person saw

![Four screenshots of the old demo's loop diagram, with the highlighted box moving from the top at step 1, to the bottom at step 2, to the right at step 3 and to the left at step 4. In each, four of the arrows between boxes are short stubs and four are long.]({{ '/assets/images/24-evaluations/case-study/before-steps-1-to-4.png' | relative_url }}){: style="width:100%;max-width:50rem"}

*The old demo at steps 1 to 4, as published on 2026-12-10. The uneven arrows and the jumping highlight are the defects this page is about, shown as they were. Four screenshots taken for this page on 2026-12-11 by rebuilding that version and pressing Next. The labels under each were added for this page.*

Read more: [Screenshots as evidence]({{ '/sections/15-browser-automation/screenshots-as-evidence.html' | relative_url }}), [Graders: a check has to use the product]({{ '/sections/24-evaluations/graders.html#a-check-has-to-use-the-product' | relative_url }}).

## What the screenshots show, and what they do not

The screenshots show two of the three things the owner reported, and they do not show a page that fails to load.

| What the owner reported | What the screenshots show | Measured in the page |
|---|---|---|
| The steps ran out of order, from the first box to one on the far side of the circle | the highlight goes top, bottom, right, left, while the arrows run clockwise | steps 1 to 5 light boxes 1, 5, 3, 7 and 2 of the 8 on the circle |
| The arrows between boxes were distorted, at different sizes | four arrows are short stubs and four are long | four arrows are 12 units long and four are 71, about six times longer |
| The demo did not work | not shown: in this rebuild the page loaded and Next moved one step each time | no error in the browser's console across 11 steps |

<details markdown="1">
<summary>Full screenshots of steps 1 and 2</summary>

![The old demo at step 1 of 24. The box at the top of the loop, Goal and case set, is highlighted. The arrows between neighbouring boxes alternate between short stubs and long lines.]({{ '/assets/images/24-evaluations/case-study/before-step-01.png' | relative_url }}){: style="width:100%;max-width:72rem"}

*Step 1 of 24, at 1920x1080. The uneven arrows are the defect being shown.*

![The old demo at step 2 of 24. The highlight has moved to the box at the bottom of the loop, Held-out cases and controls, on the far side from the first box.]({{ '/assets/images/24-evaluations/case-study/before-step-02.png' | relative_url }}){: style="width:100%;max-width:72rem"}

*Step 2 of 24. One press of Next moved the highlight across the circle.*

</details>

Read more: [Screenshots as evidence]({{ '/sections/15-browser-automation/screenshots-as-evidence.html' | relative_url }}), [Testing at the real entry point]({{ '/sections/12-testing/entry-point-testing.html' | relative_url }}).

## How it passed: every check read files

Each row is a group of checks that ran on the demo: the first four ran on the change that added it, and the last was added under two hours later.

| Kind of check | What it read | Opened the page? |
|---|---|---|
| Four site checks: `pages`, `links`, `text`, `deck` | source files | No |
| Tool tests: 46 unit tests and a comment check | the check scripts and code comments | No |
| Three merge checks on GitHub | whether the change could join the merge queue | No |
| The author's own browser run | that every step rendered | Yes, with a narrower question |
| Added later: `steps` and `checker` | the step data file and the check script | No |

<details markdown="1">
<summary>Every check, one by one</summary>

The first eight ran on the change that added the demo, as its pull request and GitHub record them.

| Check | What it read or did | Could it catch the wrong order or the uneven arrows? |
|---|---|---|
| `pages` | the header of each page file and the reading-order list | No. It reads source files |
| `links` | the link targets in the page files | No |
| `text` | page text, for placeholder markers, banned punctuation, local paths and email addresses | No |
| `deck` | the slide deck's source file, for slide ids and speaker notes | No |
| 46 unit tests | the check script and the comment checker | No. They test the tools |
| Comment check | comments in code | No |
| Three merge checks on GitHub | whether the change could join the merge queue. Two reported neutral and one success | No. None ran the site |
| The author's own browser run | that every step rendered with its caption and a highlighted box | It opened the page, and asked a narrower question. No screenshot was kept and nobody else looked |
| `steps`, added later | the step data file: every step has an id, a caption and a state, and the built page file exists | No. The data was complete. The order on screen and the arrows are not in it |
| `checker`, added later | a fingerprint of the check script | No. It guards the checker |

</details>

Read more: [Graders: a check has to use the product]({{ '/sections/24-evaluations/graders.html#a-check-has-to-use-the-product' | relative_url }}), [Testing at the real entry point]({{ '/sections/12-testing/entry-point-testing.html' | relative_url }}), [the change that added the two later checks](https://github.com/sergeiwallace/ai-harness-engineering/pull/10).

## Five checks in the suite, none opened the page

- eval-ratchet, the tool that keeps or rejects a change to this site, runs the four site checks and the two added later.
- Checks in the site suite on the site as published on 2026-12-10: 5. Checks in the suite that opened the page: 0.
- The one browser run was the author checking its own work, and it left nothing for anyone to look at.
- Nobody cheated. The checks were true, about the files.

Read more: [Negative controls and ablations]({{ '/sections/24-evaluations/controls-and-ablations.html' | relative_url }}), [Verification, trust and incentives]({{ '/sections/21-agent-management-science/verification-and-trust.html' | relative_url }}).

## What changed

This is the state of the repository on 2026-12-11 at 08:39 UTC, where "built" means it was in the repository then.

| Status | What |
|---|---|
| Built | the demo is off the talk path |
| Built, followed by hand | a written rule: a page is checked by using it |
| Built | the owner's verdict is kept as a label, and screenshots are committed with this page |
| Written, not calibrated | instructions for a model judge that scores a page from its screenshots |
| Not built | a browser suite that blocks a bad change, a keep rule on page scores, a rebuilt demo |

The browser check was real and manual at that time. The automated version that would block a bad change was not merged.

<details markdown="1">
<summary>Every change, with its status and where it is recorded</summary>

| Change | Status | Where |
|---|---|---|
| The demo is off the talk path. Only the appendix and two "in progress" notes list it. No talk stop or slide links to it | Built | merged 2026-12-11 07:51 |
| A written rule: a page is checked by using it. Build it, open it in a real browser at two sizes, scroll every screen, zoom, and look at every screenshot | Built, as a procedure people and agents follow by hand | the page format, "Checking a page" |
| The owner's verdict is kept as a label: the demo page fails "renders" | Built | the recorded verdicts |
| Instructions for a model judge that scores a page from its screenshots | Written. No calibration against a person's verdicts is recorded yet | decision record 0009 |
| A browser suite that blocks a change on a console error, a failed request, a broken image, sideways overflow or a dead next link | Not built. Decided, and an open pull request adds one, not merged | decision record 0009 |
| A keep rule on page scores | Planned | decision record 0009 |
| A rebuilt demo, checked in a browser | An open pull request, not merged | |
| Screenshots of a new page are committed with it, for a reviewer who did not build it | Built for this page | the change that added it |

</details>

Read more: [the page format](https://github.com/sergeiwallace/ai-harness-engineering/blob/main/docs/procedures/page-format.md), [decision record 0009](https://github.com/sergeiwallace/ai-harness-engineering/blob/main/docs/adr/0009-page-quality-loop.md), [the change that moved the demo](https://github.com/sergeiwallace/ai-harness-engineering/pull/26).

## What goes wrong, in your own work

| The check says | What it proved | What it missed | Do this as well |
|---|---|---|---|
| "The formula has no errors" | the spreadsheet calculates | the total is of the wrong column | read three totals against a calculator |
| "All tests pass" | the tests ran | the button does nothing when clicked | click it once yourself |
| "The file was saved" | a file exists | the slide text runs off the edge | open the slide at full screen |
| "I checked it" | the assistant says so | whatever it did not look at | ask for a screenshot and look at it |
| "No broken links" | every link goes somewhere | the page says nothing useful | read it as its reader would |

Read more: [Graders: deterministic first]({{ '/sections/24-evaluations/graders.html' | relative_url }}), [Verification, trust and incentives]({{ '/sections/21-agent-management-science/verification-and-trust.html' | relative_url }}).

## Try it

{: .new-title }
> Try this Monday
>
> 1. Take the last thing claude.ai, Claude Desktop or GitHub Copilot made for you that someone else will open: a page, a slide, a sheet or an email.
> 2. Open it the way that person will. Click every control once, in order, and take a screenshot of each state.
> 3. Give the screenshots to someone who did not make it, or to a new chat, and ask one question: "what looks wrong?"

Write down what the screenshots caught that the assistant's own summary did not. That list is your first set of checks that use the product.

## Next

- [Graders: deterministic first]({{ '/sections/24-evaluations/graders.html' | relative_url }}): the rule this case broke.
- [Negative controls and ablations]({{ '/sections/24-evaluations/controls-and-ablations.html' | relative_url }}): how to test a check before you trust it.
- [Benchmarks and saturation]({{ '/sections/24-evaluations/benchmarks.html' | relative_url }}): the same problem at the scale of a public test set.

## Sources

Every fact on this page comes from this repository's own history, read on 2026-12-11.

- The demo's size, merge time, reviews, merge checks, and the checks its author reported: [pull request 5](https://github.com/sergeiwallace/ai-harness-engineering/pull/5), merged 2026-12-09.
- The rebuilt steps, with no browser check: [pull request 9](https://github.com/sergeiwallace/ai-harness-engineering/pull/9), merged 2026-12-09.
- The `steps` and `checker` checks: [pull request 10](https://github.com/sergeiwallace/ai-harness-engineering/pull/10), merged 2026-12-09.
- The owner's verdict: [the recorded verdicts](https://github.com/sergeiwallace/ai-harness-engineering/blob/main/evals/quality/labels/verdicts.md), recorded 2026-12-11.
- The demo moved to an appendix: [pull request 26](https://github.com/sergeiwallace/ai-harness-engineering/pull/26), merged 2026-12-11.
- The rule for checking a page: [the page format](https://github.com/sergeiwallace/ai-harness-engineering/blob/main/docs/procedures/page-format.md).
- The planned browser suite, judge and keep rule: [decision record 0009](https://github.com/sergeiwallace/ai-harness-engineering/blob/main/docs/adr/0009-page-quality-loop.md).
- The screenshots and the arrow lengths were taken for this page from a rebuild of the site as published on 2026-12-10. The table of everyday checks is illustrative.

{% include page_nav.html %}
