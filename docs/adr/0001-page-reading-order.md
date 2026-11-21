# 0001. One data file sets the page reading order

Governs `_data/pages.yml` and `_includes/page_nav.html`.

## Decision

`_data/pages.yml` is the reading order for the site. The previous and next links in the
page navigation and the table of contents both read it.

Each entry carries a `level`:

- `0` is a page or a section overview;
- `1` is a topic page;
- `2` is a sub-topic page.
