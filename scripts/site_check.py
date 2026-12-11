#!/usr/bin/env python3
from __future__ import annotations

import argparse
import html
import json
import posixpath
import re
import statistics
import sys
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path

PAGE_DIRS = ("sections", "talk", "loop-visualization")
REQUIRED_KEYS = ("title", "nav_order", "last_updated")
DATE = re.compile(r"\d{4}-\d{2}-\d{2}")
DECK = Path("talk/loop-engineering/slides/slides.md")
DECK_PAGE = Path("talk/loop-engineering/index.md")
DECK_NAV = Path("_data/loop_slides.yml")
SCENARIO = Path("viz/loop/src/scenario.json")
VIZ_APP = Path("loop-visualization/app/index.html")
INCLUDES = Path("_includes")
VENDOR = Path("talk/loop-engineering/slides/vendor")
DECK_MEAN_LIMIT = 40
PROSE_MEAN_LIMIT = 20
SLIDE_RANGE = (20, 36)
BACKUP_PREFIX = "backup-"
SOURCES_FILE = Path("docs/research/sources-verified.md")
SOURCE_GLOBS = (
    "sections/20-*/**/*.md",
    "sections/21-*/**/*.md",
    "sections/22-*/**/*.md",
    "sections/23-*/**/*.md",
    "sections/24-*/**/*.md",
    "talk/loop-engineering/**/*.md",
)
TEXT_GLOBS = (
    "sections/**/*.md",
    "sections/**/*.html",
    "talk/**/*.md",
    "talk/**/*.html",
    "loop-visualization/*.md",
    "_includes/*.html",
    "_data/*.yml",
    "README.md",
)

REF_DEF = re.compile(r"^\s{0,3}\[[^\]]+\]:\s*<?([^\s>]+)>?")
RELATIVE_URL = re.compile(r"""['"](/[^'"]*)['"]\s*\|\s*relative_url""")
LINK_TAG = re.compile(r"\{%-?\s*link\s+(\S+?)\s*-?%\}")
HTML_ATTR = re.compile(r"""(?<![\w:.-])(?:href|src)\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s"'>]+))""", re.IGNORECASE)
PLACEHOLDER_UPPER = re.compile(r"\b(?:FILL|TODO|TBD|FIXME|XXX)\b|\b[Ll]orem\b")
LOCAL_PATH = re.compile(r"(?<![\w/.~-])/(?:home|Users|data)/|\b(?i:file):(?://(?i:localhost))?/+(?:home|Users|data)/")
EMAIL = re.compile(r"[\w.%+-]+@(?:[\w-]+(?:\.[\w-]+)*\.[^\W\d_]{2,}|\[[^\]\s]+\])")
URL = re.compile(r"https://[^\s\"'<>\]`|]+", re.IGNORECASE)
SLIDE_ID = re.compile(r"<!--\s*\.slide:[^>]*\bid=\"([^\"]+)\"[^>]*-->")
SLIDE_REF = re.compile(r"#/([^\s)\]\"'<>`{}|]+)")
NAV_KEY = re.compile(r"(?:^|[\s{,])id\s*:\s*")
QUOTED_ID_KEY = re.compile(r"""(^|[\s{,])(["'])id\2(\s*:)""")
YAML_ESCAPE = re.compile(r"\\(x[0-9a-fA-F]{2}|u[0-9a-fA-F]{4}|U[0-9a-fA-F]{8}|.)", re.DOTALL)
YAML_ESCAPES = {
    "0": "\0", "a": "\a", "b": "\b", "t": "\t", "\t": "\t", "n": "\n", "v": "\v", "f": "\f", "r": "\r",
    "e": "\x1b", " ": " ", '"': '"', "/": "/", "\\": "\\", "N": "\x85", "_": "\xa0", "L": "\u2028", "P": "\u2029",
}
NAV_VALUE = re.compile(r"""("[^"]*"|'[^']*'|[^\s,}]+)""")
NULLS = ("", "~", "null", "Null", "NULL")
FENCE = re.compile(r"^\s*(`{3,}|~{3,})")
COMMENT = re.compile(r"<!--.*?(?:-->|\Z)", re.DOTALL)
TAG = re.compile(r"<[^>]+>")
SVG = re.compile(r"<svg\b.*?</svg>", re.DOTALL)
HTML_CODE = re.compile(r"<(code|pre)\b[^>]*>.*?</\1\s*>", re.DOTALL | re.IGNORECASE)
SCHEME = re.compile(r"[a-z][a-z0-9+.-]*:", re.IGNORECASE)
TABLE_RULE = re.compile(r"^\s*\|?\s*:?-{3,}:?\s*(?:\|\s*:?-{3,}:?\s*)*\|?\s*$")
SENTENCE_END = re.compile(r"(?<=[.!?])\s+(?=[A-Z0-9\"'(])")


