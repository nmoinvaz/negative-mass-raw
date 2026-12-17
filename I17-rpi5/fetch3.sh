#!/bin/bash
# arXiv API metadata and TeX e-prints of further open papers; each downloaded into its own directory
cd "$(dirname "$0")"
for id in 1210.5870 1001.3798 0901.3971 gr-qc/0303091 gr-qc/0107068 gr-qc/0010051 gr-qc/0201025 gr-qc/0412102; do
  d="${id//\//_}"; mkdir -p "arxiv_$d" "eprint_$d" "tex_$d"
  curl -sS -A "negative-mass-reading/1.0" -o "arxiv_$d/resp.xml" -w "api $id http=%{http_code}\n" "https://export.arxiv.org/api/query?id_list=$id"
  curl -sS -L -A "negative-mass-reading/1.0" -o "eprint_$d/eprint.bin" -w "eprint $id http=%{http_code} type=%{content_type} bytes=%{size_download}\n" "https://arxiv.org/e-print/$id"
  sleep 3
done
sha256sum eprint_*/eprint.bin > sha256_eprints3.txt
