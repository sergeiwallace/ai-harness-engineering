from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
import tomllib
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SCRIPT = REPO / "scripts" / "site_check.py"
VERIFIED_URL = "https://example.org/verified-source"


def slide(slide_id: str, notes: bool = True) -> str:
    body = f'<!-- .slide: id="{slide_id}" -->\n\n## Slide {slide_id}\n\n- One point about {slide_id}\n'
    if notes:
        body += f"\nNote:\nSpeaker notes for {slide_id}.\n"
    return body


def deck_text(ids: list[str], missing_notes: tuple[str, ...] = ()) -> str:
    return "\n---\n\n".join(slide(i, i not in missing_notes) for i in ids)


def step(step_id: str) -> dict:
    return {
        "id": step_id,
        "phase": "Setup",
        "happens": f"Step {step_id} happens.",
        "caption": f"Caption for {step_id}.",
        "state": {"node": step_id},
    }


def build_site(root: Path) -> Path:
    files = {
        "_data/pages.yml": (
            '- url: "/"\n  title: "Introduction"\n'
            '- url: "/sections/01-basics/"\n  title: "Basics"\n'
            '- url: "/sections/01-basics/loops.html"\n  title: "Loops"\n'
            '- url: "/talk/loop-engineering/"\n  title: "Loop talk"\n'
        ),
        "sections/00-landing-page/index.md": (
            '---\ntitle: "Introduction"\nnav_order: 1\npermalink: /\nlast_updated: "2026-12-01"\n---\n\n'
            "Start with [the basics](sections/01-basics/) and the [loops page]({{ '/sections/01-basics/loops.html' | relative_url }}).\n"
        ),
        "sections/01-basics/overview.md": (
            '---\ntitle: "Basics"\nnav_order: 2\npermalink: /sections/01-basics/\nlast_updated: "2026-12-01"\n---\n\n'
            "Read [loops](loops.html) and see ![a diagram](../../assets/loop.svg).\n"
        ),
        "sections/01-basics/loops.md": (
            '---\ntitle: "Loops"\nparent: "Basics"\nnav_order: 1\nlast_updated: "2026-12-01"\n---\n\n'
            "A loop runs a step, checks it and repeats. Go back to [basics]({% link sections/01-basics/overview.md %}).\n"
        ),
        "talk/loop-engineering/index.md": (
            '---\ntitle: "Loop talk"\nnav_order: 3\nlast_updated: "2026-12-01"\n---\n\n'
            "Open [the first slide](slides/#/s1) or [the last](slides/#/s20).\n\n"
            f"Source: [verified]({VERIFIED_URL})\n"
        ),
        "talk/loop-engineering/slides/index.html": (
            '<html><link rel="stylesheet" href="deck.css"><a href="../">Back</a></html>\n'
        ),
        "talk/loop-engineering/slides/deck.css": "body {}\n",
        "talk/loop-engineering/slides/slides.md": deck_text([f"s{n}" for n in range(1, 21)] + ["backup-one"]),
        "_includes/footer_custom.html": "<a href=\"{{ '/' | relative_url }}\">Home</a>\n",
        "viz/loop/src/scenario.json": json.dumps([step("goal"), step("measure")]),
        "loop-visualization/app/index.html": "<html></html>\n",
        "assets/loop.svg": "<svg></svg>\n",
        "docs/research/sources-verified.md": f"| Source | URL |\n|---|---|\n| Verified | {VERIFIED_URL} |\n",
        "README.md": "A site.\n",
    }
    for name, text in files.items():
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    return root


def run(root: Path, check: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-I", str(SCRIPT), check], cwd=root, capture_output=True, text=True, check=False
    )


def blocking_verdicts(
    case: str, result: subprocess.CompletedProcess[str], blocking: bool = True
) -> list[bool]:
    data = tomllib.loads((REPO / "evals" / case / "case.toml").read_text(encoding="utf-8"))
    verdicts = []
    for grader in data["graders"]:
        if grader["blocking"] != blocking:
            continue
        spec = grader["spec"]
        if grader["type"] == "exit_code":
            verdicts.append(result.returncode == spec["equals"])
        else:
            found = re.search(spec["pattern"], result.stdout, re.MULTILINE) is not None
            verdicts.append(found != spec.get("absent", False))
    return verdicts


def append(path: Path, text: str) -> None:
    path.write_text(path.read_text(encoding="utf-8") + text, encoding="utf-8")


def replace(path: Path, old: str, new: str) -> None:
    text = path.read_text(encoding="utf-8")
    assert old in text
    path.write_text(text.replace(old, new, 1), encoding="utf-8")


def test_complete_site_when_pages_checked_then_passes(tmp_path):
    result = run(build_site(tmp_path), "pages")
    assert result.returncode == 0, result.stdout
    assert "4 pages, 4 listed, 0 findings" in result.stdout


def test_unlisted_page_and_dead_entry_when_pages_checked_then_both_reported(tmp_path):
    root = build_site(tmp_path)
    (root / "sections/01-basics/extra.md").write_text(
        '---\ntitle: "Extra"\nparent: "Basics"\nnav_order: 2\nlast_updated: "2026-12-01"\n---\n\nText.\n',
        encoding="utf-8",
    )
    append(root / "_data/pages.yml", '- url: "/sections/01-basics/gone.html"\n  title: "Gone"\n')
    result = run(root, "pages")
    assert result.returncode == 1
    assert "sections/01-basics/extra.md:1: page url /sections/01-basics/extra.html is not in _data/pages.yml" in result.stdout
    assert "_data/pages.yml:9: url /sections/01-basics/gone.html matches no page" in result.stdout


