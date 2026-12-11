"""Drive the built site in headless Chromium and report what a visitor would see go wrong.

Checks (each prints one summary line and exits 1 on any finding):
  deck   every slide and fragment of the loop talk deck, reached by the arrow key
  pages  every page in _data/pages.yml, reached by clicking each page's Next link
  talk   every stop of _data/loop_talk.yml in present mode, reached by the arrow key
  zoom   the landing, the talk page, two wide-table pages, every talk stop in present mode and
         the deck at 100, 150, 200 and 250 percent browser zoom

Host commands (they need Docker, so they never run inside a trial):
  digest <src>      the digest of the files Jekyll reads in <src>
  build <src>...    build each <src> with the GitHub Pages image into the cache, keyed by that digest

A check finds the build for the tree it runs in by that digest, so a trial reads the site built
from exactly its own files. Run scripts/browser_setup.sh once per machine first.

Every command first prunes the cache: it keeps 8 site builds (four gates running at once, each
with a base and a head build), the builds of the trees it runs on first and then the most recently
used others, and the 2 newest screenshot sets per check, and deletes older ones oldest first. It
never deletes a build used in the last hour or one a running check holds: `build` and every check
mark a build as used, and a check holds a shared lock on its build until it exits. A read-only
cache, as inside a trial, is left as it is.

The deck, pages and zoom checks drive each window size or zoom level in its own browser at the same
time; BROWSER_CHECK_WORKERS caps how many run at once (1 runs them one after another). The pages
check also splits each size's walk into BROWSER_CHECK_PAGE_CHUNKS parts (default 2): each part
opens its first page directly, clicks Next through its own pages and checks that the last Next
lands on the first page of the following part, so every Next link is still followed once.
"""

from __future__ import annotations

import argparse
import fcntl
import functools
import hashlib
import http.server
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime
from pathlib import Path

BASEURL = "ai-harness-engineering"
SIZES = ((1920, 1080), (1280, 720))
PAGES_IMAGE = "ghcr.io/actions/jekyll-build-pages:latest"
PAGES_PLUGINS = [
    "jekyll-remote-theme",
    "jekyll-redirect-from",
    "jekyll-default-layout",
    "jekyll-optional-front-matter",
    "jekyll-relative-links",
    "jekyll-titles-from-headings",
    "jekyll-readme-index",
]
GHOST_WAIT_MS = 300
MIN_SLIDES = 20
MIN_PAGES = 100
MIN_STOPS = 10
MAX_POINTS = 4
MIN_TITLE_PX = 40
MIN_VISUAL_SHARE = 0.3
CHECKS = ("deck", "pages", "talk", "zoom")
KEEP_BUILDS = 8
BUILD_GRACE_S = 3600
KEEP_SHOTS = 2
BUILD_NAME = re.compile(r"[0-9a-f]{64}")
SHOTS_NAME = re.compile(r"\d{8}T\d{6}Z-[0-9a-f]{12}")


def cache_root() -> Path:
    return Path(sys.prefix).resolve().parent


def mark_used(build: Path) -> None:
    try:
        os.utime(build)
    except OSError:
        pass


def hold(build: Path) -> int | None:
    try:
        fd = os.open(build, os.O_RDONLY | os.O_DIRECTORY)
    except OSError:
        return None
    fcntl.flock(fd, fcntl.LOCK_SH)
    return fd


def claim(build: Path) -> int | None:
    try:
        fd = os.open(build, os.O_RDONLY | os.O_DIRECTORY)
    except OSError:
        return None
    try:
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        os.close(fd)
        return None
    return fd


def prune_dir(
    parent: Path,
    name: re.Pattern[str],
    keep: int,
    current: frozenset[str] = frozenset(),
    grace_s: float = 0,
    locked: bool = False,
) -> list[Path]:
    if not parent.is_dir() or parent.is_symlink():
        return []
    entries = [
        p
        for p in parent.iterdir()
        if name.fullmatch(p.name)
        and p.name not in current
        and p.is_dir()
        and not p.is_symlink()
    ]
    entries.sort(key=lambda p: p.stat().st_mtime, reverse=True)
    cutoff = time.time() - grace_s
    removed = []
    for old in reversed(entries[max(0, keep - len(current)) :]):
        if old.resolve().parent != parent.resolve():
            continue
        if grace_s and old.stat().st_mtime > cutoff:
            continue
        fd = claim(old) if locked else None
        if locked and fd is None:
            continue
        try:
            shutil.rmtree(old)
        except OSError:
            break
        finally:
            if fd is not None:
                os.close(fd)
        removed.append(old)
    return removed


