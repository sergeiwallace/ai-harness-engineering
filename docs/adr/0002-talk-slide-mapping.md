# 0002. How site pages link to talk slides

Governs `_data/slides.yml`, `_data/loop_slides.yml` and `_includes/page_nav.html`.

## Decision

`_data/slides.yml` describes the talk deck published at `/talk/slides/`.

- `deck` lists the slides in the deck's own order. `index` is the deck's 0-based slide
  number, so slide N opens at `/talk/slides/#/N`.
- `sections` maps a section folder name (the `<NN-slug>` in `/sections/<NN-slug>/`) to
  the slides that cover it, most relevant first. The key `landing` is the site's landing
  page and `talk` is the talk page.

`_data/loop_slides.yml` describes the second deck, the loop engineering talk published at
`/talk/loop-engineering/slides/`. Its `url` is that deck's address, and `pages` maps a page
URL to one slide of that deck by the slide's `id` and `title`. That deck addresses slides by
id, so the slide opens at `/talk/loop-engineering/slides/#/<id>`.

The page navigation picks one slide per page, in this order:

1. the page's entry in `_data/loop_slides.yml` `pages`, if it has one, which links to the
   loop engineering deck;
2. otherwise the page's `slide` front matter key, matched against a slide's `index` or `id`
   in `_data/slides.yml`, for example `slide: 17`;
3. otherwise the first slide `sections` lists for the page: `landing` for the landing
   page, the `<NN-slug>` from the page URL under `/sections/`, or `talk` for the talk
   page.

A page with no match in any of the three gets no slide link.

## Constraint

The deck is built elsewhere and copied into `talk/slides/`, so nothing here checks `deck`
against it. Whenever the deck is rebuilt, `deck` must be brought back in step with the
deck's slide order by hand.

The loop engineering deck's source is in this repository, so `python3 scripts/site_check.py
deck` reports any slide id in `_data/loop_slides.yml` that the deck's `slides.md` lacks.
