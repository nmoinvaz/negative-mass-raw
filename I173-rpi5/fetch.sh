#!/bin/bash
# usage: fetch.sh URL OUTFILE ; downloads URL into src/OUTFILE, appends status, size and sha256 to fetch.log
set -u
cd "$(dirname "$0")"
url=$1; out=src/$2
code=$(curl -sL -A "generic-client/1.0" -o "$out" -w '%{http_code} %{content_type} %{size_download}' --max-time 120 "$url")
sum=$(sha256sum "$out" | cut -d' ' -f1)
echo "$(date -u +%FT%TZ) | $code | $url | $out | sha256 $sum" | tee -a fetch.log
sleep 3