def prune(root: Path, current: list[str]) -> list[Path]:
    root = root.resolve()
    removed = prune_dir(
        root / "site-builds",
        BUILD_NAME,
        KEEP_BUILDS,
        frozenset(current),
        grace_s=BUILD_GRACE_S,
        locked=True,
    )
    for check in CHECKS:
        removed += prune_dir(root / "shots" / check, SHOTS_NAME, KEEP_SHOTS)
    return removed


def jekyll_excludes(src: Path) -> set[str]:
    text = (src / "_config.yml").read_text(encoding="utf-8")
    found: set[str] = set()
    inside = False
    for line in text.splitlines():
        if re.match(r"^exclude:\s*$", line):
            inside = True
            continue
        if inside:
            m = re.match(r"^\s+-\s+[\"']?([^\"'#]+?)[\"']?\s*$", line)
            if m:
                found.add(m.group(1).strip().rstrip("/"))
            elif line.strip() and not line.startswith((" ", "\t")):
                inside = False
    return found


def site_files(src: Path) -> list[Path]:
    excluded = jekyll_excludes(src)
    files = []
    for path in sorted(src.rglob("*")):
        rel = path.relative_to(src)
        if any(part.startswith((".", "_site")) for part in rel.parts):
            continue
        if rel.parts[0] in excluded or str(rel) in excluded:
            continue
        if path.is_file() and not path.is_symlink():
            files.append(path)
    return files


def digest(src: Path) -> str:
    h = hashlib.sha256()
    for path in site_files(src):
        rel = path.relative_to(src).as_posix().encode()
        h.update(len(rel).to_bytes(4, "big") + rel)
        data = path.read_bytes()
        h.update(len(data).to_bytes(8, "big") + data)
    return h.hexdigest()


def build(src: Path) -> Path:
    key = digest(src)
    out = cache_root() / "site-builds" / key
    if (out / BASEURL / "index.html").is_file():
        mark_used(out)
        return out
    work = Path(tempfile.mkdtemp(prefix="site-build-"))
    try:
        tree = work / "src"
        for path in site_files(src):
            dest = tree / path.relative_to(src)
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(path, dest)
        (work / "plugins.yml").write_text(
            "plugins:\n" + "".join(f"  - {p}\n" for p in PAGES_PLUGINS),
            encoding="utf-8",
        )
        site = work / "site"
        site.mkdir()
        script = (
            'export PATH=$(ruby -e "print Gem.bindir"):$PATH; '
            "jekyll build --source /srv --config /srv/_config.yml,/cfg/plugins.yml "
            f"--destination /out/{BASEURL} --baseurl /{BASEURL}"
        )
        cmd = [
            "docker",
            "run",
            "--rm",
            "-v",
            f"{tree}:/srv:ro",
            "-v",
            f"{site}:/out",
            "-v",
            f"{work / 'plugins.yml'}:/cfg/plugins.yml:ro",
            "-w",
            "/tmp",
            "--user",
            f"{os.getuid()}:{os.getgid()}",
            "-e",
            "HOME=/tmp",
            "--entrypoint",
            "bash",
            PAGES_IMAGE,
            "-lc",
            script,
        ]
        done = subprocess.run(
            cmd, check=False, capture_output=True, text=True, timeout=900
        )
        if done.returncode != 0 or not (site / BASEURL / "index.html").is_file():
            sys.stderr.write(done.stdout[-4000:] + done.stderr[-4000:])
            raise SystemExit(f"build failed for {src}")
        out.parent.mkdir(parents=True, exist_ok=True)
        staged = out.parent / f".{key}.part"
        shutil.copytree(site, staged)
        staged.rename(out)
        return out
    finally:
        shutil.rmtree(work)


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args) -> None:
        pass


class Server(http.server.ThreadingHTTPServer):
    request_queue_size = 256
    daemon_threads = True