def test_visualization_page_when_pages_checked_then_listed_entry_resolves_and_unlisted_reported(tmp_path):
    root = build_site(tmp_path)
    (root / "loop-visualization").mkdir(exist_ok=True)
    (root / "loop-visualization/index.md").write_text(
        '---\ntitle: "Loop visualization"\nnav_order: 3\nlast_updated: "2026-12-01"\n---\n\nText.\n',
        encoding="utf-8",
    )
    unlisted = run(root, "pages")
    assert unlisted.returncode == 1
    assert "loop-visualization/index.md:1: page url /loop-visualization/ is not in _data/pages.yml" in unlisted.stdout
    append(root / "_data/pages.yml", '- url: "/loop-visualization/"\n  title: "Loop visualization"\n')
    listed = run(root, "pages")
    assert listed.returncode == 0, listed.stdout
    assert "5 pages, 5 listed, 0 findings" in listed.stdout


def test_page_without_last_updated_when_pages_checked_then_reported(tmp_path):
    root = build_site(tmp_path)
    replace(root / "sections/01-basics/loops.md", 'last_updated: "2026-12-01"\n', "")
    result = run(root, "pages")
    assert result.returncode == 1
    assert "sections/01-basics/loops.md:1: front matter has no last_updated" in result.stdout


def test_markdown_page_without_front_matter_when_pages_checked_then_reported(tmp_path):
    root = build_site(tmp_path)
    page = root / "sections/99-plain/index.md"
    page.parent.mkdir(parents=True)
    page.write_text("A page with no front matter.\n", encoding="utf-8")
    result = run(root, "pages")
    assert result.returncode == 1
    assert "sections/99-plain/index.md:1: page has no front matter" in result.stdout


def test_unclosed_front_matter_when_pages_checked_then_reported(tmp_path):
    root = build_site(tmp_path)
    replace(root / "sections/01-basics/loops.md", "---\n\n", "\n")
    result = run(root, "pages")
    assert result.returncode == 1
    assert "sections/01-basics/loops.md:1: front matter is not closed" in result.stdout


def test_resolving_links_when_links_checked_then_passes(tmp_path):
    result = run(build_site(tmp_path), "links")
    assert result.returncode == 0, result.stdout
    assert "0 findings" in result.stdout


def test_broken_link_image_and_link_tag_when_links_checked_then_each_reported(tmp_path):
    root = build_site(tmp_path)
    append(
        root / "sections/01-basics/loops.md",
        "See [missing](nowhere.html), ![gone](../../assets/gone.png),"
        " [bad]({{ '/sections/99-none/' | relative_url }}) and [tag]({% link sections/none.md %}).\n",
    )
    result = run(root, "links")
    assert result.returncode == 1
    lines = result.stdout.splitlines()
    assert "sections/01-basics/loops.md:9: link target does not resolve: nowhere.html" in lines
    assert "sections/01-basics/loops.md:9: link target does not resolve: ../../assets/gone.png" in lines
    assert "sections/01-basics/loops.md:9: relative_url target does not resolve: /sections/99-none/" in lines
    assert "sections/01-basics/loops.md:9: link tag target does not exist: sections/none.md" in lines


def test_dead_stylesheet_in_raw_html_when_links_checked_then_reported(tmp_path):
    root = build_site(tmp_path)
    replace(root / "talk/loop-engineering/slides/index.html", "deck.css", "gone.css")
    result = run(root, "links")
    assert result.returncode == 1
    assert "talk/loop-engineering/slides/index.html:1: link target does not resolve: gone.css" in result.stdout


def test_include_naming_missing_site_path_when_links_checked_then_reported(tmp_path):
    root = build_site(tmp_path)
    append(root / "_includes/footer_custom.html", "<a href=\"{{ '/nowhere/' | relative_url }}\">x</a><img src=\"pic.png\">\n")
    result = run(root, "links")
    assert result.returncode == 1
    lines = result.stdout.splitlines()
    assert "_includes/footer_custom.html:2: relative_url target does not resolve: /nowhere/" in lines
    assert "_includes/footer_custom.html:2: include link is not a resolving site path: pic.png" in lines


def test_marker_and_email_inside_code_when_text_checked_then_passes(tmp_path):
    root = build_site(tmp_path)
    append(
        root / "sections/01-basics/loops.md",
        'A guard named `no TODO` runs.\n\n```python\npage.fill("someone@example.com")\n```\n',
    )
    result = run(root, "text")
    assert result.returncode == 0, result.stdout


def test_quoted_marker_and_reserved_domain_email_in_prose_when_text_checked_then_reported(tmp_path):
    root = build_site(tmp_path)
    append(
        root / "sections/01-basics/loops.md",
        'A check named "no TODO" runs.\nMail person@example.com or bot@users.noreply.example.org.\n',
    )
    result = run(root, "text")
    assert result.returncode == 1
    lines = result.stdout.splitlines()
    assert "sections/01-basics/loops.md:9: placeholder marker: TODO" in lines
    assert "sections/01-basics/loops.md:10: email address: person@example.com" in lines
    assert "sections/01-basics/loops.md:10: email address: bot@users.noreply.example.org" in lines


