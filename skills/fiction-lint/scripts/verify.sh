#!/usr/bin/env bash
set -euo pipefail

SKILL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

required_files=(
  "SKILL.md"
  "README.md"
  "INSTALL.md"
  "CHANGELOG.md"
  "LICENSE"
  "scripts/scan_prose.py"
  "references/watchlist-core.md"
  "references/examples.md"
  "references/preferred/README.md"
  "references/optional/genre-scifi.md"
  "references/optional/genre-suspense.md"
  "references/optional/genre-intrigue.md"
  "references/optional/genre-fantasy.md"
  "references/optional/genre-childrens.md"
  "references/optional/genre-romance.md"
)

for rel in "${required_files[@]}"; do
  if [[ ! -f "${SKILL_DIR}/${rel}" ]]; then
    echo "Missing required file: ${rel}" >&2
    exit 1
  fi
done

PYTHON_BIN="python3"
if ! command -v "${PYTHON_BIN}" >/dev/null 2>&1; then
  PYTHON_BIN="python"
fi

"${PYTHON_BIN}" "${SKILL_DIR}/scripts/scan_prose.py" --help >/dev/null
echo "fiction-lint verification passed."
