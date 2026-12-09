#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
HOST="${SITE_HOST:-127.0.0.1}"
PORT="${SITE_PORT:-4011}"
LR="${LIVERELOAD_PORT:-35740}"
IMG="${JEKYLL_IMAGE:-ghcr.io/actions/jekyll-build-pages:latest}"
docker image inspect "$IMG" >/dev/null 2>&1 || docker pull "$IMG"
exec docker run --rm \
  -v "$ROOT":/srv -w /srv \
  --user "$(id -u):$(id -g)" \
  -e HOME=/tmp \
  -p "${HOST}:${PORT}:${PORT}" -p "${HOST}:${LR}:${LR}" \
  --entrypoint bash "$IMG" -lc \
  "export PATH=\$(ruby -e 'print Gem.bindir'):\$PATH; exec jekyll serve --source /srv --destination /tmp/_site --host 0.0.0.0 --port ${PORT} --livereload --livereload-port ${LR} --force_polling"
