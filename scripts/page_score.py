#!/usr/bin/env python3
"""Turn the page judge's verdicts into scores, and compare two score sets with the keep rule.

    page_score.py <baseline run> <candidate run> [--needed <file>]
        one row per page: score before, score after, criteria that changed
        exit 0 keep, 3 hold (changed verdicts awaiting more readings), 4 revert, 2 refused
    page_score.py table <run> [--out <file>]
        the score table of one run, one row per page, with the judge's sentence per failed criterion
    page_score.py observations <run> [<run> ...]
        the runs' verdicts as lines in the engine's observation format, for `eval-ratchet calibrate`

A run is a directory of verdict files written by page_judge.py, or its name under
evals/quality/runs/. The band rules are those of docs/adr/0009-page-quality-loop.md.

The keep rule reads a changed verdict more than once. Where the candidate's first reading of
a criterion differs from the verdict stored for the kept version, in either direction, the
criterion is read twice more and the majority of three is the candidate's verdict. If the
three split two to one it is read twice more and the majority of five is the verdict. The
comparison holds until those readings exist. Criteria decided by measurement are not read again.
Runs made before this rule hold one second reading of a drop, which stands only if both fail.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RUNS = ROOT / "evals" / "quality" / "runs"
CRITERIA = ROOT / "evals" / "quality" / "criteria.json"
LABEL_INDEX = ROOT / "evals" / "quality" / "labels" / "index.json"
KEEP, REFUSED, HOLD, REVERT = 0, 2, 3, 4


def rubric() -> dict:
    return json.loads(CRITERIA.read_text(encoding="utf-8"))


def run_dir(name: str) -> Path:
    path = Path(name)
    if not path.is_dir():
        path = RUNS / name
    if not path.is_dir():
        raise SystemExit(f"no run directory {name}")
    return path


def load_run(path: Path) -> dict[str, dict]:
    found = {}
    for file in sorted(path.glob("*.json")):
        if file.name == "run.json" or file.name.endswith(".manifest.json"):
            continue
        found[file.stem] = json.loads(file.read_text(encoding="utf-8"))
    if not found:
        raise SystemExit(f"no verdict files in {path}")
    return found


def readings(row: dict) -> list[dict]:
    more = [row["confirm"]] if row.get("confirm") else []
    return [{"verdict": row["verdict"], "reason": row["reason"]}, *more, *row.get("readings", [])]


def settled(row: dict) -> str:
    votes = [r["verdict"] for r in readings(row)]
    if len(votes) == 2:
        return "fail" if votes == ["fail", "fail"] else "pass"
    return "fail" if votes.count("fail") * 2 > len(votes) else "pass"


def owed(row: dict) -> int:
    if row.get("decided_by") != "judge":
        return 0
    votes = [r["verdict"] for r in readings(row)]
    if len(votes) < 3:
        return 3 - len(votes)
    if len(votes) < 5 and len(set(votes[:3])) > 1:
        return 5 - len(votes)
    return 0


def sentence(row: dict) -> str:
    return next(r["reason"] for r in readings(row) if r["verdict"] == settled(row))


def stands(row: dict) -> bool:
    return settled(row) == "fail"


def failed(page: dict) -> dict[int, dict]:
    return {row["id"]: row for row in page["criteria"] if stands(row)}


def score(page: dict, rules: dict) -> tuple[int, int]:
    fails = set(failed(page))
    total = len(page["criteria"])
    if fails & set(rules["gates"]):
        band = 1
    elif fails & set(rules["teaching"]):
        band = 2
    else:
        band = 3
    return band, total - len(fails)


def shown(page: dict, rules: dict) -> str:
    band, passed = score(page, rules)
    return f"{band}/5 ({passed} of {len(page['criteria'])})"


def judge_ids(run: dict[str, dict]) -> set[str]:
    return {page["judge"]["id"] for page in run.values()}


def human_passes() -> set[tuple[str, int]]:
    if not LABEL_INDEX.is_file():
        return set()
    rows = json.loads(LABEL_INDEX.read_text(encoding="utf-8"))
    return {
        (r["page"], r["criterion"])
        for r in rows
        if r.get("source_kind") == "human-outcome" and r.get("verdict") == "pass"
    }


def cmd_compare(args) -> int:
    rules = rubric()
    base, cand = load_run(run_dir(args.baseline)), load_run(run_dir(args.candidate))
    ids = judge_ids(base) | judge_ids(cand)
    if len(ids) != 1:
        print(f"refused: the runs were judged by different judges ({', '.join(sorted(ids))})")
        return REFUSED
    labelled = human_passes()
    pending: list[dict] = []
    dropped_pages = 0
    print("| Page | Before | After | Criteria that changed |")
    print("|---|---|---|---|")
    for slug in sorted(set(base) | set(cand)):
        if slug not in cand:
            print(f"| {slug} | {shown(base[slug], rules)} | not judged | |")
            continue
        after = cand[slug]
        if slug not in base:
            print(f"| {after['page']} | new | {shown(after, rules)} | |")
            continue
        before = base[slug]
        stored = {row["id"]: row for row in before["criteria"]}
        kept = {i: settled(row) for i, row in stored.items()}
        notes = []
        waiting = 0
        for row in after["criteria"]:
            i, now = row["id"], settled(row)
            fresh = row != stored.get(i)
            differs = fresh and row["verdict"] != kept.get(i, row["verdict"])
            broke = fresh and row["verdict"] == "fail" and (after["page"], i) in labelled
            count = len(readings(row))
            more = owed(row) if differs or broke else 0
            if more:
                pending.append({"slug": slug, "criterion": i, "readings": more})
                waiting += 1
            if now != kept.get(i, now):
                word = "passes" if now == "pass" else "fails"
                notes.append(f"{i} now {word} ({count} reading{'s' if count > 1 else ''})")
            elif differs:
                notes.append(f"{i} unchanged ({count} readings)")
        sb, sa = score(before, rules), score(after, rules)
        broke_label = [i for i in failed(after) if (after["page"], i) in labelled]
        drop = sa < sb or bool(broke_label)
        note = ""
        if waiting:
            note = f" ({waiting} awaiting more readings)"
        elif drop:
            note = " (drop)"
        if drop:
            dropped_pages += 1
        print(f"| {after['page']} | {shown(before, rules)} | {shown(after, rules)} | {', '.join(notes)}{note} |")
    if pending:
        if args.needed:
            Path(args.needed).write_text(json.dumps(pending, indent=1) + "\n", encoding="utf-8")
        calls = sum(p["readings"] for p in pending)
        print(f"\nhold: {len(pending)} changed verdicts await {calls} more readings (page_judge.py reread)")
        return HOLD
    if dropped_pages:
        print(f"\nrevert: {dropped_pages} page(s) score lower than the kept version")
        return REVERT
    print("\nkeep: no page scores lower than the kept version")
    return KEEP


def cell(text: str) -> str:
    return text.replace("|", "\\|").replace("\n", " ").replace("\u2014", ", ")


def cmd_table(args) -> int:
    rules = rubric()
    path = run_dir(args.run)
    run = load_run(path)
    meta_file = path / "run.json"
    meta = json.loads(meta_file.read_text(encoding="utf-8")) if meta_file.is_file() else {}
    judge = next(iter(run.values()))["judge"]
    commit = meta.get("site_commit") or path.name
    lines = [
        f"# Page scores at `{commit}`",
        "",
        f"Judge `{judge['id']}`, model `{judge['model']}`, mode `{judge['mode']}`. "
        f"{len(run)} pages. Verdict files: `evals/quality/runs/{path.name}/`.",
        "",
        "A score is a band out of 5 and, inside it, the criteria passed out of 12. The judge alone",
        "never gives more than 3/5. Each failed criterion carries the one sentence the judge wrote,",
        "or, for a criterion decided by measurement, what the capture measured.",
        "",
        "| Page | Score | Failed criteria |",
        "|---|---|---|",
    ]
    bands: dict[int, int] = {}
    fail_counts: dict[int, int] = {}
    order = sorted(run.values(), key=lambda p: (score(p, rules), p["page"]))
    for page in order:
        band, _ = score(page, rules)
        bands[band] = bands.get(band, 0) + 1
        fails = failed(page)
        for i in fails:
            fail_counts[i] = fail_counts.get(i, 0) + 1
        why = "<br>".join(f"{i} {row['name']}: {cell(sentence(row))}" for i, row in sorted(fails.items()))
        title = cell(page.get("title", "").split(" | ")[0] or page["page"])
        lines.append(f"| {title} (`{page['page']}`) | {shown(page, rules)} | {why or 'none'} |")
    lines += ["", "## Pages per band", "", "| Band | Pages |", "|---|---|"]
    lines += [f"| {band}/5 | {bands.get(band, 0)} |" for band in (1, 2, 3)]
    lines += ["", "## Pages failing each criterion", "", "| Criterion | Pages failing, of " + str(len(run)) + " |", "|---|---|"]
    lines += [f"| {c['id']} {c['name']} | {fail_counts.get(c['id'], 0)} |" for c in rules["criteria"]]
    flat = [f"{c['id']} {c['name']}" for c in rules["criteria"] if fail_counts.get(c["id"], 0) == len(run) > 1]
    if flat:
        lines += [
            "",
            f"Failed on every page: {', '.join(flat)}. A criterion that fails everywhere does not tell pages",
            "apart in this run. Whether the pages or the judge is the cause is a calibration question:",
            "the judge is run on a reference fixture written to pass every criterion.",
        ]
    again = [(page, row) for page in order for row in page["criteria"] if row.get("confirm")]
    if again:
        lines += [
            "",
            "## Second readings",
            "",
            "A criterion that dropped against the last kept version is judged once more. The fail counts",
            "above only if the second reading also fails. These calls are not in the cost of the run.",
            "",
            "| Page | Criterion | First reading | Second reading | Counts as |",
            "|---|---|---|---|---|",
        ]
        for page, row in again:
            second = row["confirm"]
            lines.append(
                f"| `{page['page']}` | {row['id']} {row['name']} | {row['verdict']}: {cell(row['reason'])} "
                f"| {second['verdict']}: {cell(second['reason'])} | {'fail' if stands(row) else 'pass'} |"
            )
    many = [(page, row) for page in order for row in page["criteria"] if row.get("readings")]
    if many:
        lines += [
            "",
            "## Verdicts read more than once",
            "",
            "Where the first reading of a criterion differed from the verdict stored for the last kept",
            "version, it was read twice more, and twice more again if the three split. The majority is",
            "the verdict counted above.",
            "",
            "| Page | Criterion | Readings, in order | Counts as |",
            "|---|---|---|---|",
        ]
        for page, row in many:
            votes = [r["verdict"] for r in readings(row)]
            lines.append(
                f"| `{page['page']}` | {row['id']} {row['name']} | {len(votes)}: {', '.join(votes)} | {settled(row)} |"
            )
    carried = [page for page in order if page.get("carried_from")]
    if carried:
        lines += [
            "",
            "## Verdicts carried from an earlier run",
            "",
            f"{len(carried)} of the {len(run)} pages have a capture that is byte for byte the one an earlier run",
            "judged with this judge. Their first readings are that run's and were not made again here. Their",
            "calls are in that run's cost and not in the cost below.",
            "",
            "| Page | Judged at |",
            "|---|---|",
        ]
        lines += [f"| `{page['page']}` | `{page['carried_from']}` |" for page in carried]
    usage = meta.get("usage")
    if usage:
        cost = usage.get("cost_usd")
        priced = f"{cost:.2f} US dollars at list price" if cost is not None else "not priced"
        lines += [
            "",
            "## Cost of the run",
            "",
            f"{usage['calls']} model calls, {usage['input_tokens']} input tokens, "
            f"{usage['cache_write_tokens']} written to the prompt cache, {usage['cache_read_tokens']} read from it, "
            f"{usage['output_tokens']} output tokens: {priced}.",
        ]
        again_usage = meta.get("rereads")
        if again_usage:
            again_cost = again_usage.get("cost_usd")
            again_priced = f"{again_cost:.2f} US dollars" if again_cost is not None else "not priced"
            lines.append(f"Further readings for the keep rule: {again_usage['calls']} model calls, {again_priced}.")
        if meta.get("price_source") and cost is not None:
            lines.append(f"Price source: {meta['price_source']}.")
    text = "\n".join(lines) + "\n"
    if args.out:
        Path(args.out).write_text(text, encoding="utf-8")
    else:
        sys.stdout.write(text)
    return 0


def cmd_observations(args) -> int:
    seen = set()
    for name in args.runs:
        for page in load_run(run_dir(name)).values():
            for row in page["criteria"]:
                line = {
                    "schema_version": 1,
                    "judge_id": page["judge"]["id"],
                    "item_sha256": row["item_sha256"],
                    "verdict": row["verdict"],
                }
                text = json.dumps(line, sort_keys=True)
                if text not in seen:
                    seen.add(text)
                    print(text)
    return 0


def main() -> int:
    argv = sys.argv[1:]
    if argv and argv[0] == "table":
        ap = argparse.ArgumentParser(prog="page_score.py table")
        ap.add_argument("run")
        ap.add_argument("--out")
        return cmd_table(ap.parse_args(argv[1:]))
    if argv and argv[0] == "observations":
        ap = argparse.ArgumentParser(prog="page_score.py observations")
        ap.add_argument("runs", nargs="+")
        return cmd_observations(ap.parse_args(argv[1:]))
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("baseline")
    ap.add_argument("candidate")
    ap.add_argument("--needed", help="write the changed verdicts that need more readings here")
    return cmd_compare(ap.parse_args(argv))


if __name__ == "__main__":
    sys.exit(main())