def test_placeholder_dash_path_and_email_when_text_checked_then_each_reported(tmp_path):
    root = build_site(tmp_path)
    append(
        root / "sections/01-basics/loops.md",
        "TBD.\nOne \u2014 two.\nRun it from /home/someone/site.\nWrite to person@company.io.\n",
    )
    result = run(root, "text")
    assert result.returncode == 1
    lines = result.stdout.splitlines()
    assert "sections/01-basics/loops.md:9: placeholder marker: TBD" in lines
    assert "sections/01-basics/loops.md:10: em dash" in lines
    assert "sections/01-basics/loops.md:11: absolute local path: /home/" in lines
    assert "sections/01-basics/loops.md:12: email address: person@company.io" in lines


def test_well_formed_deck_when_deck_checked_then_passes(tmp_path):
    result = run(build_site(tmp_path), "deck")
    assert result.returncode == 0, result.stdout
    assert "deck: 21 slides, 20 main, 0 findings" in result.stdout


def test_repeated_id_missing_notes_and_unknown_ref_when_deck_checked_then_each_reported(tmp_path):
    root = build_site(tmp_path)
    ids = [f"s{n}" for n in range(1, 20)] + ["s3"]
    (root / "talk/loop-engineering/slides/slides.md").write_text(deck_text(ids, ("s5",)), encoding="utf-8")
    result = run(root, "deck")
    assert result.returncode == 1
    out = result.stdout
    assert "slide id s3 repeats line 23" in out
    assert "slide has no Note: block" in out
    assert "talk/loop-engineering/index.md:7: slide id s20 is not in the deck" in out


def test_empty_speaker_notes_when_deck_checked_then_reported(tmp_path):
    root = build_site(tmp_path)
    replace(root / "talk/loop-engineering/slides/slides.md", "Note:\nSpeaker notes for s4.\n", "Note:\n\n")
    result = run(root, "deck")
    assert result.returncode == 1
    assert "slide has an empty Note: block" in result.stdout


def test_dotted_fragment_naming_no_slide_when_deck_checked_then_reported(tmp_path):
    root = build_site(tmp_path)
    replace(root / "talk/loop-engineering/index.md", "#/s1)", "#/s1.missing)")
    result = run(root, "deck")
    assert result.returncode == 1
    assert "talk/loop-engineering/index.md:7: slide id s1.missing is not in the deck" in result.stdout


def test_vertical_fragment_on_real_slide_when_deck_checked_then_passes(tmp_path):
    root = build_site(tmp_path)
    replace(root / "talk/loop-engineering/index.md", "#/s1)", "#/s1/2)")
    result = run(root, "deck")
    assert result.returncode == 0, result.stdout


def test_navigation_data_naming_unknown_slide_when_deck_checked_then_reported(tmp_path):
    root = build_site(tmp_path)
    (root / "_data/loop_slides.yml").write_text(
        'url: "/talk/loop-engineering/slides/"\n\npages:\n'
        '  "/talk/loop-engineering/": { id: "s1", title: "Slide s1" }\n'
        '  "/sections/01-basics/": { id: "gone", title: "Removed slide" }\n',
        encoding="utf-8",
    )
    result = run(root, "deck")
    assert result.returncode == 1
    assert "_data/loop_slides.yml:5: slide id gone is not in the deck" in result.stdout
    assert "slide id s1 is not" not in result.stdout


def test_too_few_main_slides_when_deck_checked_then_count_reported(tmp_path):
    root = build_site(tmp_path)
    (root / "talk/loop-engineering/slides/slides.md").write_text(deck_text(["s1", "s20"]), encoding="utf-8")
    result = run(root, "deck")
    assert result.returncode == 1
    assert "talk/loop-engineering/slides/slides.md:1: 2 main slides, outside 20 to 36" in result.stdout


def test_cited_sources_all_verified_when_sources_checked_then_passes(tmp_path):
    result = run(build_site(tmp_path), "sources")
    assert result.returncode == 0, result.stdout
    assert "sources: 1 cited, 0 unverified, 1 listed" in result.stdout


def test_unverified_source_on_section_page_when_sources_checked_then_reported(tmp_path):
    root = build_site(tmp_path)
    page = root / "sections/20-loops/index.md"
    page.parent.mkdir(parents=True)
    page.write_text("Cited: https://example.org/not-listed.\n", encoding="utf-8")
    result = run(root, "sources")
    assert result.returncode == 1
    assert (
        "sections/20-loops/index.md:1: source not in docs/research/sources-verified.md: https://example.org/not-listed"
        in result.stdout
    )


def test_unverified_source_when_sources_graded_then_case_blocks(tmp_path):
    root = build_site(tmp_path / "cited")
    page = root / "sections/20-loops/index.md"
    page.parent.mkdir(parents=True)
    page.write_text("Cited: https://example.org/not-listed.\n", encoding="utf-8")
    assert not all(blocking_verdicts("sources/sources", run(root, "sources")))
    assert all(blocking_verdicts("sources/sources", run(build_site(tmp_path / "clean"), "sources")))


def test_site_when_measures_printed_then_words_per_slide_and_sentences_shown(tmp_path):
    result = run(build_site(tmp_path), "measures")
    assert result.returncode == 0
    assert "talk/loop-engineering/slides/slides.md:1: s1 words=" in result.stdout
    assert "deck: 20 slides, mean" in result.stdout
    assert "sections/01-basics/loops.md:1: sentences=" in result.stdout


def test_low_quality_real_deck_when_measures_graded_then_case_does_not_block(tmp_path):
    root = build_site(tmp_path)
    deck = root / "talk/loop-engineering/slides/slides.md"
    deck.write_text(deck.read_text(encoding="utf-8").replace("- One point", "- " + "word " * 300), encoding="utf-8")
    append(root / "sections/01-basics/loops.md", (" ".join(["long"] * 80) + ". ") * 20 + "\n")
    result = run(root, "measures")
    assert all(blocking_verdicts("measures/measures", result))
    assert blocking_verdicts("measures/measures", result, blocking=False) == [True, False, False]


