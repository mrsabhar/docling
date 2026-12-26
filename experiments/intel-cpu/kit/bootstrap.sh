#!/usr/bin/env bash
# Docling Intel CPU test kit, Linux.
#
#   curl -LsSf https://raw.githubusercontent.com/mrsabhar/docling/intel-cpu-study/experiments/intel-cpu/kit/bootstrap.sh | bash -s -- --label <name> [--quick]
# or, inside an existing checkout:
#   experiments/intel-cpu/kit/bootstrap.sh --label <name> [--quick]
#
# Needs: git, curl. Installs uv if it is missing. Downloads Docling's default
# models plus the Heron ONNX export (Hugging Face) and the RapidOCR models
# (ModelScope) on the first run.
set -euo pipefail

REPO_URL="${DOCLING_KIT_REPO:-https://github.com/mrsabhar/docling}"
BRANCH="${DOCLING_KIT_BRANCH:-intel-cpu-study}"
DEST="${DOCLING_KIT_DIR:-$HOME/docling-intel-kit}"

if ! command -v uv >/dev/null 2>&1; then
  curl -LsSf https://astral.sh/uv/install.sh | sh
  export PATH="$HOME/.local/bin:$PATH"
fi

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")" 2>/dev/null && pwd || true)"
if [[ -n "$SCRIPT_DIR" && -f "$SCRIPT_DIR/run_all.py" ]]; then
  REPO="$(cd "$SCRIPT_DIR/../../.." && pwd)"
else
  if [[ ! -d "$DEST/.git" ]]; then
    git clone --branch "$BRANCH" --single-branch "$REPO_URL" "$DEST"
  else
    git -C "$DEST" fetch origin "$BRANCH" && git -C "$DEST" checkout "$BRANCH" && git -C "$DEST" pull --ff-only
  fi
  REPO="$DEST"
fi
cd "$REPO"
echo "kit commit: $(git rev-parse HEAD)"

export OPENVINO_TELEMETRY_OPT_OUT=1 HF_HUB_DISABLE_TELEMETRY=1
PROJECT="experiments/intel-cpu/uvproject"
uv sync --frozen --project "$PROJECT"
uv run --frozen --no-sync --project "$PROJECT" python experiments/intel-cpu/kit/run_all.py "$@"
