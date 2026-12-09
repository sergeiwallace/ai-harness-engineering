---
title: Hosting and review
nav_exclude: true
---

# Hosting and review

This page explains how to view the site: the published build, a local hot-reload
preview, and the fleet review setup for the 12-11 talk.

## Published build (GitHub Pages)

GitHub Pages builds the default branch and serves it at
<https://sergeiwallace.github.io/ai-harness-engineering/>. Every merge to `main`
rebuilds it within about a minute. This is the canonical way to review a merged
version from any machine, and it needs no local toolchain.

## Local hot-reload preview

Use this to review unmerged work with live reload as you edit.

```sh
scripts/serve-local.sh
```

It serves the working tree through Docker, using the same image and plugin
versions GitHub Pages builds with (`ghcr.io/actions/jekyll-build-pages`), so the
local render matches the published build with no system Ruby to manage. The
script pulls the image if it is not present. Live reload refreshes the open page
on every save.

Defaults: host `127.0.0.1`, port `4011`, live-reload port `35740`. Override with
`SITE_HOST`, `SITE_PORT`, `LIVERELOAD_PORT`, and the image with `JEKYLL_IMAGE`.
Set `SITE_HOST=0.0.0.0` to accept connections from other machines, for example
over a tailnet.

Requirements: Docker. The build output goes to a temporary directory inside the
container, so the working tree stays clean.

## Fleet review for the talk

The review setup serves the evolving site to the presenter's machines and opens
it in a browser tab that refreshes on each update.

- Merged versions: the GitHub Pages URL above, reachable from every machine.
- Unmerged hot-reload from a Linux host on the tailnet: run `scripts/serve-local.sh`
  with `SITE_HOST=0.0.0.0`, then open the host's tailnet address and port in a
  browser on another tailnet machine.
- A browser tab is opened on each reviewing machine and refreshed on every update,
  driven by that machine's own automation.

A host that accepts no inbound connections cannot be reached directly: view its
local preview through a port forward initiated from the viewing side, or review
that host group's work through the GitHub Pages URL instead.
