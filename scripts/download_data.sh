#!/usr/bin/env bash
# Downloads the two open datasets used in this repository into ./data
#   1. Wyscout soccer match event dataset (Pappalardo et al., 2019), via a GitHub mirror
#   2. Respovision tracking-derived runs for the 2023 UCL final (Twelve Football course data)
# StatsBomb open data (project 03) is fetched on the fly by mplsoccer and needs no download.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
DATA="$ROOT/data"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
mkdir -p "$DATA/wyscout" "$DATA/respovision"

echo "==> Wyscout events (raw_data only, ~80 MB compressed)"
git clone -q --depth 1 --filter=blob:none --sparse \
    https://github.com/koenvo/wyscout-soccer-match-event-dataset.git "$TMP/wyscout"
git -C "$TMP/wyscout" sparse-checkout set raw_data
unzip -q -o "$TMP/wyscout/raw_data/events.zip"  -d "$DATA/wyscout"
unzip -q -o "$TMP/wyscout/raw_data/matches.zip" -d "$DATA/wyscout"
cp "$TMP/wyscout/raw_data/players.json" "$TMP/wyscout/raw_data/teams.json" "$DATA/wyscout/"

echo "==> Respovision UCL final 2023 runs"
git clone -q --depth 1 https://github.com/twelvefootball/twelve-respovision-CL-final.git "$TMP/respovision"
cp "$TMP/respovision/Data/"*.parquet "$DATA/respovision/"

echo "Done. Files in $DATA:"
ls -R "$DATA" | head -40