def test_short_slides_and_sentences_when_measures_graded_then_advisory_graders_pass(tmp_path):
    result = run(build_site(tmp_path), "measures")
    assert blocking_verdicts("measures/measures", result, blocking=False) == [True, True, True]


def test_mean_exactly_at_limit_when_measures_printed_then_not_under(tmp_path):
    root = build_site(tmp_path)
    deck = "\n---\n\n".join(
        f'<!-- .slide: id="s{n}" -->\n\n' + " ".join(["w"] * 40) + "\n\nNote:\nNotes.\n" for n in range(1, 21)
    )
    (root / "talk/loop-engineering/slides/slides.md").write_text(deck, encoding="utf-8")
    result = run(root, "measures")
    assert "words=40" in result.stdout
    assert "deck: 20 slides, mean 40.0 words, max 40, mean under 40: no" in result.stdout


def test_empty_deck_when_measures_graded_then_case_blocks(tmp_path):
    root = build_site(tmp_path)
    (root / "talk/loop-engineering/slides/slides.md").write_text("", encoding="utf-8")
    result = run(root, "measures")
    assert result.returncode == 0
    assert "deck: 0 slides" in result.stdout
    assert not all(blocking_verdicts("measures/measures", result))


def test_complete_scenario_when_steps_checked_then_passes(tmp_path):
    result = run(build_site(tmp_path), "steps")
    assert result.returncode == 0, result.stdout
    assert "steps: 2 steps, 0 findings" in result.stdout


def test_broken_steps_and_missing_app_when_steps_checked_then_each_reported(tmp_path):
    root = build_site(tmp_path)
    bad = [step("goal"), step("goal"), dict(step("x"), caption=" "), dict(step("y"), happens="")]
    bad.append({k: v for k, v in step("z").items() if k not in ("phase", "state")})
    bad.append(dict(step(""), state=[]))
    (root / "viz/loop/src/scenario.json").write_text(json.dumps(bad), encoding="utf-8")
    (root / "loop-visualization/app/index.html").unlink()
    result = run(root, "steps")
    assert result.returncode == 1
    lines = result.stdout.splitlines()
    where = "viz/loop/src/scenario.json"
    assert f"{where}: step 2: step id goal repeats step 1" in lines
    assert f"{where}: step 3: step has no caption text" in lines
    assert f"{where}: step 4: step has no happens text" in lines
    assert f"{where}: step 5: step has no phase text" in lines
    assert f"{where}: step 5: step has no state object" in lines
    assert f"{where}: step 6: step has no id" in lines
    assert f"{where}: step 6: step has no state object" in lines
    assert "loop-visualization/app/index.html:1: built visualization page is missing" in lines


def test_empty_or_invalid_scenario_when_steps_checked_then_reported(tmp_path):
    root = build_site(tmp_path)
    scenario = root / "viz/loop/src/scenario.json"
    scenario.write_text("[]", encoding="utf-8")
    empty = run(root, "steps")
    assert empty.returncode == 1
    assert "viz/loop/src/scenario.json:1: scenario has no steps" in empty.stdout
    scenario.write_text("{", encoding="utf-8")
    broken = run(root, "steps")
    assert broken.returncode == 1
    assert "scenario is not valid JSON" in broken.stdout


def test_checker_case_when_compared_with_script_then_names_its_current_digest():
    digest = hashlib.sha256(SCRIPT.read_bytes()).hexdigest()
    data = tomllib.loads((REPO / "evals/site/checker/case.toml").read_text(encoding="utf-8"))
    patterns = [g["spec"]["pattern"] for g in data["graders"] if g["type"] == "regex" and g["blocking"]]
    assert patterns == [f"^{digest}$"]


def test_unclosed_front_matter_in_html_page_when_pages_checked_then_reported(tmp_path):
    root = build_site(tmp_path)
    page = root / "sections/99-static/index.html"
    page.parent.mkdir(parents=True)
    page.write_text("---\ntitle: Static\n<p>Body</p>\n", encoding="utf-8")
    result = run(root, "pages")
    assert result.returncode == 1
    assert "sections/99-static/index.html:1: front matter is not closed" in result.stdout


def test_reordered_and_flow_entries_when_pages_checked_then_passes(tmp_path):
    root = build_site(tmp_path)
    (root / "_data/pages.yml").write_text(
        '# reading order\n- title: "Introduction"\n  url: "/"\n'
        "- {title: Basics, url: '/sections/01-basics/'}\n"
        "- url: /sections/01-basics/loops.html # the loops page\n"
        '- title: "Loop talk"\n  level: 0\n  url: "/talk/loop-engineering/"\n',
        encoding="utf-8",
    )
    result = run(root, "pages")
    assert result.returncode == 0, result.stdout
    assert "4 pages, 4 listed, 0 findings" in result.stdout


def test_entry_without_url_when_pages_checked_then_reported(tmp_path):
    root = build_site(tmp_path)
    append(root / "_data/pages.yml", '- title: "Orphan"\n')
    result = run(root, "pages")
    assert result.returncode == 1
    assert "_data/pages.yml:9: entry has no url" in result.stdout


