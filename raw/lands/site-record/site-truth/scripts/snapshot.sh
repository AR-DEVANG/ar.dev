#!/usr/bin/env bash
# Copy each published Sheet tab into data/live/ so git keeps a dated history.
set -euo pipefail
cd "$(dirname "$0")/.."
for tab in plan daily metrics about; do
  url=$(python3 -c "import json,sys;print(json.load(open('sheets.json')).get('$tab',''))")
  [ -z "$url" ] && { echo "skip $tab (no link yet)"; continue; }
  tmp=$(mktemp)
  curl -fsSL "$url" -o "$tmp"
  head -c 15 "$tmp" | grep -qi '<!doctype\|<html' && { echo "skip $tab (got HTML, not CSV)"; rm -f "$tmp"; continue; }
  mv "$tmp" "data/live/$tab.csv"; echo "ok $tab"
done
