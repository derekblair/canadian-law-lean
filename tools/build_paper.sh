#!/usr/bin/env bash
# Reproduce the preprint with an existing compiler and cached TeX resources.
set -euo pipefail

task_script_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
task_repo_root="$(cd -- "$task_script_dir/.." && pwd)"
task_tectonic=""

if [[ -n "${CANADIAN_LAW_TECTONIC:-}" ]]; then
  if [[ ! -x "$CANADIAN_LAW_TECTONIC" ]]; then
    printf 'Configured Tectonic is not executable: %s\n' "$CANADIAN_LAW_TECTONIC" >&2
    exit 127
  fi
  task_tectonic="$CANADIAN_LAW_TECTONIC"
else
  task_path_tectonic="$(command -v tectonic || true)"
  for task_candidate in \
    "$task_path_tectonic" \
    "$HOME/.local/bin/tectonic" \
    "$HOME/.cache/codex-runtimes/codex-primary-runtime/dependencies/native/tectonic/tectonic" \
    "/usr/lib/chatgpt/resources/tectonic/tectonic"; do
    if [[ -n "$task_candidate" && -x "$task_candidate" ]]; then
      task_tectonic="$task_candidate"
      break
    fi
  done
fi

if [[ -z "$task_tectonic" ]]; then
  printf 'No existing Tectonic binary found; no installation was attempted.\n' >&2
  printf 'Set CANADIAN_LAW_TECTONIC to an existing executable if needed.\n' >&2
  exit 127
fi

printf 'Using %s\n' "$task_tectonic"
exec "$task_tectonic" --only-cached --keep-logs "$task_repo_root/paper/preprint.tex"
