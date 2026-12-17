#!/bin/bash
# Second fetch for #11: Crossref records of the DOIs and the arXiv e-print sources of the four phantom-field papers
# (read as data, never built or run). Each response goes to its own new folder beside this script.
set -u
cd "$(dirname "$0")"
UA="Mozilla/5.0 (X11; Linux aarch64) reference-check"
get() {  # dir, url, file
  mkdir -p "$1" && curl -sS -L --max-time 120 -A "$UA" -o "$1/$3" -w "$1 $3 http=%{http_code} bytes=%{size_download}\n" "$2" 2>&1
}
for doi in 10.1088/1126-6708/2008/07/094 10.1103/PhysRevD.90.124038 10.1103/PhysRevD.94.024004 10.1103/6qvb-v4q4 \
           10.1007/s41114-023-00043-4 10.1007/s41114-017-0007-y 10.12942/lrr-2012-6; do
  get "crossref_$(echo "$doi" | tr '/' '_')" "https://api.crossref.org/works/$doi" resp.json
  sleep 2
done
for id in 0805.3211 1409.6978 1606.07304 2603.04400; do
  get "eprint_$id" "https://arxiv.org/e-print/$id" src.tgz
  sleep 3
done
