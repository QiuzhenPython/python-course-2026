#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
export PATH="$PWD/.venv/bin:$PATH"

python scripts/prepare_notebook.py
jupyter book build --html
python scripts/localize_book_styles.py
jupyter lite build --contents _build/lite-content --output-dir _build/html/lite
python scripts/configure_lite_kernel.py
