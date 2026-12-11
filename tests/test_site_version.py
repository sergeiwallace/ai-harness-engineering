from __future__ import annotations

import importlib.util
import os
import re
import subprocess
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[1]
SCRIPT = REPO / "scripts" / "site_version.py"
GIT_ENV = {
    **os.environ,
    "GIT_AUTHOR_NAME": "fixture",
    "GIT_AUTHOR_EMAIL": "fixture@example.invalid",
    "GIT_COMMITTER_NAME": "fixture",
    "GIT_COMMITTER_EMAIL": "fixture@example.invalid",
    "GIT_CONFIG_GLOBAL": os.devnull,
    "GIT_CONFIG_NOSYSTEM": "1",
}
BASE_CHANGELOG = """# Changelog

## [0.3.0] - 2026-12-01T10:00:00Z

Every page published before the first pull request.
"""


def git(repo: Path, *args: str) -> str:
    return subprocess.run(
        ["git", "-C", str(repo), *args],
        check=True,
        capture_output=True,
        text=True,
        env=GIT_ENV,
    ).stdout


def run(repo: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPT), "--root", str(repo), *args], capture_output=True, text=True, check=False
    )


def digest_of(repo: Path) -> str:
    spec = importlib.util.spec_from_file_location("site_version", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    sys.modules["site_version"] = module
    spec.loader.exec_module(module)
    return module.content_digest(repo)[0]


def page(title: str, body: str = "Body.") -> str:
    return f'---\ntitle: "{title}"\n---\n\n{body}\n'


@pytest.fixture
def site(tmp_path: Path) -> Path:
    repo = tmp_path / "site"
    (repo / "sections" / "01-intro").mkdir(parents=True)
    (repo / "_data").mkdir()
    (repo / "sections" / "01-intro" / "index.md").write_text(page("Intro"))
    (repo / "_data" / "pages.yml").write_text('- url: "/"\n  title: "Intro"\n')
    (repo / "CHANGELOG.md").write_text(BASE_CHANGELOG)
    git(repo.parent, "init", "-q", "-b", "main", str(repo))
    (repo / "_data" / "site_version.yml").write_text(
        f'version: "0.3.0"\nreleased_at: "2026-12-01T10:00:00Z"\ncontent_digest: "{digest_of(repo)}"\n'
    )
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "-m", "base")
    git(repo, "branch", "base")
    return repo


def summary(result: subprocess.CompletedProcess[str]) -> str:
    return result.stdout.strip().splitlines()[-1]


def test_given_the_committed_site_when_checked_then_it_has_zero_findings() -> None:
    result = run(REPO, "check")
    assert result.returncode == 0, result.stdout
    assert re.match(r"^version: \d+\.\d+\.\d+, [1-9]\d* rendered files, 0 findings$", summary(result))


def test_given_an_edited_page_and_no_bump_when_checked_then_the_digest_finding_fails_it(site: Path) -> None:
    assert run(site, "check").returncode == 0
    (site / "sections" / "01-intro" / "index.md").write_text(page("Intro", "Edited."))
    result = run(site, "check")
    assert result.returncode == 1
    assert "content_digest does not match" in result.stdout


def test_given_an_edited_page_when_bumped_patch_then_check_passes_and_the_entry_lists_the_page(site: Path) -> None:
    (site / "sections" / "01-intro" / "index.md").write_text(page("Intro", "Edited."))
    bumped = run(site, "bump", "--patch", "--pr", "7", "--summary", "Edit the intro", "--base", "base",
                 "--at", "2026-12-02T09:00:00Z")
    assert bumped.returncode == 0, bumped.stderr
    assert bumped.stdout.strip() == "0.3.0 -> 0.3.1 (patch), 1 pages, 0 other files"
    assert run(site, "check").returncode == 0
    assert run(site, "check", "--base", "base").returncode == 0
    changelog = (site / "CHANGELOG.md").read_text()
    assert "## [0.3.1] - 2026-12-02T09:00:00Z" in changelog
    assert "- Intro (`sections/01-intro/index.md`)" in changelog
    assert 'version: "0.3.1"' in (site / "_data" / "site_version.yml").read_text()


def test_given_a_new_page_when_bumped_patch_then_it_refuses_and_minor_succeeds(site: Path) -> None:
    (site / "sections" / "02-more").mkdir()
    (site / "sections" / "02-more" / "index.md").write_text(page("More"))
    refused = run(site, "bump", "--patch", "--pr", "8", "--summary", "Add a page", "--base", "base")
    assert refused.returncode == 2
    assert "use --minor" in refused.stderr
    minor = run(site, "bump", "--minor", "--pr", "8", "--summary", "Add a page", "--base", "base")
    assert minor.returncode == 0, minor.stderr
    assert minor.stdout.startswith("0.3.0 -> 0.4.0 (minor)")


def test_given_a_rebump_on_the_same_branch_when_bumped_then_it_replaces_its_own_entry(site: Path) -> None:
    target = site / "sections" / "01-intro" / "index.md"
    target.write_text(page("Intro", "Edited."))
    assert run(site, "bump", "--patch", "--pr", "7", "--summary", "First", "--base", "base").returncode == 0
    target.write_text(page("Intro", "Edited again."))
    again = run(site, "bump", "--patch", "--pr", "7", "--summary", "Second", "--base", "base")
    assert again.returncode == 0, again.stderr
    changelog = (site / "CHANGELOG.md").read_text()
    assert changelog.count("## [0.3.1]") == 1
    assert "Second." in changelog and "First." not in changelog
    assert run(site, "check").returncode == 0


def test_given_a_rewritten_digest_without_a_bump_when_checked_against_base_then_it_fails(site: Path) -> None:
    (site / "sections" / "01-intro" / "index.md").write_text(page("Intro", "Edited."))
    version_file = site / "_data" / "site_version.yml"
    digest = digest_of(site)
    version_file.write_text(re.sub(r'content_digest: ".*"', f'content_digest: "{digest}"', version_file.read_text()))
    assert run(site, "check").returncode == 0
    against_base = run(site, "check", "--base", "base")
    assert against_base.returncode == 1
    assert "rendered files changed since base but the version is still 0.3.0" in against_base.stdout
