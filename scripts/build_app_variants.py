#!/usr/bin/env python3
from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SOURCE = REPO / "viz/loop"
COPY = ("index.html", "package.json", "vite.config.js", "src", "public")
OVERLAY_APP = Path("loop-visualization/app")

VARIANTS: dict[tuple[str, str], list[tuple[str, str, str]]] = {
    ("walk", "jump-across-the-loop"): [
        ("src/main.js", "const steps = runLoop();", "const steps = runLoop();\n[steps[1], steps[3]] = [steps[3], steps[1]];"),
    ],
    ("walk", "dead-next-button"): [
        ("src/main.js", '  ui.next.addEventListener("click", () => go(index + 1));\n', ""),
    ],
    ("walk", "page-error-mid-walk"): [
        ("src/main.js", "  document.body.dataset.step = step.id;", '  if (step.id === "round-1-dev") setTimeout(() => { throw new Error("render failed"); });\n  document.body.dataset.step = step.id;'),
    ],
    ("walk", "deep-link-ignored"): [
        ("src/main.js", "  index = fromHash >= 0 ? fromHash : 0;", "  index = fromHash >= 0 ? 0 : 0;"),
    ],
    ("walk", "frozen-highlight"): [
        ("src/main.js", "    const active = id === step.node;", '    const active = id === "goal";'),
    ],
    ("walk", "arrows-in-panel-colour"): [
        ("src/style.css", ".edge {\n  stroke: var(--line);", ".edge {\n  stroke: var(--panel);"),
        ("src/style.css", ".arrowhead {\n  fill: var(--line);", ".arrowhead {\n  fill: var(--panel);"),
    ],
    ("walk", "faint-arrows"): [
        ("src/style.css", ".edge {\n  stroke: var(--line);\n  stroke-width: 3;", ".edge {\n  stroke: var(--line);\n  stroke-width: 3;\n  opacity: 0.3;"),
    ],
    ("walk", "counter-total-grows"): [
        ("src/main.js", "`Step ${index + 1} of ${steps.length}`", "`Step ${index + 1} of ${steps.length + index}`"),
    ],
    ("walk", "back-moves-only-the-counter"): [
        ("src/main.js", "  index = next;\n  render(prev);", "  index = next;\n  if (next < prev) {\n    ui.count.textContent = `Step ${index + 1} of ${steps.length}`;\n    return;\n  }\n  render(prev);"),
    ],
    ("shapes", "counter-hidden"): [
        ("src/main.js", "  ui.count.textContent = `Step ${index + 1} of ${steps.length}`;", "  ui.count.textContent = `Step ${index + 1} of ${steps.length}`;\n  ui.count.style.visibility = \"hidden\";"),
    ],
    ("walk", "first-step-unhighlighted"): [
        ("src/main.js", "    const active = id === step.node;", "    const active = index > 0 && id === step.node;"),
    ],
    ("shapes", "zero-step-total"): [
        ("src/main.js", "`Step ${index + 1} of ${steps.length}`", "`Step ${index + 1} of 0`"),
    ],
    ("shapes", "arrowheads-scaled-by-length"): [
        ("src/graph.js", "  const base = { x: tip.x - ux * ARROW.length, y: tip.y - uy * ARROW.length };", "  const k = len / 200;\n  const base = { x: tip.x - ux * ARROW.length * k, y: tip.y - uy * ARROW.length * k };"),
        ("src/graph.js", "  const px = -uy * (ARROW.width / 2);\n  const py = ux * (ARROW.width / 2);", "  const px = -uy * (ARROW.width / 2) * k;\n  const py = ux * (ARROW.width / 2) * k;"),
    ],
    ("shapes", "labelled-arrows-without-heads"): [
        ("src/main.js", '    const head = svg("polygon",', '    const head = edge.label ? null : svg("polygon",'),
    ],
    ("shapes", "edge-label-on-its-arrow"): [
        ("src/main.js", "        x: vertical ? mid.x + 12 : mid.x,", "        x: mid.x,"),
        ("src/main.js", '        class: `edge-label${vertical ? " side" : ""}`,', '        class: "edge-label",'),
    ],
    ("shapes", "oversized-case-text"): [
        ("src/style.css", "  gap: 0.25rem 0.4rem;\n  font-size: 0.82rem;", "  gap: 0.25rem 0.4rem;\n  font-size: 1.15rem;"),
    ],
    ("shapes", "label-wider-than-node"): [
        ("src/graph.js", 'label: ["Check the", "dev cases"]', 'label: ["Check every one of the", "development cases"]'),
    ],
    ("shapes", "diagram-hidden"): [
        ("src/style.css", ".loop-panel > svg {\n", ".loop-panel > svg {\n  visibility: hidden;\n"),
    ],
    ("shapes", "log-wider-than-its-panel"): [
        ("src/style.css", "  font-size: 0.78rem;\n  width: 100%;", "  font-size: 0.78rem;\n  width: 150%;"),
    ],
    ("numbers", "counter-hidden"): [
        ("src/main.js", "  ui.count.textContent = `Step ${index + 1} of ${steps.length}`;", "  ui.count.textContent = `Step ${index + 1} of ${steps.length}`;\n  ui.count.style.visibility = \"hidden\";"),
    ],
    ("numbers", "typed-in-tally"): [
        ("src/main.js", "`${graded.correct} of ${graded.total} right (${fraction(graded)})`", '"9 of 12 right (0.75)"'),
    ],
    ("numbers", "ratchet-ignores-held-out"): [
        ("src/loop.js", "dev.correct > best.dev.correct && held.correct >= best.held.correct", "dev.correct > best.dev.correct"),
    ],
    ("numbers", "calls-drop-a-rule-word"): [
        ("src/problem.js", "  return rule.some((word) => found.has(word));", "  return rule.slice(0, -1).some((word) => found.has(word));"),
    ],
    ("numbers", "every-label-says-spam"): [
        ("src/main.js", '    label.textContent = c.spam ? "spam" : "not spam";', '    label.textContent = "spam";'),
    ],
    ("numbers", "case-lists-hidden"): [
        ("src/style.css", ".cases {\n  list-style: none;", ".cases {\n  visibility: hidden;\n  list-style: none;"),
    ],
    ("numbers", "faint-case-lists"): [
        ("src/style.css", ".cases {\n  list-style: none;", ".cases {\n  opacity: 0.2;\n  list-style: none;"),
    ],
    ("numbers", "labels-say-ham"): [
        ("src/main.js", '    label.textContent = c.spam ? "spam" : "not spam";', '    label.textContent = c.spam ? "spam" : "ham";'),
    ],
    ("numbers", "round-labels-repeat"): [
        ("src/main.js", '      h.round === 0 ? "Baseline" : String(h.round),', '      "Baseline",'),
    ],
    ("numbers", "translucent-panels-on-white"): [
        ("src/style.css", "  height: 100%;\n  background: var(--bg);", "  height: 100%;\n  background: #ffffff;"),
        ("src/style.css", ".panel {\n  background: var(--panel);", ".panel {\n  background: rgba(0, 0, 0, 0.05);"),
    ],
    ("numbers", "typed-in-control"): [
        ("src/main.js", '`Negative control, "${CONTROL_NAME}": ${c.correct} of ${c.total} development cases right (${fraction(c)}).`', '`Negative control, "${CONTROL_NAME}": 3 of 12 development cases right (0.25).`'),
    ],
}