class Session:
    def __init__(self, check: str, src: Path) -> None:
        key = digest(src)
        self.root = cache_root() / "site-builds" / key
        self.lock = hold(self.root)
        if self.lock is None or not (self.root / BASEURL / "index.html").is_file():
            print(
                f"{check}: no build for this tree (digest {key[:12]}); run "
                "`site-browser-python scripts/browser_check.py build .` first"
            )
            raise SystemExit(2)
        mark_used(self.root)
        stamp = datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ")
        self.shots = cache_root() / "shots" / check / f"{stamp}-{key[:12]}"
        self.shots.mkdir(parents=True, exist_ok=True)
        handler = functools.partial(Quiet, directory=str(self.root))
        self.server = Server(("127.0.0.1", 0), handler)
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.origin = f"http://127.0.0.1:{self.server.server_address[1]}"
        self.base = f"{self.origin}/{BASEURL}"
        self.findings: list[str] = []
        self.check = check
        self.guard = threading.Lock()

    def find(self, where: str, what: str) -> None:
        line = f"{where}: {what}"
        with self.guard:
            self.findings.append(line)
            print(line, flush=True)

    def fan_out(self, run, items) -> list:
        from playwright.sync_api import sync_playwright

        def one(item):
            with sync_playwright() as p:
                browser = launch(p)
                try:
                    return run(browser, item)
                finally:
                    browser.close()

        workers = max(
            1, min(len(items), int(os.environ.get("BROWSER_CHECK_WORKERS", len(items))))
        )
        with ThreadPoolExecutor(max_workers=workers) as pool:
            return list(pool.map(one, items))

    def watch(self, page, where) -> None:
        def console(msg) -> None:
            if msg.type == "error" and not msg.text.startswith(
                "Failed to load resource"
            ):
                self.find(where(), f"console error: {msg.text[:200]}")

        def failed(req) -> None:
            if req.url.startswith(self.origin):
                self.find(where(), f"request failed: {req.url[len(self.origin) :]}")
            else:
                print(
                    f"{where()}: note, outside request failed: {req.url[:120]} ({req.failure})",
                    flush=True,
                )

        def response(resp) -> None:
            if resp.url.startswith(self.origin) and resp.status >= 400:
                self.find(
                    where(), f"HTTP {resp.status}: {resp.url[len(self.origin) :]}"
                )

        page.route(
            "**/assets/js/search-data.json",
            lambda route: route.fulfill(
                status=200, content_type="application/json", body="{}"
            ),
        )
        page.on("console", console)
        page.on(
            "pageerror",
            lambda exc: self.find(where(), f"script error: {str(exc)[:200]}"),
        )
        page.on("requestfailed", failed)
        page.on("response", response)

    def broken_images(self, page, where: str, scope: str = "body") -> None:
        bad = page.evaluate(
            """scope => Array.from(document.querySelectorAll(scope + ' img'))
                .filter(i => !i.complete || i.naturalWidth === 0).map(i => i.getAttribute('src'))""",
            scope,
        )
        for src in bad:
            self.find(where, f"broken image: {src}")

    def close(self, summary: str) -> int:
        self.server.shutdown()
        print(f"screenshots: {self.shots}")
        print(f"{summary}, {len(self.findings)} findings")
        return 1 if self.findings else 0


def launch(p):
    os.environ.setdefault("TMPDIR", os.environ.get("HOME", "/tmp"))
    return p.chromium.launch(args=["--disable-dev-shm-usage", "--no-sandbox"])


def settle(page) -> None:
    page.wait_for_load_state("load")
    page.evaluate("() => document.fonts ? document.fonts.ready : null")


def navigate(page, act) -> bool:
    from playwright.sync_api import TimeoutError as PlaywrightTimeout

    try:
        with page.expect_navigation(timeout=10000):
            act()
    except PlaywrightTimeout:
        return False
    settle(page)
    return True


DECK_STATE = """() => {
  const cur = Reveal.getCurrentSlide();
  const idx = Reveal.getIndices();
  const visible = Array.from(document.querySelectorAll('.reveal .slides > section')).filter(s => {
    const cs = getComputedStyle(s);
    return cs.display !== 'none' && cs.visibility !== 'hidden' && parseFloat(cs.opacity) > 0.02 && s !== cur;
  }).map(s => s.id || '(no id)');
  const box = cur.getBoundingClientRect();
  const out = [];
  cur.querySelectorAll('*').forEach(e => {
    if (e.closest('aside.notes') || e.closest('.fragment:not(.visible)')) return;
    const r = e.getBoundingClientRect();
    if (r.width === 0 || r.height === 0) return;
    if (r.bottom > box.bottom + 2 || r.right > box.right + 2 || r.left < box.left - 2 || r.top < box.top - 2) {
      out.push((e.tagName + ' ' + (e.textContent || '').trim().slice(0, 40)).trim());
    }
  });
  return {id: cur.id, h: idx.h, f: idx.f === undefined ? -1 : idx.f, total: Reveal.getTotalSlides(),
          last: Reveal.isLastSlide() && Reveal.availableFragments().next === false,
          others: visible, overflow: out.slice(0, 3)};
}"""


