from __future__ import annotations

import fcntl
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[1]
SCRIPT = REPO / "scripts" / "browser_check.py"
CHECKS = ("deck", "pages", "talk", "zoom")


@pytest.fixture(scope="module")
def venv_python(tmp_path_factory: pytest.TempPathFactory) -> Path:
    cache = tmp_path_factory.mktemp("cache")
    venv = cache / "browser-venv"
    subprocess.run(
        [sys.executable, "-m", "venv", "--without-pip", str(venv)], check=True
    )
    return venv / "bin" / "python"


KEEP = 8
UNUSED_FOR = 2 * 3600


def aged(path: Path, age: int, since: int = UNUSED_FOR) -> Path:
    path.mkdir(parents=True)
    (path / "index.html").write_text("x", encoding="utf-8")
    stamp = time.time() - since - age
    os.utime(path, (stamp, stamp))
    return path


def build_name(i: int) -> str:
    return f"{i:064x}"


def shots_name(i: int) -> str:
    return f"202612{i + 10:02d}T000000Z-{i:012x}"


def run(python: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [str(python), str(SCRIPT), *args],
        check=False,
        capture_output=True,
        text=True,
        cwd=REPO,
    )


def digest_of(python: Path, src: Path) -> str:
    done = run(python, "digest", str(src))
    assert done.returncode == 0, done.stderr
    return done.stdout.strip()


def site_tree(path: Path) -> Path:
    path.mkdir()
    (path / "_config.yml").write_text("title: fixture\n", encoding="utf-8")
    (path / "index.md").write_text("# Home\n", encoding="utf-8")
    return path


def fresh_cache(python: Path) -> Path:
    root = python.parent.parent.parent
    for sub in ("site-builds", "shots"):
        target = root / sub
        if target.exists():
            shutil.rmtree(target)
    return root


def test_given_a_full_cache_when_a_run_on_an_unbuilt_tree_starts_then_seven_other_builds_and_two_shot_sets_per_check_stay(
    venv_python: Path, tmp_path: Path
) -> None:
    root = fresh_cache(venv_python)
    builds = [aged(root / "site-builds" / build_name(i), age=i * 60) for i in range(11)]
    shots = {
        check: [
            aged(root / "shots" / check / shots_name(i), age=i * 60) for i in range(4)
        ]
        for check in CHECKS
    }
    partial = aged(root / "site-builds" / f".{build_name(99)}.part", age=9_000)
    other = aged(root / "shots" / "zoom" / "kept-by-hand", age=9_000)
    outside = aged(tmp_path / "outside" / build_name(97), age=9_000)
    (root / "site-builds" / build_name(98)).symlink_to(outside)

    done = run(venv_python, "digest", str(site_tree(tmp_path / "src")))

    assert done.returncode == 0, done.stderr
    assert [b.exists() for b in builds] == [True] * (KEEP - 1) + [False] * 4
    for check in CHECKS:
        assert [s.exists() for s in shots[check]] == [True, True, False, False]
    assert partial.exists() and other.exists() and outside.exists()
    assert done.stderr.count("pruned: ") == 4 + 2 * len(CHECKS)
    assert "pruned" not in done.stdout


def test_given_an_old_build_of_the_tree_under_test_when_a_run_starts_then_that_build_stays(
    venv_python: Path, tmp_path: Path
) -> None:
    root = fresh_cache(venv_python)
    src = site_tree(tmp_path / "src")
    current = aged(root / "site-builds" / digest_of(venv_python, src), age=9_000)
    newer = [aged(root / "site-builds" / build_name(i), age=i * 60) for i in range(9)]

    done = run(venv_python, "digest", str(src))

    assert done.returncode == 0, done.stderr
    assert current.exists()
    assert [b.exists() for b in newer] == [True] * (KEEP - 1) + [False] * 2


def test_given_a_read_only_cache_when_a_run_starts_then_nothing_is_deleted_and_the_run_goes_on(
    venv_python: Path, tmp_path: Path
) -> None:
    root = fresh_cache(venv_python)
    builds = [aged(root / "site-builds" / build_name(i), age=i * 60) for i in range(5)]
    os.chmod(root / "site-builds", 0o555)
    try:
        done = run(venv_python, "digest", str(site_tree(tmp_path / "src")))
    finally:
        os.chmod(root / "site-builds", 0o755)

    assert done.returncode == 0, done.stderr
    assert all(b.exists() for b in builds)


def test_given_more_builds_used_in_the_last_hour_than_the_cache_keeps_when_a_run_starts_then_none_is_deleted(
    venv_python: Path, tmp_path: Path
) -> None:
    root = fresh_cache(venv_python)
    builds = [
        aged(root / "site-builds" / build_name(i), age=i * 60, since=0)
        for i in range(KEEP + 3)
    ]

    done = run(venv_python, "digest", str(site_tree(tmp_path / "src")))

    assert done.returncode == 0, done.stderr
    assert all(b.exists() for b in builds)
    assert "pruned: " not in done.stderr


def test_given_an_old_build_a_running_check_holds_when_another_run_prunes_then_that_build_stays_and_the_next_oldest_goes(
    venv_python: Path, tmp_path: Path
) -> None:
    root = fresh_cache(venv_python)
    builds = [
        aged(root / "site-builds" / build_name(i), age=i * 60) for i in range(KEEP + 2)
    ]
    held = os.open(builds[-1], os.O_RDONLY | os.O_DIRECTORY)
    fcntl.flock(held, fcntl.LOCK_SH)
    try:
        done = run(venv_python, "digest", str(site_tree(tmp_path / "src")))
    finally:
        os.close(held)

    assert done.returncode == 0, done.stderr
    assert [b.exists() for b in builds] == [True] * (KEEP - 1) + [False, False, True]


def test_given_a_cached_build_last_used_hours_ago_when_build_runs_on_the_same_tree_then_it_is_reused_and_kept_as_recently_used(
    venv_python: Path, tmp_path: Path
) -> None:
    root = fresh_cache(venv_python)
    src = site_tree(tmp_path / "src")
    cached = root / "site-builds" / digest_of(venv_python, src)
    (cached / "ai-harness-engineering").mkdir(parents=True)
    (cached / "ai-harness-engineering" / "index.html").write_text("x", encoding="utf-8")
    stamp = time.time() - UNUSED_FOR
    os.utime(cached, (stamp, stamp))
    newer = [
        aged(root / "site-builds" / build_name(i), age=i * 60) for i in range(KEEP + 1)
    ]

    done = run(venv_python, "build", str(src))
    other = site_tree(tmp_path / "other")
    (other / "index.md").write_text("# Another page\n", encoding="utf-8")
    after = run(venv_python, "digest", str(other))

    assert done.returncode == 0, done.stderr
    assert f"build: {cached} " in done.stdout
    assert cached.stat().st_mtime > time.time() - 600
    assert after.returncode == 0, after.stderr
    assert cached.exists()
    assert sum(b.exists() for b in newer) == KEEP - 2