@dataclass
class Page:
    path: Path
    meta: dict[str, str]
    lines: dict[str, int]
    redirects: list[str] = field(default_factory=list)
    url: str = ""


def rel(path: Path) -> str:
    return path.as_posix()


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def front_matter(text: str) -> tuple[dict[str, str], dict[str, int], list[str]] | None:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    meta: dict[str, str] = {}
    where: dict[str, int] = {}
    redirects: list[str] = []
    current = ""
    for number, line in enumerate(lines[1:], start=2):
        if line.strip() == "---":
            return meta, where, redirects
        if line[:1] not in (" ", "-") and ":" in line:
            key, _, value = line.partition(":")
            current = yaml_scalar(key.strip())
            value = strip_yaml_comment(value).strip()
            meta[current] = "" if value in NULLS else yaml_scalar(value)
            where[current] = number
        elif current == "redirect_from" and line.strip().startswith("- "):
            redirects.append(line.strip()[2:].strip().strip("\"'"))
    return None


def page_url(path: Path, meta: dict[str, str]) -> str:
    if meta.get("permalink"):
        return meta["permalink"]
    url = "/" + rel(path)
    for suffix in ("index.md", "index.html"):
        if url.endswith("/" + suffix):
            return url[: -len(suffix)]
    if url.endswith(".md"):
        url = url[:-3] + ".html"
    return url


def vendored(path: Path) -> bool:
    return path == VENDOR or VENDOR in path.parents


def page_files() -> list[Path]:
    files = []
    for top in PAGE_DIRS:
        for path in sorted(Path(top).rglob("*")):
            if path.is_file() and path.suffix in (".md", ".html") and not vendored(path):
                files.append(path)
    return files


def collect_pages() -> list[Page]:
    pages = []
    for path in page_files():
        if path == DECK:
            continue
        parsed = front_matter(read(path))
        if parsed is not None:
            meta, where, redirects = parsed
            page = Page(path, meta, where, redirects)
            page.url = page_url(path, meta)
            pages.append(page)
    return pages


def missing_front_matter() -> list[str]:
    findings = []
    for path in page_files():
        if path == DECK:
            continue
        text = read(path)
        if front_matter(text) is not None:
            continue
        if text.splitlines()[:1] and text.splitlines()[0].strip() == "---":
            findings.append(f"{rel(path)}:1: front matter is not closed")
        elif path.suffix == ".md":
            findings.append(f"{rel(path)}:1: page has no front matter")
    return findings


def site_urls(pages: list[Page]) -> set[str]:
    urls = set()
    for page in pages:
        urls.add(page.url)
        urls.update(page.redirects)
    return urls


def resolves(site_path: str, urls: set[str]) -> bool:
    target = site_path.split("#", 1)[0].split("?", 1)[0]
    if not target:
        return True
    if target in urls or target.rstrip("/") + "/" in urls:
        return True
    disk = Path(target.lstrip("/"))
    if not inside_repo(disk):
        return False
    if target.endswith("/"):
        return any((disk / name).is_file() for name in ("index.html", "index.md"))
    return disk.is_file() or (disk / "index.html").is_file()


def inside_repo(path: Path) -> bool:
    return path.resolve().is_relative_to(Path.cwd().resolve())


def strip_yaml_comment(line: str) -> str:
    quote = ""
    skip = False
    for index, char in enumerate(line):
        if skip:
            skip = False
        elif quote == '"' and char == "\\" or quote == "'" and char == "'" and line.startswith("'", index + 1):
            skip = True
        elif quote:
            if char == quote:
                quote = ""
        elif char in "\"'" and (index == 0 or line[index - 1] in " \t:,[{"):
            quote = char
        elif char == "#" and (index == 0 or line[index - 1] in " \t"):
            return line[:index]
    return line


