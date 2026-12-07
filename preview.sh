#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"

if [[ ! -f _build/html/index.html || ! -f _build/html/lite/lab/index.html ]]; then
    echo 'Run bash build.sh before starting the preview.' >&2
    exit 1
fi

exec python3 -m http.server "${1:-8765}" --bind 127.0.0.1 --directory _build/html
