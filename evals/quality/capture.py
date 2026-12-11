"""Capture one built page the way a presenter sees it, for the page quality judge.

    uv run --with playwright --with pillow python evals/quality/capture.py \
        --base http://127.0.0.1:4340/ai-harness-engineering --out <dir> <page path> [<page path> ...]

For each page it writes <dir>/<slug>/manifest.json and the screenshots the manifest names:
every screen at 1920x1080 with expandable blocks closed, one screen per section taken from its
second-level heading, every screen again after each block is opened by a click, and the first
two screens at 200 percent zoom. It also measures each section's height, measures sideways
overflow at 100, 150, 200 and 250 percent zoom and records the visible text.

This is a stand-in until the browser cases write the same manifest. page_judge.py reads only the
manifest, so either capture feeds it.
"""

from __future__ import annotations

import argparse
import hashlib
import io
import json
import re
import sys
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

FULL = (1920, 1080)
ZOOMS = (150, 200, 250)
ZOOM_SHOTS = {200: 2}
MAX_SCREENS = 14
JPEG_WIDTH = 1280
SLACK_PX = 4
HEADING_GAP_PX = 12
ZOOM_SHOT_SCALE = 2

CONTENT = "document.querySelector('#main-content') || document.querySelector('main') || document.body"

OVERFLOW_JS = (
    """() => {
  const root = %s;
  const out = [];
  const de = document.documentElement;
  if (de.scrollWidth > de.clientWidth + %d) {
    out.push({kind: 'page', what: 'the page scrolls sideways',
              excess_px: de.scrollWidth - de.clientWidth});
  }
  const column = root.getBoundingClientRect();
  for (const el of root.querySelectorAll('*')) {
    if (!el.offsetParent && el.tagName !== 'BODY') continue;
    const cs = getComputedStyle(el);
    const scrolls = cs.overflowX === 'auto' || cs.overflowX === 'scroll';
    if (scrolls && el.scrollWidth > el.clientWidth + %d) {
      out.push({kind: 'box', what: el.tagName.toLowerCase() + (el.className ? '.' + String(el.className).split(' ')[0] : ''),
                excess_px: el.scrollWidth - el.clientWidth});
    }
    if (el.tagName === 'IMG' || el.tagName === 'svg') {
      const r = el.getBoundingClientRect();
      if (r.width > 0 && r.right > column.right + %d) {
        out.push({kind: 'figure', what: (el.getAttribute('alt') || el.tagName.toLowerCase()).slice(0, 60),
                  excess_px: Math.round(r.right - column.right)});
      }
    }
  }
  return out;
}"""
    % (CONTENT, SLACK_PX, SLACK_PX, SLACK_PX)
)

BROKEN_IMAGES_JS = (
    """() => {
  const root = %s;
  return [...root.querySelectorAll('img')]
    .filter(i => i.complete && i.naturalWidth === 0)
    .map(i => i.getAttribute('src') || '');
}"""
    % CONTENT
)

RAW_MARKUP_JS = (
    """() => {
  const root = %s;
  const clone = root.cloneNode(true);
  for (const el of clone.querySelectorAll('pre, code, script, style')) el.remove();
  const text = clone.textContent || '';
  const found = [];
  for (const pat of [/\\{%%[^\\n]{0,60}/, /\\{\\{[^\\n]{0,60}/, /^\\s*\\|\\s*-{3,}[^\\n]{0,40}/m, /^#{2,4} [^\\n]{0,60}/m,
                     /markdown="1"/, /<\\/?(details|summary|div|span)\\b[^\\n]{0,40}/]) {
    const m = text.match(pat);
    if (m) found.push(m[0].trim().slice(0, 80));
  }
  return found;
}"""
    % CONTENT
)

MARKED_TEXT_JS = (
    """() => {
  const root = %s;
  for (const a of root.querySelectorAll('a[href]')) {
    if (a.classList.contains('anchor-heading')) { a.remove(); continue; }
    const href = a.getAttribute('href') || '';
    if (!a.textContent.trim()) continue;
    a.append(document.createTextNode(' [link: ' + href + ']'));
  }
  for (const img of root.querySelectorAll('img')) {
    const s = document.createElement('span');
    s.textContent = '[figure, alt text: ' + (img.getAttribute('alt') || 'none') + ']';
    img.after(s);
  }
  for (const d of root.querySelectorAll('details')) {
    d.open = true;
    const start = document.createElement('div');
    start.textContent = '[[expandable block, closed until clicked]]';
    d.prepend(start);
    const end = document.createElement('div');
    end.textContent = '[[end of expandable block]]';
    d.append(end);
  }
  return root.innerText;
}"""
    % CONTENT
)


