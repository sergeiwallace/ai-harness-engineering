from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import os
import re
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
RENDERED = ("sections", "talk", "loop-visualization", "_includes", "assets", "_data", "_config.yml", "index.md")
PAGE_ROOTS = ("sections/", "talk/", "loop-visualization/", "index.md")
NAV_FILE = "_data/pages.yml"
VERSION_FILE = "_data/site_version.yml"
CHANGELOG = "CHANGELOG.md"
SKIP_PARTS = {"__pycache__", "node_modules", ".scratch", ".jekyll-cache", ".sass-cache", "_site"}
REPO_URL = "https://github.com/sergeiwallace/ai-harness-engineering"
SEMVER = re.compile(r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)$")
UTC_STAMP = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")
HEADING = re.compile(r"^## \[(?P<version>[^\]]+)\] - (?P<at>\S+)$")
PR_LINE = re.compile(r"^\[Pull request #(?P<pr>\d+)\]\([^)]*\): (?P<summary>.+)$")
ITEM = re.compile(r"^- (?:(?P<title>.+) \(`(?P<p1>[^`]+)`\)|`(?P<p2>[^`]+)`)$")
PR_SUBJECT = re.compile(r"\(#(\d+)\)\s*$")
GROUPS = ("Added", "Changed", "Removed")
STATUS_GROUP = {"A": "Added", "M": "Changed", "D": "Removed"}
PREAMBLE = """# Changelog

Every change to the published site, newest first. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

The whole site has one [semantic version](https://semver.org/), kept in `_data/site_version.yml`
with the digest of every rendered file. A patch release edits existing pages or slides. A minor
release adds or removes a page or section, or changes the navigation. A major release is the
owner's call. Each entry lists the rendered files it changed, with the page title where the file
is a page.

Write an entry with `python3 scripts/site_version.py bump --patch --pr <number> --summary "<one
line>"` (or `--minor`) after the change is committed. The `site/version` evaluation case refuses a
change to a rendered file that has no matching version and entry. Before pushing, run `python3
scripts/site_version.py check --base origin/main`, which also refuses a rewritten digest that
carries no new version.
"""


@dataclass
class Item:
    path: str
    title: str | None = None


@dataclass
class Entry:
    version: str
    released_at: str
    pr: int | None
    summary: str
    groups: dict[str, list[Item]] = field(default_factory=dict)

    def paths(self) -> list[str]:
        return [item.path for items in self.groups.values() for item in items]


class Refusal(Exception):
    pass


def semver_key(version: str) -> tuple[int, int, int]:
    match = SEMVER.match(version)
    if not match:
        raise Refusal(f"version {version!r} is not MAJOR.MINOR.PATCH")
    return tuple(int(part) for part in match.groups())


def next_version(version: str, level: str) -> str:
    major, minor, patch = semver_key(version)
    if level == "minor":
        return f"{major}.{minor + 1}.0"
    return f"{major}.{minor}.{patch + 1}"


def utc_stamp(moment: dt.datetime) -> str:
    return moment.astimezone(dt.UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def git(root: Path, *args: str) -> str:
    result = subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True, check=False)
    if result.returncode != 0:
        raise Refusal(f"git {' '.join(args)} failed: {result.stderr.strip()}")
    return result.stdout


def is_rendered(path: str) -> bool:
    if path == VERSION_FILE:
        return False
    parts = path.split("/")
    if SKIP_PARTS.intersection(parts):
        return False
    return parts[0] in RENDERED


def rendered_files(root: Path) -> list[str]:
    found = []
    for top in RENDERED:
        base = root / top
        if base.is_file():
            found.append(top)
            continue
        if not base.is_dir():
            continue
        for directory, dirs, files in os.walk(base):
            dirs[:] = [d for d in dirs if d not in SKIP_PARTS]
            for name in files:
                rel = Path(directory, name).relative_to(root).as_posix()
                if is_rendered(rel) and not Path(directory, name).is_symlink():
                    found.append(rel)
    return sorted(found)


