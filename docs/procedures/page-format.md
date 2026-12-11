# Page format: a page that presents like a slide deck

Governs every page under `sections/` and the talk pages under `talk/`. The pages are presented by
scrolling them on a projector, so each one is written as a run of screens. The page quality judge
scores a page against these rules.

## Who reads it

| Reader | What that means for the page |
|---|---|
| Someone in a room, skimming a projected page as it scrolls | One idea per screen, carried by a visual, a table or a short list. The presenter zooms the browser to suit the room, so the page must reflow cleanly from 100% to 250% zoom |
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
| One `##` section is one screen | With blocks closed it fits on one 1920x1080 screen, about 950 pixels from its heading to the next. It shows a visual, a table or a list after at most one sentence of two lines. A longer section is split in two, cut, or moved into an expandable block or a depth page. Sources and Next are exempt |
| Tables and lists carry the content | A comparison is a table. A sequence is a numbered list. A set of options is a table with a "use when" column |
| Short paragraphs only | Outside an expandable block, no paragraph runs longer than three lines at 1920x1080, about 45 words |
| Detail sits behind a link | Each content section ends with a "Read more:" line of one to three links: a deeper page of this site where one exists, otherwise a named outside source. Key points, Try it, Next and Sources need none |
| An expandable block stays short | A worked example or a caveat of a few lines can sit in an expandable block. Anything longer moves to a depth page |
| Space between blocks | A blank line before and after every table, list, image and expandable block |

## Skim pages and depth pages

The site works like an encyclopedia. A talk-path page is a skim page: a person takes in each screen
in a few seconds. The longer explanation lives on a depth page that the skim page links.

| Kind | What it holds | Rules |
|---|---|---|
| Skim page | The idea, a picture of it, the numbers that matter, what goes wrong, what to try | Every rule on this page |
| Depth page | The full explanation, derivations, long source notes, edge cases | The first-screen and later-screen rules. It may run long, and it links back to its skim page |

A "Read more:" line is written as plain links, most useful first:

```markdown
Read more: [Depth page title]({{ '/sections/17-building-a-harness/example.html' | relative_url }}),
[Outside source title](https://example.org/post) (Author, 2026).
```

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

The talk path is the Loop Engineering section, the Evaluations section and the loop talk page. The
loop visualization sits in the appendix until its owner calls it ready, and no talk page links it.

| Part | Rule |
|---|---|
| Hero visual | One diagram or chart near the top, in the site's diagram style, with alt text and a caption that says where it came from |
| Key points | 3 to 5 bullets on the first screen |
| Depth | More than a definition: at least one worked example with real numbers, one comparison table and one table of what goes wrong |
| Word list | A table headed "Words on this page" on the first two screens: at most ten rows, each definition under twelve words, covering every term a person who uses only a chat app would not know. A page with more than ten such terms explains the less central ones in a few words at first use |
| Read more links | Every content section ends with a "Read more:" line |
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
- A diagram scales with the page. It is never wider than its column, at any zoom from 100% to 250%.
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

- Define each term in one sentence where it first appears, or in the page's word list.
- No em dashes. No private tracker ids, machine names or local paths.
- No person's name other than Sergei's, except the published author of a cited public source.

## Checking a page

A page is checked by using it, never by reading its source alone.

1. Build the site and open the page in a real browser at 1920x1080 and at 1280x720.
2. Scroll it one screen at a time, open every expandable block, and take a screenshot of each state.
3. Zoom the browser to 150%, 200% and 250% and take a screenshot at each.
4. Look at every screenshot. Ask whether it renders, whether it reflows cleanly when zoomed,
   whether each screen can be taken in at a glance, whether the visuals are uniform and
   undistorted, whether the order makes sense, and whether it teaches this audience.

Text size is not checked. The presenter sets the zoom.
