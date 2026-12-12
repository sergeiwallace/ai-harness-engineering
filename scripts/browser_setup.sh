#!/usr/bin/env bash
set -euo pipefail

base="${XDG_CACHE_HOME:-$HOME/.cache}/ai-harness-engineering"
venv="$base/browser-venv"
link_dir="$HOME/.local/bin"

uv venv --allow-existing --python 3.12 "$venv"
uv pip install --python "$venv/bin/python" "playwright==1.62.0" "pyyaml==6.0.3"
PLAYWRIGHT_BROWSERS_PATH="$venv/browsers" "$venv/bin/python" -m playwright install chromium-headless-shell
mkdir -p "$base/site-builds" "$base/shots" "$link_dir"
ln -sfn "$venv/bin/python" "$link_dir/site-browser-python"
echo "browser environment: $venv"
echo "interpreter on PATH: site-browser-python"
