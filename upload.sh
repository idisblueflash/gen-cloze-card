#!/usr/bin/env bash
set -euo pipefail

INPUT_FILE="${1:-cards.txt}"
ENDPOINT="${2:-http://localhost:369/cloze-deletion}"
OUTPUT_FILE="${3:-cloze-deletion.csv}"

if ! command -v jq >/dev/null 2>&1; then
  echo "jq is required but not installed. Install it to continue." >&2
  exit 1
fi

if [[ ! -f "$INPUT_FILE" ]]; then
  echo "Input file '$INPUT_FILE' not found." >&2
  exit 1
fi

PAYLOAD=$(jq -Rs '{text: .}' "$INPUT_FILE")

curl -X POST "$ENDPOINT" \
  -H "Content-Type: application/json" \
  --data "$PAYLOAD" \
  -o "$OUTPUT_FILE"

echo "Saved response to $OUTPUT_FILE"