def check_deck(src: Path) -> int:
    s = Session("deck", src)
    order = re.findall(
        r'<!--\s*\.slide:\s*id="([^"]+)"',
        (src / "talk/loop-engineering/slides/slides.md").read_text(encoding="utf-8"),
    )

    def one_size(browser, size) -> int:
        w, h = size
        page = browser.new_page(viewport={"width": w, "height": h})
        state = {"where": f"{w}x{h} start"}
        s.watch(page, lambda st=state: st["where"])
        page.goto(f"{s.base}/talk/loop-engineering/slides/")
        settle(page)
        page.wait_for_function("() => window.Reveal && Reveal.isReady()")
        page.wait_for_timeout(500)
        seen: list[str] = []
        step = 0
        while True:
            st = page.evaluate(DECK_STATE)
            state["where"] = f"{w}x{h} slide {st['h'] + 1} #{st['id']}"
            if not seen or seen[-1] != st["id"]:
                seen.append(st["id"])
                s.broken_images(
                    page, state["where"], ".reveal .slides > section.present"
                )
            if st["others"]:
                s.find(
                    state["where"],
                    f"another slide still visible: {', '.join(st['others'])}",
                )
            for item in st["overflow"]:
                s.find(state["where"], f"content outside the slide: {item}")
            page.screenshot(
                path=str(s.shots / f"{w}x{h}-{step:03d}-{st['id']}-f{st['f'] + 1}.png")
            )
            if st["last"]:
                break
            before = (st["h"], st["f"])
            page.keyboard.press("ArrowRight")
            page.wait_for_timeout(GHOST_WAIT_MS)
            after = page.evaluate(
                "() => { const i = Reveal.getIndices(); return [i.h, i.f === undefined ? -1 : i.f]; }"
            )
            if tuple(after) <= before:
                s.find(state["where"], "the Right arrow did not move forward")
                break
            step += 1
            if step > 400:
                s.find(
                    state["where"],
                    "more than 400 steps without reaching the last slide",
                )
                break
        if seen != order:
            s.find(
                f"{w}x{h}",
                f"slides reached in order {len(seen)}, deck has {len(order)}; "
                f"first difference at {next((i for i, (a, b) in enumerate(zip(seen, order)) if a != b), min(len(seen), len(order)))}",
            )
        page.close()
        return len(seen)

    visited = max(s.fan_out(one_size, list(SIZES)))
    if visited < MIN_SLIDES:
        s.find("deck", f"only {visited} slides reached, expected at least {MIN_SLIDES}")
    return s.close(f"browser deck: {visited} slides, {len(SIZES)} sizes")


def norm(url: str) -> str:
    url = url.split("#")[0].split("?")[0]
    if url.endswith("/index.html"):
        url = url[: -len("index.html")]
    return url


def load_yaml(path: Path):
    import yaml

    return yaml.safe_load(path.read_text(encoding="utf-8"))


PAGE_STATE = """() => {
  const doc = document.documentElement;
  const wide = [];
  if (doc.scrollWidth > window.innerWidth + 1) {
    document.querySelectorAll('.main-content *').forEach(e => {
      const r = e.getBoundingClientRect();
      if (r.right > window.innerWidth + 1 && wide.length < 2) wide.push(e.tagName + ' ' + (e.textContent || '').trim().slice(0, 40));
    });
  }
  const h1 = document.querySelector('.main-content h1');
  return {scroll: doc.scrollWidth, inner: window.innerWidth, wide: wide, h1: h1 ? h1.textContent.trim() : '',
          next: !!document.querySelector('.page-nav a[rel=next]')};
}"""


