# 0004. The sidebar header grows with the site title

Governs `.site-title` and `.side-bar .site-header` in `_includes/head_custom.html`.

## Decision

The sidebar header has `height: auto` with a `min-height` of 3.75rem, and the title is
set at 1.125rem.

## Reason

The theme fixes the sidebar header at 3.75rem and sets the title at 1.5rem. The site
title is long, so it wrapped to three lines and spilled outside its link. Letting the
header grow with the title keeps every line inside the clickable area.
