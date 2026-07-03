#!/usr/bin/env bash
# indiankanoon-lookup.sh — the desk's approved case-law lookup.
#
# A thin, honest wrapper over the Indian Kanoon API (https://api.indiankanoon.org).
# Requires INDIANKANOON_API_TOKEN in the environment or in a .env file at repo root.
# The API is commercial/prepaid (see knowledge/case-law/README.md for pricing) —
# every call spends a few paise of the firm's credit, so the desk asks for tool
# consent once per engagement before using it, and logs every call in the run-log.
#
# Usage:
#   indiankanoon-lookup.sh search "section 194C works contract ITAT" [pagenum]
#   indiankanoon-lookup.sh doc <docid>
#   indiankanoon-lookup.sh fragment <docid> "<query>"
#   indiankanoon-lookup.sh meta <docid>
set -euo pipefail

BASE="https://api.indiankanoon.org"

# Load token: environment first, then .env beside the repo root.
if [ -z "${INDIANKANOON_API_TOKEN:-}" ]; then
  ENV_FILE="$(cd "$(dirname "$0")/.." && pwd)/.env"
  if [ -f "$ENV_FILE" ]; then
    INDIANKANOON_API_TOKEN="$(grep -E '^INDIANKANOON_API_TOKEN=' "$ENV_FILE" | head -1 | cut -d= -f2-)"
  fi
fi
if [ -z "${INDIANKANOON_API_TOKEN:-}" ]; then
  echo "ERROR: INDIANKANOON_API_TOKEN not set (env or .env). Register at https://api.indiankanoon.org/signup/" >&2
  exit 1
fi

auth=(-H "Authorization: Token ${INDIANKANOON_API_TOKEN}")

# All Indian Kanoon API requests are POST (per the official documentation).
case "${1:-}" in
  search)
    [ -n "${2:-}" ] || { echo "usage: $0 search \"<query>\" [pagenum]" >&2; exit 1; }
    q=$(python3 -c 'import sys,urllib.parse;print(urllib.parse.quote(sys.argv[1]))' "$2")
    curl -sS -X POST "${auth[@]}" "$BASE/search/?formInput=${q}&pagenum=${3:-0}"
    ;;
  doc)
    [ -n "${2:-}" ] || { echo "usage: $0 doc <docid>" >&2; exit 1; }
    curl -sS -X POST "${auth[@]}" "$BASE/doc/$2/"
    ;;
  fragment)
    [ -n "${2:-}" ] && [ -n "${3:-}" ] || { echo "usage: $0 fragment <docid> \"<query>\"" >&2; exit 1; }
    q=$(python3 -c 'import sys,urllib.parse;print(urllib.parse.quote(sys.argv[1]))' "$3")
    curl -sS -X POST "${auth[@]}" "$BASE/docfragment/$2/?formInput=${q}"
    ;;
  meta)
    [ -n "${2:-}" ] || { echo "usage: $0 meta <docid>" >&2; exit 1; }
    curl -sS -X POST "${auth[@]}" "$BASE/docmeta/$2/"
    ;;
  *)
    echo "usage: $0 {search|doc|fragment|meta} ..." >&2
    exit 1
    ;;
esac