def content_digest(root: Path) -> tuple[str, int]:
    outer = hashlib.sha256()
    files = rendered_files(root)
    for rel in files:
        inner = hashlib.sha256((root / rel).read_bytes()).hexdigest()
        outer.update(f"{rel}\0{inner}\n".encode())
    return f"sha256:{outer.hexdigest()}", len(files)


def read_version_file(text: str) -> dict[str, str]:
    values = {}
    for line in text.splitlines():
        match = re.match(r'^([a-z_]+): "?([^"]*)"?$', line.strip())
        if match:
            values[match.group(1)] = match.group(2)
    return values


def version_text(version: str, released_at: str, digest: str) -> str:
    return f'version: "{version}"\nreleased_at: "{released_at}"\ncontent_digest: "{digest}"\n'


def page_title(text: str) -> str | None:
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 4)
    if end < 0:
        return None
    for line in text[4:end].splitlines():
        match = re.match(r"^title:\s*(.+)$", line)
        if match:
            return match.group(1).strip().strip("\"'")
    return None


def is_page_path(path: str) -> bool:
    return path.startswith(PAGE_ROOTS) and path.endswith((".md", ".html"))


def parse_changelog(text: str) -> list[Entry]:
    entries: list[Entry] = []
    group = None
    for line in text.splitlines():
        heading = HEADING.match(line)
        if heading:
            entries.append(Entry(heading["version"], heading["at"], None, ""))
            group = None
            continue
        if not entries:
            continue
        entry = entries[-1]
        if line.startswith("### "):
            group = line[4:].strip()
            entry.groups.setdefault(group, [])
            continue
        pr_line = PR_LINE.match(line)
        if pr_line and group is None:
            entry.pr = int(pr_line["pr"])
            entry.summary = pr_line["summary"]
            continue
        item = ITEM.match(line)
        if item and group is not None:
            entry.groups[group].append(Item(item["p1"] or item["p2"], item["title"]))
            continue
        if line.strip() and group is None and not entry.summary:
            entry.summary = line.strip()
    return entries


def render_entry(entry: Entry) -> str:
    lines = [f"## [{entry.version}] - {entry.released_at}", ""]
    if entry.pr is not None:
        lines.append(f"[Pull request #{entry.pr}]({REPO_URL}/pull/{entry.pr}): {entry.summary}")
    else:
        lines.append(entry.summary)
    for name in GROUPS:
        items = entry.groups.get(name) or []
        if not items:
            continue
        lines += ["", f"### {name}", ""]
        for item in items:
            lines.append(f"- {item.title} (`{item.path}`)" if item.title else f"- `{item.path}`")
    return "\n".join(lines) + "\n"


def render_changelog(entries: list[Entry]) -> str:
    return PREAMBLE + "".join("\n" + render_entry(entry) for entry in entries)


def changed_files(root: Path, base: str, head: str | None) -> list[tuple[str, str]]:
    args = ["diff", "--name-status", "--no-renames", base] + ([head] if head else []) + ["--", *RENDERED]
    changes = []
    for line in git(root, *args).splitlines():
        status, path = line.split("\t", 1)
        if is_rendered(path):
            changes.append((status[0], path))
    if head is None:
        for path in git(root, "ls-files", "--others", "--exclude-standard", "--", *RENDERED).splitlines():
            if is_rendered(path):
                changes.append(("A", path))
    return sorted(set(changes), key=lambda change: change[1])


def file_text(root: Path, rev: str | None, path: str) -> str:
    if rev is None:
        target = root / path
        return target.read_text(encoding="utf-8", errors="replace") if target.is_file() else ""
    result = subprocess.run(["git", "-C", str(root), "show", f"{rev}:{path}"], capture_output=True, check=False)
    return result.stdout.decode("utf-8", errors="replace") if result.returncode == 0 else ""


