#!/usr/bin/env bash
# Job Application Assistant installer (macOS / Linux)
# Usage: ./install/install.sh [claude|cursor|codex|all] [--workspace ~/JobSearch] [--no-deps]
set -euo pipefail

TARGET="${1:-all}"
WORKSPACE="$HOME/JobSearch"
DEPS=1
shift || true
while [ $# -gt 0 ]; do
  case "$1" in
    --workspace) WORKSPACE="$2"; shift 2 ;;
    --no-deps) DEPS=0; shift ;;
    *) echo "Unknown option: $1"; exit 1 ;;
  esac
done

REPO="$(cd "$(dirname "$0")/.." && pwd)"
SKILL="$REPO/skills/job-application-assistant"
NAME="job-application-assistant"

copy_skill() {  # $1 = destination skills folder
  mkdir -p "$1"
  rm -rf "$1/$NAME"
  cp -R "$SKILL" "$1/$NAME"
  echo "  ✓ skill installed in $1/$NAME"
}

echo "Installing Job Application Assistant (target: $TARGET)"
case "$TARGET" in
  claude|all) copy_skill "$HOME/.claude/skills" ;;
esac
case "$TARGET" in
  cursor|all)
    copy_skill "$HOME/.cursor/skills"
    mkdir -p "$HOME/.cursor/rules"
    cp "$REPO/adapters/cursor/$NAME.mdc" "$HOME/.cursor/rules/$NAME.mdc"
    echo "  ✓ Cursor rule installed in ~/.cursor/rules" ;;
esac
case "$TARGET" in
  codex|all)
    copy_skill "$HOME/.codex/skills"
    copy_skill "$HOME/.agents/skills" ;;
esac

# Workspace with empty profile templates (never overwrites existing files)
mkdir -p "$WORKSPACE/profile" "$WORKSPACE/applications" "$WORKSPACE/tracker"
for f in answers.md master-resume.md preferences.md; do
  [ -f "$WORKSPACE/profile/$f" ] || cp "$SKILL/templates/$f" "$WORKSPACE/profile/$f"
done
[ -f "$WORKSPACE/AGENTS.md" ] || cp "$REPO/adapters/codex/AGENTS.md" "$WORKSPACE/AGENTS.md"
[ -e "$WORKSPACE/$NAME" ] || ln -s "$SKILL" "$WORKSPACE/$NAME" 2>/dev/null || cp -R "$SKILL" "$WORKSPACE/$NAME"
echo "  ✓ workspace ready at $WORKSPACE"

if [ "$DEPS" = 1 ]; then
  if command -v python3 >/dev/null; then
    python3 -m pip install --user --quiet python-docx pypdf openpyxl && echo "  ✓ Python packages installed" \
      || echo "  ! Could not install Python packages; run: python3 -m pip install python-docx pypdf openpyxl"
  else
    echo "  ! Python 3 not found: install it from python.org (needed for resumes and the tracker)"
  fi
  if ! command -v soffice >/dev/null && [ ! -d "/Applications/LibreOffice.app" ]; then
    echo "  ! LibreOffice not found (optional, for PDF export): https://www.libreoffice.org/download/"
  fi
fi

cat <<EOF

Done. Next steps:
  • Claude Code:  cd "$WORKSPACE" && claude   → then say: "Set up my job-search profile"
  • Cursor:       open the folder "$WORKSPACE" in Cursor → Agent chat → "Set up my job-search profile"
  • Codex:        cd "$WORKSPACE" && codex    → "Set up my job-search profile"
  • claude.ai / ChatGPT: see README.md
EOF
