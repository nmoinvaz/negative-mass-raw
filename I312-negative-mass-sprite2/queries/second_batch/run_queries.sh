#!/bin/bash
# INSPIRE queries for #312; each result saved as qNN.json (hit list), printed as id | year | cites | arxiv | title
cd "$(dirname "$0")"
i=30
while IFS= read -r q; do
  i=$((i+1))
  curl -s -m 40 -G 'https://inspirehep.net/api/literature' --data-urlencode "q=$q" --data-urlencode 'size=12' --data-urlencode 'sort=mostrecent' \
    --data-urlencode 'fields=titles,arxiv_eprints,control_number,citation_count,earliest_date' > q$i.json
  echo "== q$i: $q  ($(~/venv/bin/python -c "import json;print(json.load(open('q$i.json'))['hits']['total'])") hits)"
  ~/venv/bin/python -c "
import json
for h in json.load(open('q$i.json'))['hits']['hits']:
    m=h['metadata']; print(h['id'],'|',m.get('earliest_date','')[:4],'|',m.get('citation_count'),'|',(m.get('arxiv_eprints') or [{}])[0].get('value'),'|',m['titles'][0]['title'][:110])"
done <<'QS'
t smarr and t scalar
t smarr and t hair
t smarr and t phantom
t smarr and t wormhole
t smarr and t "regular black hole"
t "first law" and t phantom
t "first law" and t ghost and t black
t "first law" and t "black bounce"
t "first law" and t "scalar hair"
t thermodynamics and t "black universe"
t "first law" and t "Noether charge" and t scalar
t "first law" and t "Misner-Sharp"
t "Smarr" and t "scalar charge"
t "first law" and t "Einstein-scalar" and t hair
t smarr and t "Einstein-Maxwell-scalar"
t "black hole" and t "no-hair" and t "first law" and t "scalar charge"
QS