def test_page_in_folder_named_vendor_when_pages_checked_then_reported(tmp_path):
    root = build_site(tmp_path)
    page = root / "sections/vendor/bad.md"
    page.parent.mkdir(parents=True)
    page.write_text("No front matter.\n", encoding="utf-8")
    vendored = root / "talk/loop-engineering/slides/vendor/plugin/README.md"
    vendored.parent.mkdir(parents=True)
    vendored.write_text("Vendored file.\n", encoding="utf-8")
    result = run(root, "pages")
    assert result.returncode == 1
    assert "sections/vendor/bad.md:1: page has no front matter" in result.stdout
    assert "slides/vendor" not in result.stdout


def test_reference_unquoted_and_parenthesized_links_when_links_checked_then_dead_ones_reported(tmp_path):
    root = build_site(tmp_path)
    (root / "sections/01-basics/notes_(old).html").write_text("<p>Old</p>\n", encoding="utf-8")
    append(
        root / "sections/01-basics/loops.md",
        "See [missing][gone] and [old](notes_(old).html) and [lost](lost_(old).html).\n\n"
        "[gone]: no-such-page.html\n\n<img src=missing.png>\n",
    )
    result = run(root, "links")
    assert result.returncode == 1
    lines = result.stdout.splitlines()
    assert "sections/01-basics/loops.md:9: link target does not resolve: lost_(old).html" in lines
    assert "sections/01-basics/loops.md:11: link target does not resolve: no-such-page.html" in lines
    assert "sections/01-basics/loops.md:13: link target does not resolve: missing.png" in lines
    assert "notes_(old).html" not in result.stdout


def test_marker_in_double_backtick_span_and_mixed_fence_when_text_checked_then_passes(tmp_path):
    root = build_site(tmp_path)
    append(
        root / "sections/01-basics/loops.md",
        "Write ``a `TODO` b`` here.\n\n```\n~~~\nTBD inside\n```\n",
    )
    result = run(root, "text")
    assert result.returncode == 0, result.stdout


def test_marker_after_closed_fence_when_text_checked_then_reported(tmp_path):
    root = build_site(tmp_path)
    append(root / "sections/01-basics/loops.md", "~~~~\ncode\n~~~~\nTBD after.\n")
    result = run(root, "text")
    assert result.returncode == 1
    assert "sections/01-basics/loops.md:12: placeholder marker: TBD" in result.stdout


def test_email_in_front_matter_and_international_email_and_bracketed_path_when_text_checked_then_reported(tmp_path):
    root = build_site(tmp_path)
    replace(root / "sections/01-basics/loops.md", 'title: "Loops"\n', 'title: "Loops"\nauthor: me@site.io\n')
    append(root / "sections/01-basics/loops.md", "Write to person@\u4f8b\u3048.\u30c6\u30b9\u30c8.\nSee [/data/private/site].\n")
    result = run(root, "text")
    assert result.returncode == 1
    lines = result.stdout.splitlines()
    assert "sections/01-basics/loops.md:3: email address: me@site.io" in lines
    assert "sections/01-basics/loops.md:10: email address: person@\u4f8b\u3048.\u30c6\u30b9\u30c8" in lines
    assert "sections/01-basics/loops.md:11: absolute local path: /data/" in lines


def test_home_relative_and_url_paths_when_text_checked_then_passes(tmp_path):
    root = build_site(tmp_path)
    append(root / "sections/01-basics/loops.md", "Keep state in ~/data/loop or read example.org/data/x.\n")
    result = run(root, "text")
    assert result.returncode == 0, result.stdout


def test_comment_only_speaker_notes_when_deck_checked_then_reported(tmp_path):
    root = build_site(tmp_path)
    replace(root / "talk/loop-engineering/slides/slides.md", "Note:\nSpeaker notes for s4.\n", "Note:\n<!-- later -->\n")
    result = run(root, "deck")
    assert result.returncode == 1
    assert "slide has an empty Note: block" in result.stdout


def test_navigation_ids_in_yaml_forms_when_deck_checked_then_unknown_reported_and_comments_ignored(tmp_path):
    root = build_site(tmp_path)
    (root / "_data/loop_slides.yml").write_text(
        'url: "/talk/loop-engineering/slides/"\npages:\n'
        "  \"/talk/loop-engineering/\": { id: 's1', title: 'Slide s1' }\n"
        '  "/sections/01-basics/": { id: s2, title: "Slide s2" }  # id: "old"\n'
        "  \"/sections/01-basics/loops.html\": { id: 'gone', title: 'Removed' }\n",
        encoding="utf-8",
    )
    result = run(root, "deck")
    assert result.returncode == 1
    assert "_data/loop_slides.yml:5: slide id gone is not in the deck" in result.stdout
    assert "slide id old" not in result.stdout
    assert "slide id s1 is not" not in result.stdout
    assert "slide id s2 is not" not in result.stdout


def test_uppercase_and_parenthesized_citations_when_sources_checked_then_unlisted_reported(tmp_path):
    root = build_site(tmp_path)
    append(root / "docs/research/sources-verified.md", "| Prefix | https://example.org/a_(b |\n")
    page = root / "sections/20-loops/index.md"
    page.parent.mkdir(parents=True)
    page.write_text(
        "Known: HTTPS://Example.org/verified-source.\n"
        "New: HTTPS://example.org/source\n"
        "Paper: [it](https://example.org/a_(b))\n",
        encoding="utf-8",
    )
    result = run(root, "sources")
    assert result.returncode == 1
    lines = result.stdout.splitlines()
    assert "sections/20-loops/index.md:2: source not in docs/research/sources-verified.md: https://example.org/source" in lines
    assert "sections/20-loops/index.md:3: source not in docs/research/sources-verified.md: https://example.org/a_(b)" in lines
    assert not any(":1: source not in" in line for line in lines)


