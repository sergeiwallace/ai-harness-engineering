# Page scores at `a884167`

Judge `judge-593e49d653fa75cd`, model `us.anthropic.claude-opus-5-5`, mode `criterion`. 4 pages. Verdict files: `evals/quality/runs/a884167-linked-pages/`.

A score is a band out of 5 and, inside it, the criteria passed out of 12. The judge alone
never gives more than 3/5. Each failed criterion carries the one sentence the judge wrote,
or, for a criterion decided by measurement, what the capture measured.

| Page | Score | Failed criteria |
|---|---|---|
| Harness habits in a chat app (`/sections/19-chat-and-desktop-clients/harness-habits-in-a-chat-app.html`) | 1/5 (4 of 12) | 2 Reflows under zoom: At 200 percent zoom div.highlight needs 88 px of sideways scrolling; overflow was measured at 200 percent.<br>6 Skimmable: Section "1. Durable notes" fits one screen but stacks a bullet list, a comparison table, two code blocks and a caveat, so it is more than one point at a glance.<br>7 Structure: In section "2. Keep the original ask", two sentences run across two lines before the first list, which is more than the one sentence allowed.<br>8 Detail behind links: None of the content sections, from "1. Durable notes" through "Examples from my own harness", ends with a "Read more" line linking a deeper page or named source.<br>9 Depth: The page has comparison tables, such as 'The five habits, side by side', but no section holds a table of what goes wrong, and its worked examples contain no concrete numbers.<br>10 Audience fit: Terms a chat-only user would not know, such as "terminal harness", "hook", "sub-agent" and "brief", are used from the intro onward without explanation or a word list.<br>11 Source support: Section 5 says instructions are applied less consistently when tasks switch or context fills, and section 3 says self-checks repeat mistakes; neither finding has a Sources entry.<br>12 Story order: What goes wrong appears only inside habits 1 and 3, and "try it" is a single line under "Examples from my own harness" rather than its own step before Sources. |
| Evaluating a harness change (`/sections/16-logging-and-evaluation/evaluating-changes.html`) | 2/5 (3 of 12) | 3 First screen: Screen 1 opens with a full paragraph under the title, then an 11-item contents list and a 6-step list, not 3 to 5 key points.<br>4 Visual quality: The sequence diagram on screens 2–3 has a generic legend that mislabels its parts, calling the Grader a 'Gateway or security control' and the Person a 'Front end or client'.<br>6 Skimmable: By measurement the section "The loop" is 2367 px tall, more than one 1080 px screen, and 1 more section(s) are also taller than a screen.<br>7 Structure: In "A worked evaluation", two sentences under the labels THE CHANGE and THE SET come before the first table, which is more than the one sentence allowed.<br>8 Detail behind links: No content section ends with a "Read more" line; "The loop" ends on a figure caption and "Building the task set" ends on a YAML example.<br>9 Depth: The worked evaluation has numbers and comparison tables exist, but the Pitfalls section is a bulleted list, not a table of what goes wrong.<br>10 Audience fit: Terms such as worktree, ledger, friction log, Terminal Bench 2.0, reasoning effort xhigh and regression set are used without explanation, and no word list appears on the first two screens.<br>11 Source support: In Pitfalls, the 30 percent broken-benchmark figure names no benchmark, and Sources says that OpenAI page returned 403 and the figure is unverified.<br>12 Story order: The try-it prompt ("To start: ten tasks…") sits in Examples from my own harness, before the Pitfalls section, so what goes wrong comes after try it. |
| pass@k and pass^k (`/sections/16-logging-and-evaluation/pass-at-k.html`) | 2/5 (6 of 12) | 3 First screen: Screen 1 opens with a paragraph before a two-item bullet list, and no diagram appears, only a Definitions table.<br>6 Skimmable: By measurement the section "Estimating from runs" is 1478 px tall, more than one 1080 px screen.<br>8 Detail behind links: No content section, from Definitions through Pitfalls, ends with a "Read more" line linking a deeper page or named source; only the Sources section has links.<br>9 Depth: Worked examples and comparison tables have concrete numbers, but the Pitfalls section is a bulleted list, not a table of what goes wrong.<br>10 Audience fit: Terms a chat-app user would not know, such as harness, patch, test suite, dirty working tree, cache and unbiased estimator, are used without explanation and the page has no word list.<br>12 Story order: The page puts the arithmetic before 'Which one to use', and 'Worked examples' before 'Pitfalls'. No section asks the reader to try it before 'Sources'. |
| Self-improving harness research (`/sections/17-building-a-harness/self-improving-harnesses.html`) | 2/5 (6 of 12) | 3 First screen: Screen 1 shows the title, three key points and the diagram top, but a two-sentence paragraph about the improvement loop comes before the list.<br>4 Visual quality: In Figure 1 (screens 1–2), the green main-step arrows have visibly larger arrowheads than the grey and dashed arrows, so the arrows are not one size.<br>6 Skimmable: By measurement the section "The common shape" is 1451 px tall, more than one 1080 px screen, and 1 more section(s) are also taller than a screen.<br>8 Detail behind links: Only the opening section has a "Read more" line; "The common shape", "Representative work", "Evidence for enforcing over instructing" and "What this means for a personal harness" end without one.<br>10 Audience fit: From the opening screen, terms such as traces, harness, hook, skill, regressions, lineage and out-of-distribution are used without explanation, and no word list appears on the first two screens.<br>12 Story order: No 'why it matters' comes before 'The common shape'. Failure material is split between 'The counter-result' and the personal-harness section, and no hands-on 'try it' step comes before 'Sources'. |

## Pages per band

| Band | Pages |
|---|---|
| 1/5 | 1 |
| 2/5 | 3 |
| 3/5 | 0 |

## Pages failing each criterion

| Criterion | Pages failing, of 4 |
|---|---|
| 1 Renders | 0 |
| 2 Reflows under zoom | 1 |
| 3 First screen | 3 |
| 4 Visual quality | 2 |
| 5 Block text | 0 |
| 6 Skimmable | 4 |
| 7 Structure | 2 |
| 8 Detail behind links | 4 |
| 9 Depth | 3 |
| 10 Audience fit | 4 |
| 11 Source support | 2 |
| 12 Story order | 4 |

Failed on every page: 6 Skimmable, 8 Detail behind links, 10 Audience fit, 12 Story order. A criterion that fails everywhere does not tell pages
apart in this run. Whether the pages or the judge is the cause is a calibration question:
the judge is run on a reference fixture written to pass every criterion.

## Cost of the run

37 model calls, 54153 input tokens, 101855 written to the prompt cache, 120210 read from it, 10785 output tokens: 1.06 US dollars at list price.
Price source: AWS Pricing API, standard on-demand rows for the model in the us geography, read 2026-12-11.
