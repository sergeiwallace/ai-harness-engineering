# 0010. Browser checks on the built site

Governs `scripts/browser_check.py`, `scripts/browser_setup.sh`, the `browser` suite in
`eval-ratchet.toml` and its cases under `evals/browser/`.

## Decision

The site is also checked the way a visitor uses it: headless Chromium opens the site built from
the tree under test, moves through it by key presses and clicks, and fails on what a visitor
would see go wrong. The text checks of ADR 0007 read the source files; these checks read the
rendered pages.

There are four cases, each one subcommand of `scripts/browser_check.py`:

- `browser-deck` steps through every slide and fragment of the loop talk deck with the Right
  arrow at 1920x1080 and 1280x720. It fails when a press does not move forward, when the slides
  arrive out of the order of `slides.md`, when another slide is still visible 300 ms after the
  press, when an element lies outside the slide, when an image does not load, or on a console
  error, a script error or a failed request.
- `browser-pages` starts at the first entry of `_data/pages.yml` and clicks each page's Next link
  at both sizes. It fails when a click arrives anywhere but the next entry, when a page has no
  heading, is wider than the window or has an image that does not load, on a console error, a
  script error or a failed request, and when the Table of contents link does not reach the
  contents list.
- `browser-talk` opens the talk path in present mode at 1920x1080 and moves through the stops of
  `_data/loop_talk.yml` with the Right arrow. Each stop must show its card with the sidebar
  hidden, a heading of at least 40 px, one to four key points and a loaded visual at least 30
  percent of the window wide, all inside the window above the talk bar. The Left arrow and the P
  key are checked once at the end.
- `browser-zoom` stands for browser zoom on a 1920x1080 screen. The talk is given by screen
  share, and the presenter zooms the browser to suit the room, so the site must reflow at any
  zoom. Zooming a 1920 px screen to 150, 200 and 250 percent gives the page a window of 1280,
  960 and 768 CSS pixels, so the check opens the landing page, the talk's page and two pages with
  wide tables normally, every talk stop in present mode, and the deck at 1920x1080, 1280x720, 960x540 and 768x432. Each
  view fails when the page scrolls sideways, when text is clipped (an ellipsis counts) or lies
  outside the window, when a word is split across two lines, when a table is wider than a box
  that does not scroll, when an image leaves the window or is stretched, when the sidebar stays
  beside content narrower than 600 px instead of collapsing, or, in present mode, when the
  card's visual is under 30 percent of the window. Each deck slide, with its fragments shown,
  must fit the slide and the window.

Every check saves a screenshot of every step under the cache directory and prints that
directory, so a person or a model judge can look at what the check saw.

## How a trial reaches a browser and a built site

A trial runs in the engine's sandbox, which shows a clone of the commit, the system directories
and the interpreter it starts, and nothing else of the host. Chromium and Playwright live in a
virtual environment that `scripts/browser_setup.sh` makes once per machine under
`~/.cache/ai-harness-engineering/browser-venv`, with the browser inside it. The setup links
`site-browser-python` in `~/.local/bin` to that environment's interpreter, and each case starts
that name, so the engine mounts the whole environment.

Jekyll and the GitHub Pages theme cannot run inside the sandbox, so the site is built before
the trials, not in them. `browser_check.py build <tree>` builds a tree with the GitHub Pages
build image into `~/.cache/ai-harness-engineering/site-builds/<digest>`, where the digest is a
SHA-256 over every file Jekyll reads in that tree (dot files, `_site` and the `exclude` list of
`_config.yml` left out). In a trial the check computes the same digest over its own clone and
serves only the build with that digest, so it can never grade a site built from other files. A
trial whose tree has no build reports that and exits 2. `[runners.command] ro_paths` mounts the
build cache and `rw_paths` mounts the screenshot directory.

Before a run, build the commit under test: `site-browser-python scripts/browser_check.py build .`
in a checkout of that commit. Admission builds each null and adversarial tree the same way, so
those trees fail on the defect they plant, never on a missing build.

The cache grew by about 1.3 GiB an hour while checks ran, so each `browser_check.py` command
first prunes it. It keeps 8 site builds, the builds of the trees the command runs on first and
then the most recently used others, and the 2 newest screenshot sets per check, and deletes the
older ones, oldest first. Eight covers four gates running at once, each with a base and a head
build. A build counts as used when `build` makes or reuses it and when a check opens it. A build
used in the last hour is never deleted, nor is one a running check holds: each check takes a
shared lock on its build directory until it exits, and the prune deletes a build only after
taking an exclusive lock on it without waiting. Before this, with 3 builds kept, gates running
at the same time deleted each other's builds and their trials failed for no reason in the
change. It deletes only directories named like a build or a screenshot set, directly under
`site-builds/` or `shots/<check>/`, and never follows a link. Inside a trial the build cache is
read-only, so nothing is deleted there; the lock still holds there, since it is taken on the
same directory.

The deck, pages and zoom checks run each window size or zoom level in its own headless browser
at the same time, and the pages check also splits each size's Next-link walk into two parts. A
part opens its first page directly, clicks Next through its own pages, and checks that its last
Next click lands on the first page of the following part, so every Next link is still followed
once and the summary line counts the same pages. On a host with a load average between 55 and
63, this took the four checks from 410 seconds to 175. `BROWSER_CHECK_WORKERS` caps the
browsers per check and `BROWSER_CHECK_PAGE_CHUNKS` sets the parts. The local server queues up
to 256 connections, because the default of 5 refused some of four browsers' requests under load.
Checking only the pages a change touches was not adopted: a change to the navigation, a layout
or a shared include reaches every page, and the walk is what checks the Next links.

The checks replace the site's search index with an empty one. Building the 2 MB index takes
about four seconds of script time on every page load, which made a full pass of the pages too
slow for one trial, and no check reads search results. Only requests to the local site are
graded: a request to another host is printed as a note, because a passing network blip on the
host made a page fail once, and the browser's own "Failed to load resource" console message is
left to the request check that covers it.

## What stays a text check

The browser cases do not replace a text case, because each text case checks a property of the
source that a browser cannot see: `site/text` scans the source for private identifiers, em
dashes and placeholders; `site/pages` checks front matter and that every page is listed;
`site/links` checks every internal link and anchor on every page, where the browser follows only
the Next links; `deck/deck` checks the speaker notes, which a browser never shows; `sources`
checks that each citation is in the verified list; and `site/steps` checks the visualization's
scenario data.

## Rejected

- Running Jekyll inside the trial. It needs Ruby, the GitHub Pages gem set and the remote theme
  mounted into the sandbox, which is more host state than the check itself and would differ by
  machine.
- Checking a site built once per run from the main tree. A trial would then grade files other
  than its own commit's, which is the failure the digest exists to prevent.
