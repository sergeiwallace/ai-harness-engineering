# 0002. How site pages link to talk slides

Governs `_data/slides.yml` and `_includes/page_nav.html`.

## Decision

`_data/slides.yml` describes the talk deck published at `/talk/slides/`.

- `deck` lists the slides in the deck's own order. `index` is the deck's 0-based slide
  number, so slide N opens at `/talk/slides/#/N`.
- `sections` maps a section folder name (the `<NN-slug>` in `/sections/<NN-slug>/`) to
  the slides that cover it, most relevant first. The key `landing` is the site's landing
  page and `talk` is the talk page.

The page navigation picks one slide per page, in this order:

1. the page's `slide` front matter key, matched against a slide's `index` or `id`, for
   example `slide: 17`;
2. otherwise the first slide `sections` lists for the page: `landing` for the landing
   page, the `<NN-slug>` from the page URL under `/sections/`, or `talk` for the talk
   page.

## Constraint

The deck is built elsewhere and copied into `talk/slides/`, so nothing here checks `deck`
against it. Whenever the deck is rebuilt, `deck` must be brought back in step with the
deck's slide order by hand.
