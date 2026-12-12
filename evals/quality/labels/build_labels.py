"""Write labels.jsonl and index.json from the labelled rows and the fixtures.

    python3 -I evals/quality/labels/build_labels.py

A label names its item by digest, so each labelled page must have been judged first: the digest
is read from the verdict file of the run at the labelled commit (evals/quality/runs/<commit>/).
labelled.json holds the rows of verdicts.md as data. Each fixture's expected.json holds the
verdicts the fixture was written to get. index.json says which page, commit and criterion each
digest stands for, since a label line carries the digest alone.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
QUALITY = HERE.parent
RUNS = QUALITY / "runs"
FIXTURES = QUALITY / "fixtures"


def slug(path: str) -> str:
    s = re.sub(r"\.html$", "", path.strip("/"))
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-") or "index"


def digest(run: str, page_slug: str, criterion: int) -> str | None:
    file = RUNS / run / f"{page_slug}.json"
    if not file.is_file():
        return None
    verdict = json.loads(file.read_text(encoding="utf-8"))
    for row in verdict["criteria"]:
        if row["id"] == criterion:
            return row["item_sha256"]
    return None


def main() -> int:
    rows = []
    missing = []
    for item in json.loads((HERE / "labelled.json").read_text(encoding="utf-8")):
        found = digest(item["commit"], slug(item["page"]), item["criterion"])
        if found is None:
            missing.append(f"{item['page']} at {item['commit']}, criterion {item['criterion']}")
            continue
        rows.append({**item, "item_sha256": found})
    for expected in sorted(FIXTURES.glob("*/expected.json")):
        name = expected.parent.name
        data = json.loads(expected.read_text(encoding="utf-8"))
        for criterion, verdict in sorted(data["criteria"].items(), key=lambda kv: int(kv[0])):
            found = digest("fixtures", f"sections-90-fixtures-{name}", int(criterion))
            if found is None:
                missing.append(f"fixture {name}, criterion {criterion}")
                continue
            rows.append({
                "page": f"fixture: {name}",
                "commit": "fixtures",
                "criterion": int(criterion),
                "verdict": verdict,
                "source_kind": "anchor",
                "labeller_id": "fixture-author",
                "item_sha256": found,
            })
    lines = [
        json.dumps(
            {
                "schema_version": 1,
                "item_sha256": r["item_sha256"],
                "verdict": r["verdict"],
                "labeller_id": r["labeller_id"],
                "source_kind": r["source_kind"],
            },
            sort_keys=True,
        )
        for r in rows
    ]
    (HERE / "labels.jsonl").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (HERE / "index.json").write_text(json.dumps(rows, indent=1) + "\n", encoding="utf-8")
    print(f"labels: {len(rows)} written, {len(missing)} without a judged item")
    for m in missing:
        print(f"  not judged: {m}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