def test_non_standard_constant_in_state_when_steps_checked_then_reported(tmp_path):
    root = build_site(tmp_path)
    (root / "viz/loop/src/scenario.json").write_text(
        json.dumps([step("goal"), dict(step("measure"), state={"best": float("nan")})]), encoding="utf-8"
    )
    result = run(root, "steps")
    assert result.returncode == 1
    assert "viz/loop/src/scenario.json:1: scenario is not valid JSON: NaN is not a JSON value" in result.stdout


def test_deck_source_with_front_matter_when_pages_checked_then_not_read_as_a_page(tmp_path):
    root = build_site(tmp_path)
    deck = root / "talk/loop-engineering/slides/slides.md"
    deck.write_text("---\nlayout: none\n---\n\n" + deck.read_text(encoding="utf-8"), encoding="utf-8")
    result = run(root, "pages")
    assert result.returncode == 0, result.stdout
    assert "4 pages, 4 listed, 0 findings" in result.stdout


def test_null_and_comment_only_metadata_when_pages_checked_then_reported_missing(tmp_path):
    root = build_site(tmp_path)
    replace(root / "sections/01-basics/loops.md", 'title: "Loops"\n', "title: null\n")
    replace(root / "sections/01-basics/loops.md", "nav_order: 1\n", "nav_order: ~\n")
    replace(root / "sections/01-basics/overview.md", 'last_updated: "2026-12-01"\n', "last_updated: # later\n")
    result = run(root, "pages")
    assert result.returncode == 1
    lines = result.stdout.splitlines()
    assert "sections/01-basics/loops.md:1: front matter has no title" in lines
    assert "sections/01-basics/loops.md:1: front matter has no nav_order" in lines
    assert "sections/01-basics/overview.md:1: front matter has no last_updated" in lines


def test_quoted_null_parent_when_pages_checked_then_kept_as_text(tmp_path):
    root = build_site(tmp_path)
    replace(root / "sections/01-basics/loops.md", 'parent: "Basics"\n', 'parent: "null"\n')
    result = run(root, "pages")
    assert result.returncode == 1
    assert "sections/01-basics/loops.md:3: parent has no page titled 'null'" in result.stdout


def test_uppercase_attributes_and_schemes_when_links_checked_then_dead_reported_and_external_skipped(tmp_path):
    root = build_site(tmp_path)
    append(
        root / "talk/loop-engineering/slides/index.html",
        '<a HREF="missing.html">x</a><img SRC="gone.png"><a href="HTTPS://Example.org/page">y</a>\n',
    )
    result = run(root, "links")
    assert result.returncode == 1
    lines = result.stdout.splitlines()
    assert "talk/loop-engineering/slides/index.html:2: link target does not resolve: missing.html" in lines
    assert "talk/loop-engineering/slides/index.html:2: link target does not resolve: gone.png" in lines
    assert "Example.org" not in result.stdout


def test_link_escaping_the_repository_when_links_checked_then_reported(tmp_path):
    root = build_site(tmp_path)
    escape = "../" * (len(tmp_path.parts) + 2) + "etc/passwd"
    append(root / "sections/01-basics/loops.md", f"See [host]({escape}) and [root](/../../etc/passwd).\n")
    result = run(root, "links")
    assert result.returncode == 1
    lines = result.stdout.splitlines()
    assert f"sections/01-basics/loops.md:9: link target is outside the repository: {escape}" in lines
    assert "sections/01-basics/loops.md:9: link target is outside the repository: /../../etc/passwd" in lines


def test_file_uri_and_domain_literal_email_when_text_checked_then_reported(tmp_path):
    root = build_site(tmp_path)
    append(root / "sections/01-basics/loops.md", "Open file:///home/user/site and FILE:/data/x.\nMail user@[192.0.2.1].\n")
    result = run(root, "text")
    assert result.returncode == 1
    lines = result.stdout.splitlines()
    assert "sections/01-basics/loops.md:9: absolute local path: file:///home/" in lines
    assert "sections/01-basics/loops.md:10: email address: user@[192.0.2.1]" in lines


def test_web_url_with_home_path_when_text_checked_then_passes(tmp_path):
    root = build_site(tmp_path)
    append(root / "sections/01-basics/loops.md", "Read https://example.org/home/page and https://example.org/data/x.\n")
    result = run(root, "text")
    assert result.returncode == 0, result.stdout


def test_marker_and_email_in_html_code_and_pre_when_text_checked_then_passes(tmp_path):
    root = build_site(tmp_path)
    append(
        root / "sections/01-basics/loops.md",
        "Run <code>notify someone@example.com</code> now.\n\n<pre>\nTODO: fill\nme@example.org\n</pre>\n",
    )
    result = run(root, "text")
    assert result.returncode == 0, result.stdout


def test_entity_only_speaker_notes_when_deck_checked_then_reported(tmp_path):
    root = build_site(tmp_path)
    replace(root / "talk/loop-engineering/slides/slides.md", "Note:\nSpeaker notes for s4.\n", "Note:\n&nbsp;\n")
    result = run(root, "deck")
    assert result.returncode == 1
    assert "slide has an empty Note: block" in result.stdout


def test_slide_id_only_in_code_or_notes_when_deck_checked_then_slide_has_no_id(tmp_path):
    root = build_site(tmp_path)
    deck = root / "talk/loop-engineering/slides/slides.md"
    replace(deck, '<!-- .slide: id="s4" -->\n', '```\n<!-- .slide: id="s4" -->\n```\n')
    replace(deck, '<!-- .slide: id="s5" -->\n', "")
    replace(deck, "Note:\nSpeaker notes for s5.\n", 'Note:\nSpeaker notes. <!-- .slide: id="s5" -->\n')
    result = run(root, "deck")
    assert result.returncode == 1
    assert result.stdout.count("slide has no id") == 2