def build_groups(root: Path, changes: list[tuple[str, str]], base: str, head: str | None) -> dict[str, list[Item]]:
    groups: dict[str, list[Item]] = {}
    for status, path in changes:
        rev = base if status == "D" else head
        title = page_title(file_text(root, rev, path)) if is_page_path(path) else None
        groups.setdefault(STATUS_GROUP.get(status, "Changed"), []).append(Item(path, title))
    return groups


def required_level(groups: dict[str, list[Item]]) -> str:
    for name in ("Added", "Removed"):
        if any(item.title for item in groups.get(name, [])):
            return "minor"
    if any(item.path == NAV_FILE for items in groups.values() for item in items):
        return "minor"
    return "patch"


def read_changelog(root: Path) -> list[Entry]:
    path = root / CHANGELOG
    return parse_changelog(path.read_text(encoding="utf-8")) if path.is_file() else []


def write_release(root: Path, entries: list[Entry]) -> str:
    digest, _ = content_digest(root)
    (root / CHANGELOG).write_text(render_changelog(entries), encoding="utf-8")
    top = entries[0]
    (root / VERSION_FILE).write_text(version_text(top.version, top.released_at, digest), encoding="utf-8")
    return digest


def bump(root: Path, level: str, pr: int, summary: str, base: str, at: str | None) -> str:
    merge_base = git(root, "merge-base", base, "HEAD").strip()
    base_values = read_version_file(file_text(root, merge_base, VERSION_FILE))
    if "version" not in base_values:
        raise Refusal(f"{VERSION_FILE} has no version at {base}; run seed first")
    base_version = base_values["version"]
    changes = changed_files(root, merge_base, None)
    if not changes:
        raise Refusal(f"no rendered file changed since {base}; nothing to bump")
    groups = build_groups(root, changes, merge_base, None)
    needed = required_level(groups)
    if level == "patch" and needed == "minor":
        raise Refusal("this change adds or removes a page or changes the navigation: use --minor")
    version = next_version(base_version, level)
    kept = [e for e in read_changelog(root) if semver_key(e.version) <= semver_key(base_version)]
    released_at = at or utc_stamp(dt.datetime.now(dt.UTC))
    entries = [Entry(version, released_at, pr, summary.strip().rstrip(".") + ".", groups), *kept]
    write_release(root, entries)
    pages = sum(1 for items in groups.values() for item in items if item.title)
    return f"{base_version} -> {version} ({level}), {pages} pages, {len(changes) - pages} other files"


def subject_summary(subject: str) -> str:
    text = PR_SUBJECT.sub("", subject).strip()
    text = re.sub(r"^[a-z]+(\([^)]*\))?!?:\s*", "", text)
    return text[:1].upper() + text[1:].rstrip(".") + "."


def seed(root: Path, ref: str) -> str:
    history = git(root, "log", "--first-parent", "--reverse", "--format=%H%x09%cI%x09%s", ref).splitlines()
    commits = [line.split("\t", 2) for line in history]
    first_pr = next((i for i, c in enumerate(commits) if PR_SUBJECT.search(c[2])), None)
    if first_pr is None or first_pr == 0:
        raise Refusal(f"{ref} has no history before its first pull request to seed from")
    baseline_at = utc_stamp(dt.datetime.fromisoformat(commits[first_pr - 1][1]))
    entries = [Entry("0.1.0", baseline_at, None, "Every page published before the first pull request.")]
    for sha, when, subject in commits[first_pr:]:
        pr = PR_SUBJECT.search(subject)
        changes = changed_files(root, f"{sha}^", sha)
        if not pr or not changes:
            continue
        groups = build_groups(root, changes, f"{sha}^", sha)
        version = next_version(entries[0].version, required_level(groups))
        at = utc_stamp(dt.datetime.fromisoformat(when))
        entries.insert(0, Entry(version, at, int(pr.group(1)), subject_summary(subject), groups))
    write_release(root, entries)
    return f"seeded {len(entries)} versions from {ref}, current {entries[0].version}"


