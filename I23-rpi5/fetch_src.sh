#!/bin/bash
# Fetch arXiv TeX source (e-print) and the abs page for each id, one at a time, into DIR/<id with / as _>/.
# Usage: fetch_src.sh DIR id...   Logs sha256 of each download to sha256_sources.txt next to this script.
RAWD="$(cd "$(dirname "$0")" && pwd)"
DIR="$1"; shift
for id in "$@"; do
  d="$DIR/${id//\//_}"
  if [ -e "$d/src.bin" ]; then echo "have $id"; continue; fi
  mkdir -p "$d"
  code=$(curl -sS -L -m 90 -A "negative-mass-literature-check/1.0" -o "$d/src.bin" -w "%{http_code}" "https://arxiv.org/e-print/$id")
  sleep 6
  curl -sS -L -m 60 -A "negative-mass-literature-check/1.0" -o "$d/abs.html" "https://arxiv.org/abs/$id"
  sleep 6
  sum=$(sha256sum "$d/src.bin" | cut -d' ' -f1)
  size=$(stat -c %s "$d/src.bin")
  echo "$(date -u +%FT%TZ)	$id	e-print	http $code	$size bytes	$sum" | tee -a "$RAWD/sha256_sources.txt"
done
