# Page format: a page that presents like a slide deck

Governs every page under `sections/` and the talk pages under `talk/`. The pages are presented by
scrolling them on a projector, so each one is written as a run of screens. The page quality judge
scores a page against these rules.

## Who reads it

| Reader | What that means for the page |
|---|---|
| Someone in a room, reading a 1920x1080 projection from the back | Large visuals, short lines, one idea per screen |
| A beginner or intermediate user of Claude Desktop, claude.ai or GitHub Copilot | Plain words, every term defined once, no custom harness assumed |
| The presenter, scrolling | Each screen stands alone and the order tells a story |

## The first screen

At 1920x1080 the first screen shows all of these without scrolling:

1. The page title.
2. One sentence saying what the page is about.
3. A "Key points" list of 3 to 5 bullets, each at most 20 words.
4. The hero visual, or its top edge with the rest one scroll below.

No paragraph comes before the key points.

## Present mode

A page that is a stop on the talk path has a card in `_data/loop_talk.yml`. Present mode (press P,
or add `?present` to the address) shows that card as the first screen and the page below it.

| Rule | Detail |
|---|---|
| The card and the page agree | The card's `points` say what the page's key points say, in 3 to 5 bullets of at most 12 words |
| Change them together | A change to a page's key points changes its card in the same commit |
| Check both | A page is checked in normal mode and in present mode, at both viewports |

## Every later screen

| Rule | Detail |
|---|---|
| One `##` section is one screen | It opens with a visual, a table or a list, after at most two sentences of lead text |
| Tables and lists carry the content | A comparison is a table. A sequence is a numbered list. A set of options is a table with a "use when" column |
| Short paragraphs only | Outside an expandable block, no paragraph is longer than three sentences or 60 words |
| Depth sits behind a click | Worked examples, derivations, caveats and long source notes go in an expandable block |
| Space between blocks | A blank line before and after every table, list, image and expandable block |

An expandable block is written like this, and its summary says what is inside:

```html
<details markdown="1">
<summary>Worked example: a judge that misses one failure in five</summary>

The detail goes here, as lists, tables and short paragraphs.

</details>
```

Do not put a `##` or `###` heading inside an expandable block, because the page's table of contents
would list it.

## What every talk-path page carries

The talk path is the Loop Engineering section, the Evaluations section, the loop talk page and the
loop visualization page.

| Part | Rule |
|---|---|
| Hero visual | One diagram or chart near the top, in the site's diagram style, with alt text and a caption that says where it came from |
| Key points | 3 to 5 bullets on the first screen |
| Depth | More than a definition: at least one worked example with real numbers, one comparison table and one table of what goes wrong |
| Expandable detail | At least two expandable blocks |
| "Try this Monday" box | Two or three steps a person can do in Claude Desktop, claude.ai or GitHub Copilot, with no custom harness |
| Sources | Every claim that is not the site's own carries a source in the page's Sources list |
| Order | What it is, why it matters, how it works, what goes wrong, try it, sources |

The "Try this Monday" box uses the theme's callout with its own title:

```markdown
{: .new-title }
> Try this Monday
>
> 1. First step.
> 2. Second step.
```

Pages outside the talk path follow the first-screen and later-screen rules. They need a hero visual
and a "Try this Monday" box only where one helps.

## Visuals

- Use the colours and line weights of the diagrams in `assets/images/20-loop-engineering/`.
- Text inside a diagram stays readable when the page is 1280 pixels wide.
- Nothing is stretched, clipped or overlapping. Arrows have one size.
- A figure taken from elsewhere needs a licence that allows reuse and a caption naming the author,
  the title, the link and the licence. With no such licence, redraw the idea and say whose idea it is.
- Every image has alt text that says what the figure shows.

## Sources

- Open every source before citing it. A source cited from memory is not allowed.
- Add each new address to the table in `docs/research/sources-verified.md` in the same change. The
  `sources` check blocks a page that cites an address the table lacks.
- Name the author, the title, the publisher and the date, and link the title.

## Words

- Define each term in one sentence where it first appears.
- No em dashes. No private tracker ids, machine names or local paths.
- No person's name other than Sergei's, except the published author of a cited public source.

## Checking a page

A page is checked by using it, never by reading its source alone.

1. Build the site and open the page in a real browser at 1920x1080 and at 1280x720.
2. Scroll it one screen at a time, open every expandable block, and take a screenshot of each state.
3. Look at every screenshot. Ask whether it renders, whether it is readable from the back of a
   room, whether the visuals are uniform and undistorted, whether the order makes sense, and
   whether it teaches this audience.