def test_navigation_title_holding_id_text_when_deck_checked_then_not_read_as_an_id(tmp_path):
    root = build_site(tmp_path)
    (root / "_data/loop_slides.yml").write_text(
        'pages:\n  "/talk/loop-engineering/": { id: s1, title: "Slide id: not-a-slide" }\n'
        "  \"/sections/01-basics/\": { title: 'see, id: gone', id: s2 }\n",
        encoding="utf-8",
    )
    result = run(root, "deck")
    assert result.returncode == 0, result.stdout


def test_trailing_slash_alias_when_sources_checked_then_reported(tmp_path):
    root = build_site(tmp_path)
    page = root / "sections/22-shipping/index.md"
    page.parent.mkdir(parents=True)
    page.write_text(f"See {VERIFIED_URL}/ for it.\n", encoding="utf-8")
    result = run(root, "sources")
    assert result.returncode == 1
    assert f"sections/22-shipping/index.md:1: source not in docs/research/sources-verified.md: {VERIFIED_URL}/" in result.stdout


def test_url_listed_only_in_comment_or_prose_when_sources_checked_then_reported(tmp_path):
    root = build_site(tmp_path)
    append(
        root / "docs/research/sources-verified.md",
        "<!--\n| Hidden | https://example.org/hidden |\n-->\nAlso see https://example.org/prose.\n",
    )
    page = root / "sections/23-packages/index.md"
    page.parent.mkdir(parents=True)
    page.write_text("Hidden: https://example.org/hidden\nProse: https://example.org/prose\n", encoding="utf-8")
    result = run(root, "sources")
    assert result.returncode == 1
    lines = result.stdout.splitlines()
    assert "sections/23-packages/index.md:1: source not in docs/research/sources-verified.md: https://example.org/hidden" in lines
    assert "sections/23-packages/index.md:2: source not in docs/research/sources-verified.md: https://example.org/prose" in lines
    assert "1 listed" in result.stdout


def test_quoted_keys_and_whitespace_values_when_pages_checked_then_keys_read_and_blanks_missing(tmp_path):
    root = build_site(tmp_path)
    replace(root / "sections/01-basics/loops.md", 'title: "Loops"\n', '"title": "Loops"\n')
    replace(root / "sections/01-basics/overview.md", 'title: "Basics"\n', 'title: "   "\n')
    result = run(root, "pages")
    assert "sections/01-basics/loops.md:1: front matter has no title" not in result.stdout
    assert "sections/01-basics/overview.md:1: front matter has no title" in result.stdout


def test_link_tag_outside_repository_and_colon_schemes_when_links_checked_then_tag_reported(tmp_path):
    root = build_site(tmp_path)
    append(root / "sections/01-basics/loops.md", "See {% link /etc/passwd %}, [mail](MAILTO:x) and [tel](tel:123).\n")
    result = run(root, "links")
    assert result.returncode == 1
    lines = result.stdout.splitlines()
    assert "sections/01-basics/loops.md:9: link tag target does not exist: /etc/passwd" in lines
    assert len([line for line in lines if ": link" in line]) == 1


def test_multiline_code_span_and_localhost_uri_and_entity_dash_when_text_checked(tmp_path):
    root = build_site(tmp_path)
    append(root / "sections/01-basics/loops.md", "Run `notify\nme@example.com` now.\n")
    assert run(root, "text").returncode == 0
    append(root / "sections/01-basics/loops.md", "\nOpen file://localhost/home/user/site and A &mdash; B.\n")
    result = run(root, "text")
    lines = result.stdout.splitlines()
    assert "sections/01-basics/loops.md:12: absolute local path: file://localhost/home/" in lines
    assert "sections/01-basics/loops.md:12: em dash" in lines


def test_fenced_separator_note_and_unterminated_directive_when_deck_checked(tmp_path):
    root = build_site(tmp_path)
    deck = root / "talk/loop-engineering/slides/slides.md"
    replace(deck, "- One point about s2\n", "- One point about s2\n\n```\n\n---\n\n```\n")
    assert run(root, "deck").returncode == 0
    replace(deck, "Note:\nSpeaker notes for s4.\n", "```\nNote:\nSpeaker notes for s4.\n```\n")
    replace(deck, '<!-- .slide: id="s5" -->\n', '<!-- .slide: id="s5"\n')
    result = run(root, "deck")
    assert result.returncode == 1
    assert "slide has no Note: block" in result.stdout
    assert "slide has no id" in result.stdout


def test_pipe_line_outside_a_table_when_sources_checked_then_not_verified(tmp_path):
    root = build_site(tmp_path)
    append(root / "docs/research/sources-verified.md", "\n| https://example.org/loose |\n")
    page = root / "sections/21-x/index.md"
    page.parent.mkdir(parents=True)
    page.write_text("Loose: https://example.org/loose\n", encoding="utf-8")
    result = run(root, "sources")
    assert result.returncode == 1
    assert "https://example.org/loose" in result.stdout


def test_escaped_yaml_scalars_when_pages_checked_then_escapes_decoded(tmp_path):
    root = build_site(tmp_path)
    replace(root / "sections/01-basics/loops.md", 'parent: "Basics"\n', 'parent: "Ba\\u0073ics"\n')
    replace(root / "_data/pages.yml", 'title: "Basics"\n', 'title: "Ba\\x73ics"\n')
    assert run(root, "pages").returncode == 0
    replace(root / "sections/01-basics/overview.md", 'title: "Basics"\n', 'title: "\\u0020"\n')
    result = run(root, "pages")
    assert "sections/01-basics/overview.md:1: front matter has no title" in result.stdout


