# 0005. Phone and tablet layout

Governs the `max-width` media blocks at the end of the style block in
`_includes/head_custom.html`.

## Decision

- Under 500px (31.24rem) the root font stays at 16px.
- Under 75rem the page navigation wraps instead of cutting its links short.
- Under the theme's 50rem sidebar breakpoint each navigation link takes its own line, and
  a wide table scrolls inside its own box.

## Constraint

The theme drops the root font to 14px under 500px. The first rule exists to undo that.
