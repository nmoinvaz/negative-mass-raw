#!/usr/bin/env bash
# Fetch the metadata of the references added to Paper III. Each URL once; 3 s between requests.
set -u
cd "$(dirname "$0")/lookup"
UA="negative-mass-reference-check/1.0"
get() { # out url
  curl -sS -L -A "$UA" -m 60 -o "$1" -w "$1 http=%{http_code} bytes=%{size_download}\n" "$2"; sleep 3
}
# arXiv API
get arxiv_0906.0420.xml  "https://export.arxiv.org/api/query?id_list=0906.0420"
get arxiv_1911.13103.xml "https://export.arxiv.org/api/query?id_list=1911.13103"
get arxiv_1309.2448.xml  "https://export.arxiv.org/api/query?id_list=1309.2448"
# INSPIRE
F="titles,authors.full_name,arxiv_eprints,dois,publication_info,document_type,thesis_info,control_number,citation_count,supervisors"
get inspire_0906.0420.json  "https://inspirehep.net/api/arxiv/0906.0420?fields=$F"
get inspire_1911.13103.json "https://inspirehep.net/api/arxiv/1911.13103?fields=$F"
get inspire_1309.2448.json  "https://inspirehep.net/api/arxiv/1309.2448?fields=$F"
get inspire_thesis_1852143.json "https://inspirehep.net/api/literature/1852143?fields=$F,urls,report_numbers,imprints"
# Crossref (the publisher's deposit)
get crossref_GGS09c.json "https://api.crossref.org/works/10.1103/PhysRevD.80.024023"
get crossref_CPS20.json  "https://api.crossref.org/works/10.1103/PhysRevD.101.104061"
get crossref_Dz13.json   "https://api.crossref.org/works/10.1103/PhysRevD.88.124028"