def yaml_escape(found: re.Match[str]) -> str:
    code = found.group(1)
    if len(code) > 1:
        return chr(int(code[1:], 16))
    return YAML_ESCAPES.get(code, found.group(0))


def yaml_scalar(raw: str) -> str:
    value = raw.strip()
    if len(value) >= 2 and value[0] == value[-1] == '"':
        return YAML_ESCAPE.sub(yaml_escape, value[1:-1])
    if len(value) >= 2 and value[0] == value[-1] == "'":
        return value[1:-1].replace("''", "'")
    return value


def pages_yml_entries() -> list[tuple[int, str | None]]:
    source = Path("_data/pages.yml")
    if not source.is_file():
        return []
    items: list[list] = []
    for number, raw in enumerate(read(source).splitlines(), start=1):
        line = strip_yaml_comment(raw).rstrip()
        if not line.strip():
            continue
        item = re.match(r"-(?:\s+(.*))?$", line)
        if item:
            items.append([number, None])
            body = item.group(1) or ""
        elif items and line[:1].isspace():
            body = line.strip()
        else:
            continue
        if items[-1][1] is not None:
            continue
        found = re.search(r"""(?:^|[{,\s])url\s*:\s*("[^"]*"|'[^']*'|[^,}\s]+)""", body)
        if found:
            items[-1] = [number, yaml_scalar(found.group(1))]
    return [(number, url) for number, url in items]


def check_pages() -> list[str]:
    findings = missing_front_matter()
    pages = collect_pages()
    titles = {page.meta.get("title") for page in pages}
    for page in pages:
        for key in REQUIRED_KEYS:
            if not page.meta.get(key, "").strip():
                findings.append(f"{rel(page.path)}:1: front matter has no {key}")
        updated = page.meta.get("last_updated", "")
        if updated and not DATE.fullmatch(updated):
            line = page.lines.get("last_updated", 1)
            findings.append(f"{rel(page.path)}:{line}: last_updated is not YYYY-MM-DD: {updated}")
        parent = page.meta.get("parent")
        if parent and parent not in titles:
            line = page.lines.get("parent", 1)
            findings.append(f"{rel(page.path)}:{line}: parent has no page titled {parent!r}")
    entries = pages_yml_entries()
    for number, url in entries:
        if url is None:
            findings.append(f"_data/pages.yml:{number}: entry has no url")
    entries = [(number, url) for number, url in entries if url is not None]
    listed = {url for _, url in entries}
    by_url = {page.url: page for page in pages}
    for page in pages:
        if page.path.suffix == ".md" and page.url not in listed:
            findings.append(f"{rel(page.path)}:1: page url {page.url} is not in _data/pages.yml")
    for number, url in entries:
        if url not in by_url:
            findings.append(f"_data/pages.yml:{number}: url {url} matches no page")
    print(f"pages: {len(pages)} pages, {len(entries)} listed, {len(findings)} findings")
    return findings


def strip_spans(line: str) -> str:
    kept = []
    index = 0
    while index < len(line):
        if line[index] != "`":
            kept.append(line[index])
            index += 1
            continue
        end = index
        while end < len(line) and line[end] == "`":
            end += 1
        run = end - index
        search = end
        close = -1
        while search < len(line):
            start = line.find("`" * run, search)
            if start == -1:
                break
            stop = start
            while stop < len(line) and line[stop] == "`":
                stop += 1
            if stop - start == run:
                close = start
                break
            search = stop
        if close == -1:
            kept.append(line[index:end])
            index = end
        else:
            kept.append("\n" * line.count("\n", index, close + run))
            index = close + run
    return "".join(kept)


def strip_code(lines: list[str]) -> list[str]:
    out: list[str] = []
    fence = ""
    block: list[str] = []

    def flush() -> None:
        if block:
            out.extend(strip_spans("\n".join(block)).split("\n"))
            block.clear()

    for line in lines:
        match = FENCE.match(line)
        if not fence:
            if match:
                flush()
                fence = match.group(1)
                out.append("")
            elif line.strip():
                block.append(line)
            else:
                flush()
                out.append(line)
            continue
        if (
            match
            and match.group(1)[0] == fence[0]
            and len(match.group(1)) >= len(fence)
            and not line.strip()[len(match.group(1)) :].strip()
        ):
            fence = ""
        out.append("")
    flush()
    return out


