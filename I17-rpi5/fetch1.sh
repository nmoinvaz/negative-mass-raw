#!/bin/bash
# Fetches arXiv API records and e-print sources of the four open BRS papers, and INSPIRE records for the primary papers.
# Each response goes to its own new folder beside this script; nothing is read or run from them here.
set -u
cd "$(dirname "$0")"
UA="Mozilla/5.0 (X11; Linux aarch64) reference-check"
get() {  # dir, url, file
  mkdir -p "$1" && curl -sS -L --max-time 90 -A "$UA" -o "$1/$3" -w "$1 $3 http=%{http_code} bytes=%{size_download}\n" "$2" 2>&1
}
for id in gr-qc/0004016 gr-qc/0003067 gr-qc/9808068 gr-qc/9806114; do
  tag=$(echo "$id" | tr '/' '_')
  get "arxiv_$tag" "https://export.arxiv.org/api/query?id_list=$id" resp.xml
  sleep 3
  get "eprint_$tag" "https://arxiv.org/e-print/$id" eprint.bin
  sleep 3
done