def slug(path: str) -> str:
    s = re.sub(r"\.html$", "", path.strip("/"))
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-") or "index"


def watch(page, findings: dict, label: str) -> None:
    def console(msg) -> None:
        if msg.type == "error":
            findings["console_errors"].append(f"{label}: {msg.text[:200]}")

    def pageerror(err) -> None:
        findings["console_errors"].append(f"{label}: {str(err)[:200]}")

    def failed(req) -> None:
        findings["failed_requests"].append(f"{label}: {req.url} ({req.failure})")

    def response(resp) -> None:
        if resp.status >= 400:
            findings["failed_requests"].append(f"{label}: {resp.url} ({resp.status})")

    page.on("console", console)
    page.on("pageerror", pageerror)
    page.on("requestfailed", failed)
    page.on("response", response)


SECTIONS_JS = (
    """() => {
  const root = %s;
  const shown = h => h.getClientRects().length > 0 && h.offsetHeight > 0
    && getComputedStyle(h).visibility !== 'hidden';
  const heads = [...root.querySelectorAll('h2')].filter(shown);
  const top = el => el.getBoundingClientRect().top + window.scrollY;
  const end = root.getBoundingClientRect().bottom + window.scrollY;
  if (!heads.length) {
    return [{heading: '', top_px: 0, height_px: Math.round(end)}];
  }
  return heads.map((h, i) => ({
    heading: h.innerText.trim(),
    top_px: Math.round(top(h)),
    height_px: Math.round((i + 1 < heads.length ? top(heads[i + 1]) : end) - top(h)),
  }));
}"""
    % CONTENT
)

READY_JS = """() => document.readyState === 'complete'
  && [...document.images].every(i => i.complete)
  && [...document.querySelectorAll('.language-mermaid, pre.mermaid')].every(m => m.querySelector('svg'))"""


def settle(page) -> None:
    for wait in (
        lambda: page.wait_for_function(READY_JS, timeout=10000),
        lambda: page.evaluate("document.fonts.ready.then(() => true)"),
        lambda: page.wait_for_load_state("networkidle", timeout=2500),
    ):
        try:
            wait()
        except Exception:
            pass
    page.wait_for_timeout(300)


def walk(page, height: int) -> int:
    total = page.evaluate("document.documentElement.scrollHeight")
    y = 0
    while y < total:
        page.evaluate("y => window.scrollTo(0, y)", y)
        page.wait_for_timeout(60)
        y += height
    page.evaluate("window.scrollTo(0, 0)")
    page.wait_for_timeout(150)
    return page.evaluate("document.documentElement.scrollHeight")


def shoot(page, out: Path, name: str) -> dict:
    png = page.screenshot(type="png")
    img = Image.open(io.BytesIO(png)).convert("RGB")
    if img.width != JPEG_WIDTH:
        img = img.resize((JPEG_WIDTH, round(img.height * JPEG_WIDTH / img.width)), Image.LANCZOS)
    buf = io.BytesIO()
    img.save(buf, "JPEG", quality=82, optimize=True)
    data = buf.getvalue()
    (out / name).write_bytes(data)
    return {"file": name, "sha256": hashlib.sha256(data).hexdigest(), "scroll_y": page.evaluate("window.scrollY")}