def link_openers(text: str) -> list[int]:
    opens: list[int] = []
    starts = []
    index = 0
    while index < len(text):
        char = text[index]
        if char == "\\":
            index += 2
            continue
        if char == "\n" and re.match(r"[ \t]*\n", text[index + 1 :]):
            opens = []
        elif char == "[":
            opens.append(index)
        elif char == "]" and opens:
            opens.pop()
            if text.startswith("(", index + 1):
                starts.append(index + 2)
        index += 1
    return starts


def md_link_targets(text: str) -> list[tuple[int, str]]:
    targets = []
    for start in link_openers(text):
        line_end = text.find("\n", start)
        line = text[: line_end if line_end != -1 else len(text)]
        index = start
        while index < len(line) and line[index] in " \t":
            index += 1
        if index < len(line) and line[index] == "<":
            close = line.find(">", index)
            if close != -1:
                targets.append((start, line[index + 1 : close]))
            continue
        depth = 0
        end = index
        while end < len(line):
            char = line[end]
            if char == "\\":
                end += 2
                continue
            if char == "(":
                depth += 1
            elif char == ")":
                if depth == 0:
                    break
                depth -= 1
            elif char.isspace():
                break
            end += 1
        if end > index:
            targets.append((start, line[index:end]))
    offset = 0
    for line in text.split("\n"):
        definition = REF_DEF.match(line)
        if definition:
            targets.append((offset, definition.group(1)))
        offset += len(line) + 1
    return targets


def link_sources() -> list[Path]:
    files = page_files()
    if INCLUDES.is_dir():
        files += sorted(p for p in INCLUDES.glob("*.html") if p.is_file())
    return files


def external(target: str) -> bool:
    return target.startswith(("{", "#", "//")) or bool(SCHEME.match(target))


def check_links() -> list[str]:
    findings = []
    pages = collect_pages()
    urls = site_urls(pages)
    url_of = {page.path: page.url for page in pages}
    checked = 0
    for path in link_sources():
        base_url = url_of.get(path, "/" + rel(path.parent) + "/")
        base_dir = base_url if base_url.endswith("/") else posixpath.dirname(base_url) + "/"
        lines = strip_code(read(path).splitlines())
        text = "\n".join(lines)
        found = md_link_targets(text) + [
            (m.start(), next(g for g in m.groups() if g is not None)) for m in HTML_ATTR.finditer(text)
        ]
        by_line: dict[int, list[str]] = {}
        for offset, target in sorted(found):
            by_line.setdefault(text.count("\n", 0, offset) + 1, []).append(target)
        liquid: dict[int, list[tuple[str, str]]] = {}
        for kind, pattern in (("url", RELATIVE_URL), ("tag", LINK_TAG)):
            for match in pattern.finditer(text):
                liquid.setdefault(text.count("\n", 0, match.start()) + 1, []).append((kind, match.group(1)))
        for number, line in enumerate(lines, start=1):
            for target in by_line.get(number, []):
                if external(target):
                    continue
                checked += 1
                if path.parent == INCLUDES:
                    if not target.startswith("/") or not resolves(target, urls):
                        findings.append(f"{rel(path)}:{number}: include link is not a resolving site path: {target}")
                    continue
                site_path = target if target.startswith("/") else posixpath.normpath(base_dir + target)
                if target.rstrip("/").endswith((".", "..")) or target.endswith("/"):
                    site_path = site_path.rstrip("/") + "/"
                plain = target.split("#", 1)[0]
                local = Path(plain.lstrip("/")) if plain.startswith("/") else path.parent / plain
                if plain and not inside_repo(local):
                    findings.append(f"{rel(path)}:{number}: link target is outside the repository: {target}")
                    continue
                beside = local.is_file() if plain else True
                if not beside and not resolves(site_path, urls):
                    findings.append(f"{rel(path)}:{number}: link target does not resolve: {target}")
            for kind, target in liquid.get(number, []):
                checked += 1
                if kind == "url" and not resolves(target, urls):
                    findings.append(f"{rel(path)}:{number}: relative_url target does not resolve: {target}")
                if kind == "tag" and not (inside_repo(Path(target)) and Path(target).is_file()):
                    findings.append(f"{rel(path)}:{number}: link tag target does not exist: {target}")
    print(f"links: {checked} links, {len(findings)} findings")
    return findings


