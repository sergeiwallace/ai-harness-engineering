#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."
BASE="$(git rev-parse "${1:-origin/main}")"
HEAD_SHA="$(git rev-parse "${2:-HEAD}")"
SUITES="${SITE_SUITES:-site deck browser sources measures}"
ER="${EVAL_RATCHET:-eval-ratchet}"
export PLAYWRIGHT_BROWSERS_PATH="${PLAYWRIGHT_BROWSERS_PATH:-$HOME/.cache/ms-playwright}"
if command -v playwright >/dev/null; then
  PATH="$(dirname "$(readlink -f "$(command -v playwright)")"):$PATH"
fi
OUT="$(mktemp -d)"
trap 'rm -r -- "$OUT"' EXIT

if [[ " $SUITES " == *" browser "* ]]; then
  for sha in "$BASE" "$HEAD_SHA"; do
    mkdir "$OUT/tree"
    git archive "$sha" | tar -x -C "$OUT/tree"
    site-browser-python scripts/browser_check.py build "$OUT/tree" >&2
    rm -r -- "$OUT/tree"
  done
fi

run_id() {
  python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["run"]["run_id"])' "$1"
}

rank() {
  case "$1" in
    0) echo 0 ;;
    3) echo 1 ;;
    4) echo 2 ;;
    *) echo 3 ;;
  esac
}

worst=0
for suite in $SUITES; do
  set +e
  $ER run --suite "$suite" --arm baseline --commit "$BASE" --json >"$OUT/base.json" 2>"$OUT/base.log"
  base_rc=$?
  $ER run --suite "$suite" --arm candidate --candidate-dimension harness_commit --commit "$HEAD_SHA" --json >"$OUT/head.json" 2>"$OUT/head.log"
  head_rc=$?
  set -e
  if [[ $base_rc -ne 0 && $base_rc -ne 5 ]] || [[ $head_rc -ne 0 && $head_rc -ne 5 ]]; then
    echo "$suite: a run was refused (baseline exit $base_rc, head exit $head_rc)" >&2
    tail -n 3 "$OUT/base.log" "$OUT/head.log" >&2
    code=2
  else
    base_id="$(run_id "$OUT/base.json")"
    head_id="$(run_id "$OUT/head.json")"
    set +e
    $ER compare "$base_id" "$head_id" --json >"$OUT/cmp.json" 2>"$OUT/cmp.log"
    code=$?
    set -e
    verdict="$(python3 -c 'import json,sys
d=json.load(open(sys.argv[1]))
print((d.get("comparison") or d).get("verdict", "refused"))' "$OUT/cmp.json" 2>/dev/null || echo refused)"
    echo "$suite: baseline $base_id ($BASE), head $head_id ($HEAD_SHA), verdict $verdict, exit $code"
  fi
  if [[ $(rank "$code") -gt $(rank "$worst") ]]; then
    worst=$code
  fi
done
exit "$worst"
