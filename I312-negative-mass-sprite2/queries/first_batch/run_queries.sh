#!/bin/bash
# INSPIRE queries for #312; each result saved as qNN.json (hit list), printed as id | year | cites | arxiv | title
cd "$(dirname "$0")"
i=10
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
t "Smarr formula" and t scalar and t hair
t "Smarr" and t "phantom"
t "first law" and (t "ghost" or t "phantom") and t "black hole"
t "Smarr" and t "scalar potential"
t "first law" and t "Einstein-scalar" and t "static"
t "Smarr" and t "scalar field" and t "black hole" and t "hairy"
t "thermodynamics" and t "black universe"
t "first law" and t "black bounce"
t "Smarr relation" and t "wormhole"
t "Noether charge" and t "scalar" and t "spherically symmetric" and t "first law"
t "first law" and t "spherically symmetric" and t "Misner-Sharp"
t "first law" and t "dynamical black hole" and t "scalar field" and t "Hayward"
QS
