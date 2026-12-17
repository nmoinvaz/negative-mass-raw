#!/bin/bash
# Fetches the arXiv, INSPIRE and Crossref records of the five works checked for #11.
# Each response goes to its own new folder beside this script; nothing is read or run from them here.
set -u
cd "$(dirname "$0")"
UA="Mozilla/5.0 (X11; Linux aarch64) reference-check"
IDS="0805.3211 1409.6978 1606.07304 2603.04400 1202.5809"
get() {  # dir, url, file
  mkdir -p "$1" && curl -sS -L --max-time 60 -A "$UA" -o "$1/$3" -w "$1 $3 http=%{http_code} bytes=%{size_download}\n" "$2" 2>&1
}
for id in $IDS; do
  get "arxiv_$id" "https://export.arxiv.org/api/query?id_list=$id" resp.xml
  sleep 3
  get "inspire_$id" "https://inspirehep.net/api/arxiv/$id?fields=control_number,titles,authors.full_name,publication_info,dois,arxiv_eprints,citation_count,abstracts" resp.json
done