def test_literal_bracket_paren_and_split_html_attribute_when_links_checked(tmp_path):
    root = build_site(tmp_path)
    append(root / "sections/01-basics/loops.md", "A stray ](nowhere) and \\[x](gone) are text.\n")
    assert run(root, "links").returncode == 0
    append(root / "sections/01-basics/loops.md", 'A [label that\nwraps](absent.html) and <a href=\n"missing.html">x</a>.\n')
    result = run(root, "links")
    lines = result.stdout.splitlines()
    assert "sections/01-basics/loops.md:11: link target does not resolve: absent.html" in lines
    assert "sections/01-basics/loops.md:11: link target does not resolve: missing.html" in lines
    assert len([line for line in lines if ": link" in line]) == 2


def test_quoted_id_key_when_deck_checked_then_dead_id_reported(tmp_path):
    root = build_site(tmp_path)
    (root / "_data/loop_slides.yml").write_text(
        'url: "/talk/loop-engineering/slides/"\npages:\n'
        '  "/talk/loop-engineering/": { "id": "not-a-slide", title: "A" }\n'
        "  \"/sections/01-basics/\": { 'id': s2, title: \"B\" }\n",
        encoding="utf-8",
    )
    result = run(root, "deck")
    assert "_data/loop_slides.yml:3: slide id not-a-slide is not in the deck" in result.stdout
    assert "slide id s2 is not" not in result.stdout


def test_table_with_mismatched_delimiter_when_sources_checked_then_not_verified(tmp_path):
    root = build_site(tmp_path)
    append(root / "docs/research/sources-verified.md", "\n| Header |\n|---|---|\n| https://example.org/mismatch |\n")
    page = root / "sections/21-x/index.md"
    page.parent.mkdir(parents=True)
    page.write_text("Cited: https://example.org/mismatch\n", encoding="utf-8")
    result = run(root, "sources")
    assert result.returncode == 1
    assert "https://example.org/mismatch" in result.stdout


def test_escaped_quotes_before_a_hash_when_pages_checked_then_value_kept_whole(tmp_path):
    root = build_site(tmp_path)
    for path in ("sections/01-basics/overview.md", "_data/pages.yml"):
        replace(root / path, 'title: "Basics"\n', 'title: "Basics \\"core\\" # one"\n')
    replace(root / "sections/01-basics/loops.md", 'parent: "Basics"\n', "parent: 'Basics \"core\" # one'\n")
    assert run(root, "pages").stdout.splitlines()[1:] == []
    replace(root / "sections/01-basics/loops.md", "parent: 'Basics \"core\" # one'\n", "parent: 'It''s # gone'\n")
    assert 'parent has no page titled "It\'s # gone"' in run(root, "pages").stdout


def test_site_absolute_and_multiline_liquid_and_spaced_paragraph_when_links_checked(tmp_path):
    root = build_site(tmp_path)
    append(root / "sections/01-basics/loops.md", "See [loops](/sections/01-basics/loops.html) and ![a](/assets/loop.svg).\n")
    append(root / "sections/01-basics/loops.md", "An [open bracket\n  \nthen](gone) stays text.\n")
    assert run(root, "links").stdout.splitlines()[1:] == []
    append(root / "sections/01-basics/loops.md", "Go [home]({{ '/missing/'\n  | relative_url }}).\n")
    result = run(root, "links")
    assert result.stdout.splitlines()[1:] == ["sections/01-basics/loops.md:13: relative_url target does not resolve: /missing/"]


def test_zero_width_only_note_when_deck_checked_then_note_empty(tmp_path):
    root = build_site(tmp_path)
    replace(root / "talk/loop-engineering/slides/slides.md", "Speaker notes for s3.\n", "&#8203;\n")
    result = run(root, "deck")
    assert result.returncode == 1
    assert "slide has an empty Note: block" in result.stdout


def test_data_row_with_wrong_cell_count_when_sources_checked_then_not_verified(tmp_path):
    root = build_site(tmp_path)
    append(root / "docs/research/sources-verified.md", "| https://example.org/short |\n")
    page = root / "sections/21-x/index.md"
    page.parent.mkdir(parents=True)
    page.write_text("Cited: https://example.org/short\n", encoding="utf-8")
    result = run(root, "sources")
    assert result.returncode == 1
    assert "https://example.org/short" in result.stdout


def test_prefixed_attributes_when_links_checked_then_not_read_as_href(tmp_path):
    root = build_site(tmp_path)
    append(root / "sections/01-basics/loops.md", '<img data-src="lazy.png" src="../../assets/loop.svg"> <a data-href="gone" xlink:href="gone2">x</a>\n')
    assert run(root, "links").stdout.splitlines()[1:] == []


def test_escaped_quotes_in_a_title_when_deck_checked_then_no_phantom_id(tmp_path):
    root = build_site(tmp_path)
    (root / "_data/loop_slides.yml").write_text(
        'url: "/talk/loop-engineering/slides/"\npages:\n'
        '  "/talk/loop-engineering/": { title: "A \\" id: ghost", id: "s1" }\n'
        "  \"/sections/01-basics/\": { title: 'It''s id: ghost2', id: s2 }\n",
        encoding="utf-8",
    )
    assert run(root, "deck").stdout.splitlines()[1:] == []
