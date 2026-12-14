#!/usr/bin/env bash
# One-line installer (macOS / Linux):
#   curl -fsSL https://raw.githubusercontent.com/fifitrujilloPD/job-application-assistant/main/install/remote-install.sh | bash
#   curl -fsSL .../remote-install.sh | bash -s -- claude      # only Claude Code (also: cursor, codex, all)
set -euo pipefail
REPO_URL="https://github.com/fifitrujilloPD/job-application-assistant"
DEST="$HOME/.job-application-assistant"

if command -v git >/dev/null; then
  if [ -d "$DEST/.git" ]; then git -C "$DEST" pull -q --ff-only; else rm -rf "$DEST"; git clone -q --depth 1 "$REPO_URL.git" "$DEST"; fi
else
  tmp="$(mktemp -d)"
  curl -fsSL "$REPO_URL/archive/refs/heads/main.tar.gz" | tar -xz -C "$tmp"
  rm -rf "$DEST"; mv "$tmp"/job-application-assistant-main "$DEST"
fi
echo "Downloaded to $DEST"
bash "$DEST/install/install.sh" "${1:-all}" "${@:2}"
