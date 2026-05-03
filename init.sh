#!/usr/bin/env bash
# init.sh — one-time personalization for a Forkable Factory fork.
#
# Prompts for product name, product ID, and author, then rewrites placeholders
# across the scaffold files, reinitialises git history so the template's
# history isn't your first commit, and deletes itself.
#
# Works on macOS bash 3.2 and Linux bash 4+. No GNU-isms.
#
# Usage: ./init.sh

set -eu

# ──────────────────────────────────────────────────────────────
# Portable sed-in-place (BSD and GNU differ)
# ──────────────────────────────────────────────────────────────
sed_inplace() {
  # $1 = expression, $2 = file
  if sed --version >/dev/null 2>&1; then
    # GNU sed
    sed -i -e "$1" "$2"
  else
    # BSD sed (macOS default)
    sed -i '' -e "$1" "$2"
  fi
}

echo ""
echo "╔══════════════════════════════════════════════════════════════╗"
echo "║       Forkable Factory — Starter Kit personalization         ║"
echo "╚══════════════════════════════════════════════════════════════╝"
echo ""
echo "This runs once and rewrites placeholders in your scaffold."
echo ""

# ──────────────────────────────────────────────────────────────
# Collect inputs
# ──────────────────────────────────────────────────────────────
default_today="$(date +%Y-%m-%d)"

printf "Product name (e.g. Smart Doorbell): "
read -r PRODUCT_NAME
if [ -z "${PRODUCT_NAME}" ]; then
  echo "Product name is required. Aborting."
  exit 1
fi

printf "Product ID (short, uppercase, e.g. DOOR-001): "
read -r PRODUCT_ID
if [ -z "${PRODUCT_ID}" ]; then
  echo "Product ID is required. Aborting."
  exit 1
fi

printf "Your name (for spec.md author + LICENSE): "
read -r AUTHOR_NAME
if [ -z "${AUTHOR_NAME}" ]; then
  echo "Author name is required. Aborting."
  exit 1
fi

printf "Date [%s]: " "${default_today}"
read -r PRODUCT_DATE
if [ -z "${PRODUCT_DATE}" ]; then
  PRODUCT_DATE="${default_today}"
fi

echo ""
echo "Configuring:"
echo "  Product name: ${PRODUCT_NAME}"
echo "  Product ID:   ${PRODUCT_ID}"
echo "  Author:       ${AUTHOR_NAME}"
echo "  Date:         ${PRODUCT_DATE}"
echo ""
printf "Continue? [Y/n] "
read -r CONFIRM
case "${CONFIRM}" in
  n|N|no|NO) echo "Aborted."; exit 0 ;;
esac

# ──────────────────────────────────────────────────────────────
# Rewrite placeholders
# ──────────────────────────────────────────────────────────────
TARGETS="spec.md bom.yaml compliance.yaml stage-gate.yaml CLAUDE.md README.md"

for f in ${TARGETS}; do
  if [ ! -f "${f}" ]; then
    continue
  fi

  # Product name variants
  sed_inplace "s|<FILL IN: Product name>|${PRODUCT_NAME}|g" "${f}"

  # Product ID — covers a couple of common hint variants in the scaffold
  sed_inplace "s|<FILL IN: e\\.g\\. MUG-001, LAMP-001, PCB-001>|${PRODUCT_ID}|g" "${f}"
  sed_inplace "s|<FILL IN: e\\.g\\. MUG-001>|${PRODUCT_ID}|g" "${f}"
  sed_inplace "s|\"<FILL IN>\"|\"${PRODUCT_ID}\"|g" "${f}"

  # Author
  sed_inplace "s|<FILL IN: Your name>|${AUTHOR_NAME}|g" "${f}"

  # Date
  sed_inplace "s|<FILL IN: YYYY-MM-DD>|${PRODUCT_DATE}|g" "${f}"
  sed_inplace "s|<YYYY-MM-DD>|${PRODUCT_DATE}|g" "${f}"

  echo "  rewrote: ${f}"
done

# ──────────────────────────────────────────────────────────────
# LICENSE — set name + year
# ──────────────────────────────────────────────────────────────
if [ -f "LICENSE" ]; then
  YEAR="$(date +%Y)"
  sed_inplace "s|Roman Martins|${AUTHOR_NAME}|g" "LICENSE"
  sed_inplace "s|Copyright (c) 2026|Copyright (c) ${YEAR}|g" "LICENSE"
  echo "  rewrote: LICENSE"
fi

# ──────────────────────────────────────────────────────────────
# Fresh git history
# ──────────────────────────────────────────────────────────────
if [ -d ".git" ]; then
  echo ""
  printf "Reinitialise git history (recommended)? [Y/n] "
  read -r REGIT
  case "${REGIT}" in
    n|N|no|NO) echo "Keeping existing git history." ;;
    *)
      rm -rf .git
      git init -q
      git add .
      git commit -q -m "Initial commit: ${PRODUCT_NAME} (${PRODUCT_ID})"
      echo "  git history reinitialised."
      ;;
  esac
fi

# ──────────────────────────────────────────────────────────────
# Self-delete
# ──────────────────────────────────────────────────────────────
echo ""
echo "Done. Next steps:"
echo "  1. Open this repo in Claude Code, Cursor, or your agent of choice."
echo "  2. Fill in spec.md sections (or ask the agent to do it)."
echo "  3. Run agent-tasks/generate-bom-from-spec.md to draft a BOM."
echo "  4. pip install compliance-nav, then run agent-tasks/run-compliance-check.md."
echo ""
echo "Deleting init.sh — you won't need it again."
rm -- "$0"