def base_findings(root: Path, base: str, version: str) -> list[str]:
    merge_base = git(root, "merge-base", base, "HEAD").strip()
    base_version = read_version_file(file_text(root, merge_base, VERSION_FILE)).get("version")
    if not base_version or not changed_files(root, merge_base, None):
        return []
    if not SEMVER.match(version) or semver_key(version) <= semver_key(base_version):
        return [f"{VERSION_FILE}: rendered files changed since {base} but the version is still {version}"]
    return []


def check(root: Path, base: str | None = None) -> tuple[list[str], str]:
    findings = []
    digest, count = content_digest(root)
    values = read_version_file(file_text(root, None, VERSION_FILE))
    version = values.get("version", "")
    if not SEMVER.match(version):
        findings.append(f"{VERSION_FILE}: version {version!r} is not MAJOR.MINOR.PATCH")
    if not UTC_STAMP.match(values.get("released_at", "")):
        findings.append(f"{VERSION_FILE}: released_at is not a UTC time like 2026-12-11T09:30:00Z")
    if values.get("content_digest") != digest:
        findings.append(
            f"{VERSION_FILE}: content_digest does not match the rendered files; a rendered file "
            "changed without a version bump (run scripts/site_version.py bump)"
        )
    entries = read_changelog(root)
    if not entries:
        findings.append(f"{CHANGELOG}: no version entry")
    else:
        top = entries[0]
        if top.version != version:
            findings.append(f"{CHANGELOG}: newest entry is {top.version}, {VERSION_FILE} says {version}")
        if top.released_at != values.get("released_at"):
            findings.append(f"{CHANGELOG}: newest entry time {top.released_at} differs from {VERSION_FILE}")
        if len(entries) > 1 and not top.paths():
            findings.append(f"{CHANGELOG}: entry {top.version} lists no changed file")
        try:
            keys = [semver_key(e.version) for e in entries]
        except Refusal as error:
            findings.append(f"{CHANGELOG}: {error}")
        else:
            if any(a <= b for a, b in zip(keys, keys[1:])):
                findings.append(f"{CHANGELOG}: versions are not strictly newest first")
        for entry in entries:
            if not UTC_STAMP.match(entry.released_at):
                findings.append(f"{CHANGELOG}: entry {entry.version} time {entry.released_at!r} is not UTC")
    if base:
        findings += base_findings(root, base, version)
    summary = f"version: {version or 'none'}, {count} rendered files, {len(findings)} findings"
    return findings, summary


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="site_version.py")
    parser.add_argument("--root", type=Path, default=REPO)
    commands = parser.add_subparsers(dest="command", required=True)
    checker = commands.add_parser("check")
    checker.add_argument("--base")
    bumper = commands.add_parser("bump")
    level = bumper.add_mutually_exclusive_group(required=True)
    level.add_argument("--patch", dest="level", action="store_const", const="patch")
    level.add_argument("--minor", dest="level", action="store_const", const="minor")
    bumper.add_argument("--pr", type=int, required=True)
    bumper.add_argument("--summary", required=True)
    bumper.add_argument("--base", default="origin/main")
    bumper.add_argument("--at")
    seeder = commands.add_parser("seed")
    seeder.add_argument("--ref", default="origin/main")
    args = parser.parse_args(argv)
    root = args.root.resolve()
    try:
        if args.command == "check":
            findings, summary = check(root, args.base)
            for finding in findings:
                print(finding)
            print(summary)
            return 1 if findings else 0
        if args.command == "bump":
            if args.at and not UTC_STAMP.match(args.at):
                raise Refusal(f"--at {args.at!r} is not a UTC time like 2026-12-11T09:30:00Z")
            print(bump(root, args.level, args.pr, args.summary, args.base, args.at))
            return 0
        print(seed(root, args.ref))
        return 0
    except Refusal as error:
        print(f"site_version.py: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