def screens(page, out: Path, prefix: str, height: int, limit: int) -> tuple[list[dict], int]:
    total = walk(page, height)
    count = max(1, -(-total // height))
    shots = []
    for i in range(min(count, limit)):
        page.evaluate("y => window.scrollTo(0, y)", i * height)
        page.wait_for_timeout(120)
        shots.append(shoot(page, out, f"{prefix}-{i:02d}.jpg"))
    page.evaluate("window.scrollTo(0, 0)")
    return shots, count


def sections(page, out: Path) -> list[dict]:
    found = page.evaluate(SECTIONS_JS)
    for i, section in enumerate(found):
        page.evaluate("y => window.scrollTo(0, y)", max(0, section["top_px"] - HEADING_GAP_PX))
        page.wait_for_timeout(120)
        section.update(shoot(page, out, f"section-{i:02d}.jpg"))
    page.evaluate("window.scrollTo(0, 0)")
    return found


def open_blocks(page) -> int:
    opened = 0
    for summary in page.query_selector_all("details > summary"):
        is_open = summary.evaluate("s => s.parentElement.open")
        if is_open or not summary.is_visible():
            continue
        summary.scroll_into_view_if_needed()
        summary.click()
        opened += 1
    page.wait_for_timeout(200)
    return opened


def capture(browser, base: str, path: str, out: Path) -> dict:
    out.mkdir(parents=True, exist_ok=True)
    url = base.rstrip("/") + path
    findings: dict = {
        "status": None,
        "console_errors": [],
        "failed_requests": [],
        "broken_images": [],
        "raw_markup": [],
        "overflow": {},
    }
    manifest: dict = {
        "schema": 2,
        "page": path,
        "viewport": list(FULL),
        "jpeg_width": JPEG_WIDTH,
        "screens": {},
        "findings": findings,
    }

    ctx = browser.new_context(viewport={"width": FULL[0], "height": FULL[1]})
    page = ctx.new_page()
    watch(page, findings, "100%")
    resp = page.goto(url, wait_until="load", timeout=60000)
    findings["status"] = resp.status if resp else None
    settle(page)
    manifest["title"] = page.title()
    closed, count = screens(page, out, "closed", FULL[1], MAX_SCREENS)
    manifest["screens"]["closed"] = closed
    manifest["screen_count_closed"] = count
    manifest["sections"] = sections(page, out)
    findings["overflow"]["100"] = page.evaluate(OVERFLOW_JS)
    findings["broken_images"] = page.evaluate(BROKEN_IMAGES_JS)
    findings["raw_markup"] = page.evaluate(RAW_MARKUP_JS)
    manifest["blocks_opened"] = open_blocks(page)
    opened, count = screens(page, out, "open", FULL[1], MAX_SCREENS)
    manifest["screens"]["open"] = opened
    manifest["screen_count_open"] = count
    findings["overflow"]["100 open"] = page.evaluate(OVERFLOW_JS)
    findings["broken_images"] = sorted(set(findings["broken_images"]) | set(page.evaluate(BROKEN_IMAGES_JS)))
    manifest["visible_text"] = page.evaluate(MARKED_TEXT_JS)
    ctx.close()

    sizes = {zoom: (round(FULL[0] * 100 / zoom), round(FULL[1] * 100 / zoom)) for zoom in ZOOMS}
    first = ZOOMS[0]
    ctx = browser.new_context(
        viewport={"width": sizes[first][0], "height": sizes[first][1]}, device_scale_factor=ZOOM_SHOT_SCALE
    )
    page = ctx.new_page()
    watch(page, findings, "zoomed")
    page.goto(url, wait_until="load", timeout=60000)
    settle(page)
    for zoom in ZOOMS:
        w, h = sizes[zoom]
        page.set_viewport_size({"width": w, "height": h})
        page.wait_for_timeout(250)
        walk(page, h)
        if zoom in ZOOM_SHOTS:
            shots, _ = screens(page, out, f"zoom{zoom}", h, ZOOM_SHOTS[zoom])
            manifest["screens"][f"zoom{zoom}"] = shots
        findings["overflow"][str(zoom)] = page.evaluate(OVERFLOW_JS)
    open_blocks(page)
    for zoom in ZOOMS:
        w, h = sizes[zoom]
        page.set_viewport_size({"width": w, "height": h})
        page.wait_for_timeout(250)
        findings["overflow"][f"{zoom} open"] = page.evaluate(OVERFLOW_JS)
    ctx.close()

    for key in ("console_errors", "failed_requests"):
        findings[key] = sorted(set(findings[key]))
    (out / "manifest.json").write_text(json.dumps(manifest, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    return manifest


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--base", required=True, help="address of the served site, with its base path")
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("pages", nargs="+", help="page paths such as /sections/24-evaluations/graders.html")
    args = ap.parse_args()
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for path in args.pages:
            m = capture(browser, args.base, path, args.out / slug(path))
            f = m["findings"]
            over = sum(len(v) for v in f["overflow"].values())
            print(
                f"{slug(path)}: status {f['status']}, {m['screen_count_closed']} screens closed, "
                f"{m['screen_count_open']} open, {len(m['sections'])} sections, {m['blocks_opened']} blocks, "
                f"{len(f['console_errors'])} console errors, {len(f['failed_requests'])} failed requests, "
                f"{len(f['broken_images'])} broken images, {len(f['raw_markup'])} raw markup, {over} overflow findings",
                flush=True,
            )
        browser.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