def strip_html_code(lines: list[str]) -> list[str]:
    text = HTML_CODE.sub(lambda found: "\n" * found.group(0).count("\n"), "\n".join(lines))
    return text.split("\n")


def text_files() -> list[Path]:
    seen: list[Path] = []
    for pattern in TEXT_GLOBS:
        for path in sorted(Path(".").glob(pattern)):
            if path.is_file() and not vendored(path) and path not in seen:
                seen.append(path)
    return seen


def check_text() -> list[str]:
    findings = []
    files = text_files()
    for path in files:
        lines = read(path).splitlines()
        prose = strip_html_code(strip_code(lines))
        for number, (line, plain) in enumerate(zip(lines, prose), start=1):
            where = f"{rel(path)}:{number}"
            marker = PLACEHOLDER_UPPER.search(plain)
            if marker:
                findings.append(f"{where}: placeholder marker: {marker.group(0)}")
            if "\u2014" in html.unescape(line):
                findings.append(f"{where}: em dash")
            match = LOCAL_PATH.search(line)
            if match:
                findings.append(f"{where}: absolute local path: {match.group(0)}")
            for email in EMAIL.findall(plain):
                findings.append(f"{where}: email address: {email}")
    print(f"text: {len(files)} files, {len(findings)} findings")
    return findings


@dataclass
class Slide:
    line: int
    body: list[str]
    slide_id: str | None
    notes: str


def note_index(body: list[str]) -> int:
    for index, part in enumerate(strip_code(body)):
        if part.startswith("Note:"):
            return index
    return len(body)


def notes_state(body: list[str]) -> str:
    index = note_index(body)
    if index == len(body):
        return "absent"
    rest = "\n".join([body[index][len("Note:") :], *body[index + 1 :]])
    visible = html.unescape(TAG.sub("", COMMENT.sub("", rest)))
    shown = "".join(char for char in visible if unicodedata.category(char) != "Cf")
    return "present" if shown.strip() else "empty"


def slide_content(body: list[str]) -> list[str]:
    return body[: note_index(body)]


def deck_slides(path: Path) -> list[Slide]:
    lines = read(path).splitlines()
    chunks: list[tuple[int, list[str]]] = [(1, [])]
    in_code = [not part and line.strip() for part, line in zip(strip_code(lines), lines)]
    for index, line in enumerate(lines):
        before = lines[index - 1] if index else ""
        after = lines[index + 1] if index + 1 < len(lines) else ""
        if line.strip() == "---" and not in_code[index] and not before.strip() and not after.strip() and index:
            chunks.append((index + 2, []))
        else:
            chunks[-1][1].append(line)
    slides = []
    for start, body in chunks:
        if not any(part.strip() for part in body):
            continue
        offset = next(i for i, part in enumerate(body) if part.strip())
        found = SLIDE_ID.search("\n".join(strip_code(slide_content(body))))
        slides.append(Slide(start + offset, body, found.group(1) if found else None, notes_state(body)))
    return slides


def mask_quoted(line: str) -> str:
    out = []
    quote = ""
    skip = False
    for index, char in enumerate(line):
        if skip:
            skip = False
            out.append(" ")
        elif quote and (
            (quote == '"' and char == "\\") or (quote == "'" and char == "'" and line.startswith("'", index + 1))
        ):
            skip = True
            out.append(" ")
        elif quote:
            if char == quote:
                quote = ""
                out.append(char)
            else:
                out.append(" ")
        else:
            if char in "\"'" and (index == 0 or line[index - 1] in " \t:,[{-"):
                quote = char
            out.append(char)
    return "".join(out)


def nav_ids(line: str) -> list[str]:
    ids = []
    line = QUOTED_ID_KEY.sub(r"\1id\3", line)
    for key in NAV_KEY.finditer(mask_quoted(line)):
        value = NAV_VALUE.match(line, key.end())
        if value:
            ids.append(value.group(1))
    return ids