def check_pages(src: Path) -> int:
    s = Session("pages", src)
    entries = load_yaml(src / "_data/pages.yml") or []
    urls = [e["url"] for e in entries if isinstance(e, dict) and e.get("url")]
    chunks = max(1, int(os.environ.get("BROWSER_CHECK_PAGE_CHUNKS", "2")))
    step = max(1, -(-len(urls) // chunks))
    parts = [
        (size, a, min(a + step, len(urls)))
        for size in SIZES
        for a in range(0, len(urls), step)
    ]

    def one_part(browser, part) -> tuple[int, bool]:
        (w, h), a, b = part
        page = browser.new_page(viewport={"width": w, "height": h})
        state = {"where": f"{w}x{h} start"}
        s.watch(page, lambda st=state: st["where"])
        page.goto(s.base + urls[a])
        settle(page)
        count = 0
        done = False
        for i in range(a, len(urls)):
            want = urls[i]
            state["where"] = f"{w}x{h} {want}"
            got = (
                norm(page.url[len(s.base) :])
                if page.url.startswith(s.base)
                else page.url
            )
            if got != norm(want):
                s.find(state["where"], f"navigation arrived at {got}")
                break
            if i == b:
                done = True
                break
            count += 1
            st = page.evaluate(PAGE_STATE)
            if not st["h1"]:
                s.find(state["where"], "no page heading")
            if st["scroll"] > st["inner"] + 1:
                s.find(
                    state["where"],
                    f"page is {st['scroll']}px wide in a {st['inner']}px window: {'; '.join(st['wide'])}",
                )
            s.broken_images(page, state["where"], ".main-content")
            page.screenshot(
                path=str(
                    s.shots
                    / f"{w}x{h}-{i:03d}-{want.strip('/').replace('/', '_') or 'index'}.png"
                )
            )
            if i == len(urls) - 1:
                done = True
                break
            if not st["next"]:
                s.find(state["where"], "no Next link")
                break
            if not navigate(
                page,
                lambda pg=page: pg.locator(".page-nav a[rel=next]").first.click(),
            ):
                s.find(state["where"], "clicking Next did not open a page")
                break
        if w == SIZES[0][0] and b == len(urls):
            state["where"] = f"{w}x{h} table of contents"
            page.goto(s.base + urls[-1])
            settle(page)
            if not navigate(
                page, lambda pg=page: pg.locator(".page-nav-toc a").first.click()
            ):
                s.find(state["where"], "the Table of contents link did not open a page")
            elif not page.evaluate("() => !!document.getElementById('contents')"):
                s.find(
                    state["where"],
                    f"the Table of contents link arrived at {page.url[len(s.origin) :]} with no #contents",
                )
        page.close()
        return count, done

    results = dict(zip(parts, s.fan_out(one_part, parts)))
    reached = 0
    for size in SIZES:
        walked = 0
        for part in [q for q in parts if q[0] == size]:
            count, done = results[part]
            walked += count
            if not done:
                break
        reached = max(reached, walked)
    if reached < MIN_PAGES:
        s.find("pages", f"only {reached} pages reached, expected at least {MIN_PAGES}")
    return s.close(f"browser pages: {reached} of {len(urls)} pages, {len(SIZES)} sizes")


TALK_STATE = """() => {
  const card = document.querySelector('.talk-card');
  const bar = document.querySelector('.talk-bar');
  if (!card) return {card: false};
  const cs = getComputedStyle(card);
  const title = card.querySelector('.talk-card-title');
  const img = card.querySelector('.talk-card-figure img');
  const pts = Array.from(card.querySelectorAll('.talk-card-points li'));
  const barTop = bar ? bar.getBoundingClientRect().top : window.innerHeight;
  const cut = [];
  card.querySelectorAll('.talk-card-title, .talk-card-points li, .talk-card-figure img, .talk-card-figure figcaption').forEach(e => {
    const r = e.getBoundingClientRect();
    if (r.bottom > barTop + 1 || r.right > window.innerWidth + 1 || r.top < 0) cut.push(e.tagName + ' ' + (e.textContent || e.getAttribute('src') || '').trim().slice(0, 40));
  });
  const ir = img ? img.getBoundingClientRect() : null;
  return {card: cs.display !== 'none', present: document.documentElement.classList.contains('present'),
          sidebar: (() => { const sb = document.querySelector('.side-bar'); return !!sb && getComputedStyle(sb).display !== 'none'; })(),
          title: title ? parseFloat(getComputedStyle(title).fontSize) : 0,
          points: pts.length, img: !!img && img.complete && img.naturalWidth > 0,
          imgShare: ir ? ir.width / window.innerWidth : 0, cut: cut};
}"""


def check_talk(src: Path) -> int:
    from playwright.sync_api import sync_playwright

    s = Session("talk", src)
    talk = load_yaml(src / "_data/loop_talk.yml") or {}
    stops = [
        st["url"]
        for st in (talk.get("stops") or [])
        if isinstance(st, dict) and st.get("url")
    ]
    reached = 0
    with sync_playwright() as p:
        browser = launch(p)
        w, h = SIZES[0]
        page = browser.new_page(viewport={"width": w, "height": h})
        state = {"where": "start"}
        s.watch(page, lambda: state["where"])
        if stops:
            page.goto(s.base + stops[0] + "?present")
            settle(page)
        for i, want in enumerate(stops):
            state["where"] = f"stop {i + 1} {want}"
            got = norm(page.url[len(s.base) :])
            if got != norm(want):
                s.find(state["where"], f"the arrow key arrived at {got}")
                break
            page.wait_for_timeout(150)
            st = page.evaluate(TALK_STATE)
            if not st["card"] or not st["present"]:
                s.find(state["where"], "no present-mode card on this stop")
                break
            reached += 1
            if st["sidebar"]:
                s.find(state["where"], "the sidebar is visible in present mode")
            if st["title"] < MIN_TITLE_PX:
                s.find(
                    state["where"],
                    f"heading is {st['title']:.0f}px, under {MIN_TITLE_PX}px",
                )
            if not 1 <= st["points"] <= MAX_POINTS:
                s.find(
                    state["where"],
                    f"{st['points']} key points, expected 1 to {MAX_POINTS}",
                )
            if not st["img"]:
                s.find(state["where"], "the stop's visual did not load")
            elif st["imgShare"] < MIN_VISUAL_SHARE:
                s.find(
                    state["where"],
                    f"the visual is {st['imgShare']:.0%} of the screen width, under {MIN_VISUAL_SHARE:.0%}",
                )
            for item in st["cut"]:
                s.find(state["where"], f"does not fit one {w}x{h} screen: {item}")
            page.screenshot(
                path=str(
                    s.shots / f"{i + 1:02d}-{want.strip('/').replace('/', '_')}.png"
                )
            )
            if i == len(stops) - 1:
                break
            if not navigate(page, lambda: page.keyboard.press("ArrowRight")):
                s.find(state["where"], "the Right arrow did not open the next stop")
                break
        if reached == len(stops) and len(stops) > 1:
            state["where"] = "back"
            if not navigate(page, lambda: page.keyboard.press("ArrowLeft")):
                s.find("back", "the Left arrow did not open the stop before")
            elif norm(page.url[len(s.base) :]) != norm(stops[-2]):
                s.find("back", f"the Left arrow arrived at {page.url[len(s.origin) :]}")
            page.keyboard.press("p")
            page.wait_for_timeout(150)
            if page.evaluate(
                "() => document.documentElement.classList.contains('present')"
            ):
                s.find("toggle", "P did not leave present mode")
        browser.close()
    if reached < MIN_STOPS:
        s.find("talk", f"only {reached} stops reached, expected at least {MIN_STOPS}")
    return s.close(f"browser talk: {reached} of {len(stops)} stops")


ZOOMS = ((100, 1920, 1080), (150, 1280, 720), (200, 960, 540), (250, 768, 432))
ZOOM_PAGES = (
    "/",
    "/talk/loop-engineering/",
    "/sections/20-loop-engineering/anatomy-of-an-eval-loop.html",
    "/sections/24-evaluations/graders.html",
)
MIN_COLUMN_PX = 600
MAX_STRETCH = 0.03

ZOOM_STATE = """([stretch, minColumn]) => {
  const W = window.innerWidth, out = [];
  const say = (e, what) => { if (out.length < 8) out.push(what + ': ' + e.tagName.toLowerCase() + ' "' + (e.textContent || e.getAttribute('src') || '').trim().replace(/\\s+/g, ' ').slice(0, 40) + '"'); };
  const shown = e => { const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0 && getComputedStyle(e).visibility !== 'hidden'; };
  const scroller = e => { for (let a = e.parentElement; a && a !== document.body; a = a.parentElement) { const o = getComputedStyle(a).overflowX; if (o === 'auto' || o === 'scroll') return a; } return null; };
  const ownText = e => Array.from(e.childNodes).some(n => n.nodeType === 3 && n.textContent.trim());
  const doc = document.documentElement;
  if (doc.scrollWidth > W + 1) out.push('the page scrolls sideways: ' + doc.scrollWidth + 'px wide in a ' + W + 'px window');
  const scope = Array.from(document.querySelectorAll('.main-content, .talk-bar'));
  scope.forEach(root => root.querySelectorAll('*').forEach(e => {
    if (!shown(e)) return;
    const cs = getComputedStyle(e);
    if (ownText(e) && (cs.overflowX === 'hidden' || cs.overflowX === 'clip') && cs.textOverflow !== 'ellipsis' && e.scrollWidth > e.clientWidth + 1) say(e, 'text clipped by its box');
    if (ownText(e) && !scroller(e)) { const r = e.getBoundingClientRect(); if (r.right > W + 1 || r.left < -1) say(e, 'text outside the window'); }
    if (ownText(e) && !e.closest('code, pre, .table-wrapper')) Array.from(e.childNodes).forEach(n => {
      if (n.nodeType !== 3) return;
      const re = /[A-Za-z]{4,}/g; let m;
      while ((m = re.exec(n.textContent))) {
        const rg = document.createRange(); rg.setStart(n, m.index); rg.setEnd(n, m.index + m[0].length);
        const tops = new Set(Array.from(rg.getClientRects()).filter(r => r.width > 0).map(r => Math.round(r.top)));
        if (tops.size > 1) { say(e, 'word "' + m[0] + '" broken across lines in'); break; }
      }
    });
  }));
  document.querySelectorAll('.main-content table').forEach(t => {
    if (!shown(t)) return;
    const box = scroller(t) || t.parentElement, o = getComputedStyle(box).overflowX;
    if (t.scrollWidth > box.clientWidth + 1 && o !== 'auto' && o !== 'scroll') say(t, 'table wider than its box, which does not scroll');
    if (box.getBoundingClientRect().right > W + 1) say(t, 'table box outside the window');
  });
  document.querySelectorAll('.main-content img').forEach(i => {
    if (!shown(i) || !i.naturalWidth || !i.naturalHeight) return;
    const r = i.getBoundingClientRect(), box = scroller(i);
    if (!box && (r.right > W + 1 || r.left < -1)) say(i, 'image outside the window');
    if (getComputedStyle(i).objectFit === 'contain') return;
    const want = i.naturalWidth / i.naturalHeight, got = r.width / r.height;
    if (Math.abs(got / want - 1) > stretch) say(i, 'image stretched ' + (got / want).toFixed(2) + 'x');
  });
  const main = document.querySelector('.main-content'), side = document.querySelector('.side-bar');
  const mw = main ? main.getBoundingClientRect().width : 0;
  let column = null;
  if (side && shown(side) && main) {
    const sr = side.getBoundingClientRect(), mr = main.getBoundingClientRect();
    if (sr.right <= mr.left + 1 && sr.height > window.innerHeight / 2 && mr.width < Math.min(minColumn, 0.9 * W)) column = Math.round(mr.width);
  }
  const ci = document.documentElement.classList.contains('present') && document.querySelector('.talk-card-figure img');
  const bar = document.querySelector('.talk-bar');
  if (document.documentElement.classList.contains('present') && bar && getComputedStyle(bar).position === 'fixed' && window.scrollY === 0) {
    const top = bar.getBoundingClientRect().top;
    document.querySelectorAll('.talk-card-title, .talk-card-points li, .talk-card-figure img').forEach(e => { if (e.getBoundingClientRect().bottom > top + 1) say(e, 'card content under the talk bar'); });
  }
  const visual = ci ? ci.getBoundingClientRect().width / W : null;
  return {issues: out, column: column, main: Math.round(mw), visual: visual};
}"""

DECK_ZOOM_STATE = """i => {
  Reveal.slide(i, 0, 0);
  while (Reveal.nextFragment()) {}
  const cur = Reveal.getCurrentSlide(), box = cur.getBoundingClientRect(), out = [];
  if (document.documentElement.scrollWidth > window.innerWidth + 1) out.push('the deck scrolls sideways');
  cur.querySelectorAll('*').forEach(e => {
    if (e.closest('aside.notes')) return;
    const r = e.getBoundingClientRect();
    if (r.width === 0 || r.height === 0) return;
    if ((r.bottom > box.bottom + 2 || r.right > box.right + 2 || r.left < box.left - 2 || r.top < box.top - 2) && out.length < 3)
      out.push('content outside the slide: ' + (e.tagName + ' ' + (e.textContent || '').trim().slice(0, 40)).trim());
  });
  if (box.right > window.innerWidth + 2 || box.left < -2) out.push('the slide is wider than the window');
  return {id: cur.id, issues: out};
}"""


def check_zoom(src: Path) -> int:
    s = Session("zoom", src)
    talk = load_yaml(src / "_data/loop_talk.yml") or {}
    stops = [
        st["url"]
        for st in (talk.get("stops") or [])
        if isinstance(st, dict) and st.get("url")
    ]
    plan = [(url, "page") for url in ZOOM_PAGES] + [(url, "present") for url in stops]
    slides = len(
        re.findall(
            r'<!--\s*\.slide:\s*id="',
            (src / "talk/loop-engineering/slides/slides.md").read_text(
                encoding="utf-8"
            ),
        )
    )

    def one_level(browser, level) -> int:
        zoom, w, h = level
        views = 0
        page = browser.new_page(viewport={"width": w, "height": h})
        state = {"where": f"{zoom}%"}
        s.watch(page, lambda st=state: st["where"])
        for url, mode in plan:
            q = "?present" if mode == "present" else "?present=0"
            state["where"] = f"{zoom}% {mode} {url}"
            page.goto(s.base + url + q)
            settle(page)
            page.wait_for_timeout(150)
            if mode == "present" and not page.evaluate(
                "() => document.documentElement.classList.contains('present')"
            ):
                s.find(state["where"], "present mode did not turn on")
                continue
            st = page.evaluate(ZOOM_STATE, [MAX_STRETCH, MIN_COLUMN_PX])
            for item in st["issues"]:
                s.find(state["where"], item)
            if st["visual"] is not None and st["visual"] < MIN_VISUAL_SHARE:
                s.find(
                    state["where"],
                    f"the stop's visual is {st['visual']:.0%} of the window width, under {MIN_VISUAL_SHARE:.0%}",
                )
            if st["column"] is not None:
                s.find(
                    state["where"],
                    f"the sidebar squeezes the page to {st['column']}px instead of collapsing",
                )
            s.broken_images(page, state["where"], ".main-content")
            name = url.strip("/").replace("/", "_") or "index"
            page.screenshot(
                path=str(s.shots / f"{zoom:03d}-{mode}-{name}.png"),
                full_page=True,
            )
            views += 1
        state["where"] = f"{zoom}% deck"
        page.goto(f"{s.base}/talk/loop-engineering/slides/")
        settle(page)
        page.wait_for_function("() => window.Reveal && Reveal.isReady()")
        page.wait_for_timeout(300)
        total = page.evaluate("() => Reveal.getTotalSlides()")
        if total < MIN_SLIDES:
            s.find(
                state["where"],
                f"the deck shows {total} slides, expected at least {MIN_SLIDES}",
            )
        elif total != slides:
            s.find(
                state["where"],
                f"the deck shows {total} slides, slides.md has {slides}",
            )
        for i in range(total):
            st = page.evaluate(DECK_ZOOM_STATE, i)
            state["where"] = f"{zoom}% deck slide {i + 1} #{st['id']}"
            for item in st["issues"]:
                s.find(state["where"], item)
            page.screenshot(
                path=str(s.shots / f"{zoom:03d}-deck-{i + 1:02d}-{st['id']}.png")
            )
        views += 1
        page.close()
        return views

    views = sum(s.fan_out(one_level, list(ZOOMS)))
    if not stops:
        s.find("zoom", "no talk stops in _data/loop_talk.yml")
    if views < len(ZOOMS) * (len(plan) + 1):
        s.find("zoom", f"only {views} views checked")
    return s.close(f"browser zoom: {views} views at {len(ZOOMS)} zoom levels")


def enter_venv() -> None:
    exe = Path(sys.executable)
    if sys.prefix != sys.base_prefix or not exe.is_symlink():
        return
    target = Path(os.path.abspath(exe.parent / os.readlink(exe)))
    if (target.parent.parent / "pyvenv.cfg").is_file():
        os.execv(str(target), [str(target), *sys.orig_argv[1:]])


def main() -> int:
    enter_venv()
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    ap.add_argument("command", choices=[*CHECKS, "digest", "build"])
    ap.add_argument("src", nargs="*", default=["."])
    args = ap.parse_args()
    srcs = [Path(s).resolve() for s in args.src]
    if args.command != "build" and len(srcs) > 1:
        ap.error(f"{args.command} takes one tree")
    keys = [digest(s) for s in srcs]
    for old in prune(cache_root(), keys):
        print(f"pruned: {old}", file=sys.stderr)
    src = srcs[0]
    if args.command == "digest":
        print(keys[0])
        return 0
    if args.command == "build":
        for tree in srcs:
            start = time.monotonic()
            out = build(tree)
            print(f"build: {out} ({time.monotonic() - start:.0f}s)")
        return 0
    os.environ.setdefault(
        "PLAYWRIGHT_BROWSERS_PATH", str(Path(sys.prefix) / "browsers")
    )
    return {
        "deck": check_deck,
        "pages": check_pages,
        "talk": check_talk,
        "zoom": check_zoom,
    }[args.command](src)


if __name__ == "__main__":
    sys.exit(main())
