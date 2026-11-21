# 0003. The page metadata line

Governs `_includes/page_meta.html` and `_includes/page_nav.html`.

## Decision

Each page shows one metadata line under the top navigation bar. It reads these front
matter keys:

- `last_updated` (`YYYY-MM-DD`), which falls back to the site build date;
- `checked_against`;
- `talk_stop` and `stop_minutes`.

## Constraint

`page_nav.html` is included at the top and the bottom of every page, and it includes
`page_meta.html` each time. `page_meta.html` sets `page_meta_done` on its first run and
renders nothing after that, so the line appears once. It reads `nav_slide` and `deck`,
which `page_nav.html` assigns before including it, so it cannot be included on its own.