def check_deck() -> list[str]:
    findings = []
    if not DECK.is_file():
        print(f"deck: no {rel(DECK)}, 1 findings")
        return [f"{rel(DECK)}:1: deck file is missing"]
    slides = deck_slides(DECK)
    seen: dict[str, int] = {}
    for slide in slides:
        where = f"{rel(DECK)}:{slide.line}"
        if slide.slide_id is None:
            findings.append(f"{where}: slide has no id")
        elif slide.slide_id in seen:
            findings.append(f"{where}: slide id {slide.slide_id} repeats line {seen[slide.slide_id]}")
        else:
            seen[slide.slide_id] = slide.line
        if slide.notes == "absent":
            findings.append(f"{where}: slide has no Note: block")
        elif slide.notes == "empty":
            findings.append(f"{where}: slide has an empty Note: block")
    main = [s for s in slides if not (s.slide_id or "").startswith(BACKUP_PREFIX)]
    low, high = SLIDE_RANGE
    if not low <= len(main) <= high:
        findings.append(f"{rel(DECK)}:1: {len(main)} main slides, outside {low} to {high}")
    if DECK_PAGE.is_file():
        for number, line in enumerate(read(DECK_PAGE).splitlines(), start=1):
            for found in SLIDE_REF.findall(line):
                ref = found.rstrip(".,;:").split("/", 1)[0]
                if ref not in seen:
                    findings.append(f"{rel(DECK_PAGE)}:{number}: slide id {ref} is not in the deck")
    if DECK_NAV.is_file():
        for number, line in enumerate(read(DECK_NAV).splitlines(), start=1):
            for raw in nav_ids(strip_yaml_comment(line)):
                ref = yaml_scalar(raw)
                if ref not in seen:
                    findings.append(f"{rel(DECK_NAV)}:{number}: slide id {ref} is not in the deck")
    print(f"deck: {len(slides)} slides, {len(main)} main, {len(findings)} findings")
    return findings


def normalize(url: str) -> str:
    url = url.rstrip(".,;:")
    while url.endswith(")") and url.count("(") < url.count(")"):
        url = url[:-1].rstrip(".,;:")
    scheme, _, rest = url.partition("://")
    host, slash, path = rest.partition("/")
    return f"{scheme.lower()}://{host.lower()}{slash}{path}"


def table_cells(row: str) -> int:
    cells = re.split(r"(?<!\\)\|", row.strip())
    if cells and not cells[0].strip():
        cells = cells[1:]
    if cells and not cells[-1].strip():
        cells = cells[:-1]
    return len(cells)


def table_rows(text: str) -> list[str]:
    rows: list[str] = []
    group: list[str] = []
    for line in [*text.splitlines(), ""]:
        if line.lstrip().startswith("|"):
            group.append(line)
            continue
        width = table_cells(group[0]) if group else 0
        if len(group) >= 2 and TABLE_RULE.match(group[1]) and table_cells(group[1]) == width:
            rows.extend(row for row in group[2:] if table_cells(row) == width)
        group = []
    return rows


def check_sources() -> list[str]:
    findings = []
    verified = set()
    if SOURCES_FILE.is_file():
        verified = {normalize(u) for row in table_rows(COMMENT.sub("", read(SOURCES_FILE))) for u in URL.findall(row)}
    files: list[Path] = []
    for pattern in SOURCE_GLOBS:
        for path in sorted(Path(".").glob(pattern)):
            if path.is_file() and path not in files:
                files.append(path)
    cited = 0
    for path in files:
        for number, line in enumerate(read(path).splitlines(), start=1):
            for url in URL.findall(line):
                cited += 1
                if normalize(url) not in verified:
                    findings.append(f"{rel(path)}:{number}: source not in {rel(SOURCES_FILE)}: {normalize(url)}")
    print(f"sources: {cited} cited, {len(findings)} unverified, {len(verified)} listed")
    return findings


def reject_constant(name: str) -> None:
    raise ValueError(f"{name} is not a JSON value")


