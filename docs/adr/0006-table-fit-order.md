# 0006. Table fit order

Governs the table-fitting script in `_includes/head_custom.html`.

## Decision

Prose columns keep readable widths for as long as possible, and scrolling is the last
resort. On load and on resize each table in the page content is fitted in this order:

1. Each prose column gets a minimum width from its average text length.
2. If the table still overflows, the cells are tightened.
3. Then the prose column widths are relaxed to 85%, then 70%.
4. Then the first column may wrap.
5. If it still overflows, the full widths come back and the table scrolls in its own box.

This record came from a one-line comment that was half label and half summary of the
code. It is kept as a record because the order is a choice the code does not explain.