def build(case: str, name: str, patches: list[tuple[str, str, str]]) -> Path:
    target = REPO / "evals/site" / case / "adversarial" / name / OVERLAY_APP
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp) / "loop"
        work.mkdir()
        for item in COPY:
            src = SOURCE / item
            if src.is_dir():
                shutil.copytree(src, work / item)
            else:
                shutil.copy2(src, work / item)
        (work / "node_modules").symlink_to(SOURCE / "node_modules")
        for rel, old, new in patches:
            path = work / rel
            text = path.read_text(encoding="utf-8")
            if text.count(old) != 1:
                sys.exit(f"{case}/{name}: {rel} does not contain the patched text exactly once")
            path.write_text(text.replace(old, new), encoding="utf-8")
        out = work / "dist"
        subprocess.run(["npx", "vite", "build", "--outDir", str(out), "--emptyOutDir", "--logLevel", "error"], cwd=work, check=True)
        assets = target / "assets"
        if assets.is_dir():
            for old_file in assets.iterdir():
                if old_file.name.startswith("index-") and old_file.suffix in (".js", ".css"):
                    old_file.unlink()
        assets.mkdir(parents=True, exist_ok=True)
        shutil.copy2(out / "index.html", target / "index.html")
        for built in (out / "assets").iterdir():
            shutil.copy2(built, assets / built.name)
    return target


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="build_app_variants.py")
    parser.add_argument("names", nargs="*")
    args = parser.parse_args(argv)
    for (case, name), patches in VARIANTS.items():
        if args.names and name not in args.names:
            continue
        print(f"{case}/{name}: {build(case, name, patches).relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