def check_steps() -> list[str]:
    findings = []
    where = rel(SCENARIO)
    steps: list = []
    if not SCENARIO.is_file():
        findings.append(f"{where}:1: scenario file is missing")
    else:
        try:
            loaded = json.loads(read(SCENARIO), parse_constant=reject_constant)
        except json.JSONDecodeError as exc:
            loaded = None
            findings.append(f"{where}:{exc.lineno}: scenario is not valid JSON: {exc.msg}")
        except ValueError as exc:
            loaded = None
            findings.append(f"{where}:1: scenario is not valid JSON: {exc}")
        if isinstance(loaded, list):
            steps = loaded
        elif loaded is not None:
            findings.append(f"{where}:1: scenario is not a list of steps")
    seen: dict[str, int] = {}
    for number, step in enumerate(steps, start=1):
        label = f"{where}: step {number}"
        if not isinstance(step, dict):
            findings.append(f"{label}: step is not an object")
            continue
        step_id = step.get("id")
        if not isinstance(step_id, str) or not step_id.strip():
            findings.append(f"{label}: step has no id")
        elif step_id in seen:
            findings.append(f"{label}: step id {step_id} repeats step {seen[step_id]}")
        else:
            seen[step_id] = number
        for key in ("phase", "caption", "happens"):
            value = step.get(key)
            if not isinstance(value, str) or not value.strip():
                findings.append(f"{label}: step has no {key} text")
        if not isinstance(step.get("state"), dict):
            findings.append(f"{label}: step has no state object")
    if SCENARIO.is_file() and not steps and not findings:
        findings.append(f"{where}:1: scenario has no steps")
    if not VIZ_APP.is_file():
        findings.append(f"{rel(VIZ_APP)}:1: built visualization page is missing")
    print(f"steps: {len(steps)} steps, {len(findings)} findings")
    return findings


def slide_words(slide: Slide) -> int:
    text = TAG.sub(" ", SVG.sub(" ", "\n".join(slide_content(slide.body))))
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'.-]*", text))


def prose_sentences(path: Path) -> list[int]:
    text = read(path)
    lines = text.splitlines()
    if front_matter(text) is not None:
        end = next(i for i, line in enumerate(lines[1:], start=1) if line.strip() == "---")
        lines = lines[end + 1 :]
    kept = []
    for line in strip_code(lines):
        stripped = line.strip()
        if not stripped or stripped.startswith(("#", "|", "<", "{", ">", "!")):
            kept.append("\n")
            continue
        if re.match(r"(?:[-*+]|\d+\.)\s", stripped):
            kept.append("\n")
            stripped = stripped.split(None, 1)[1] if " " in stripped else ""
        kept.append(re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", stripped))
    lengths = []
    for block in " ".join(kept).split("\n"):
        for sentence in SENTENCE_END.split(block):
            words = len(sentence.split())
            if words:
                lengths.append(words)
    return lengths


def report_measures() -> list[str]:
    counts = []
    if DECK.is_file():
        for slide in deck_slides(DECK):
            if (slide.slide_id or "").startswith(BACKUP_PREFIX):
                continue
            words = slide_words(slide)
            counts.append(words)
            print(f"{rel(DECK)}:{slide.line}: {slide.slide_id} words={words}")
    if counts:
        under = "yes" if sum(counts) < DECK_MEAN_LIMIT * len(counts) else "no"
        print(
            f"deck: {len(counts)} slides, mean {statistics.mean(counts):.1f} words, max {max(counts)},"
            f" mean under {DECK_MEAN_LIMIT}: {under}"
        )
    else:
        print("deck: 0 slides")
    every = []
    for page in collect_pages():
        if page.path.suffix != ".md":
            continue
        lengths = prose_sentences(page.path)
        if not lengths:
            continue
        every.extend(lengths)
        over = sum(1 for n in lengths if n > 30)
        print(
            f"{rel(page.path)}:1: sentences={len(lengths)} mean={statistics.mean(lengths):.1f}"
            f" max={max(lengths)} over30={over}"
        )
    if every:
        under = "yes" if sum(every) < PROSE_MEAN_LIMIT * len(every) else "no"
        print(
            f"prose: {len(every)} sentences, mean {statistics.mean(every):.1f} words, max {max(every)},"
            f" mean under {PROSE_MEAN_LIMIT}: {under}"
        )
    else:
        print("prose: 0 sentences")
    return []


CHECKS = {
    "pages": check_pages,
    "links": check_links,
    "text": check_text,
    "deck": check_deck,
    "sources": check_sources,
    "measures": report_measures,
    "steps": check_steps,
}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="site_check.py")
    parser.add_argument("check", choices=sorted(CHECKS))
    args = parser.parse_args(argv)
    findings = CHECKS[args.check]()
    for finding in findings:
        print(finding)
    if args.check == "measures":
        return 0
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
