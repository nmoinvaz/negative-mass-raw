#!/bin/bash
# one request per paywalled primary, by DOI, plain curl, no retries and no other route
cd "$(dirname "$0")" && mkdir -p doi
while read -r name doi; do
  out="doi/${name}.body"
  r=$(curl -sS -L --max-time 60 -A "negative-mass-reading/1.0" -o "$out" \
      -w "http=%{http_code} final=%{url_effective} type=%{content_type} bytes=%{size_download}" \
      "https://doi.org/${doi}" 2>&1)
  echo "$(date -u +%FT%TZ) $name https://doi.org/${doi} $r"
done <<'LIST'
PRD40_1827 10.1103/PhysRevD.40.1827
Bicak1968_RSPA302_201 10.1098/rspa.1968.0004
BHS83_I_RSPA390_397 10.1098/rspa.1983.0138
BHS83_II_RSPA390_411 10.1098/rspa.1983.0139
BS64_ZPhys177_240 10.1007/BF01375497
LIST
