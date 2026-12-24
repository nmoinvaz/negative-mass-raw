#!/bin/bash
# INSPIRE queries for #312; each result saved as qNN.json (hit list), printed as id | year | cites | arxiv | title
cd "$(dirname "$0")"
i=50
while IFS= read -r q; do
  i=$((i+1))
  sleep 1; curl -s -m 40 -G 'https://inspirehep.net/api/literature' --data-urlencode "q=$q" --data-urlencode 'size=12' --data-urlencode 'sort=mostrecent' \
    --data-urlencode 'fields=titles,arxiv_eprints,control_number,citation_count,earliest_date' > q$i.json
  echo "== q$i: $q  ($(~/venv/bin/python -c "import json;print(json.load(open('q$i.json'))['hits']['total'])") hits)"
  ~/venv/bin/python -c "
import json
for h in json.load(open('q$i.json'))['hits']['hits']:
    m=h['metadata']; print(h['id'],'|',m.get('earliest_date','')[:4],'|',m.get('citation_count'),'|',(m.get('arxiv_eprints') or [{}])[0].get('value'),'|',m['titles'][0]['title'][:110])"
done <<'QS'
abstracts.value:smarr and abstracts.value:scalar and abstracts.value:hair
abstracts.value:smarr and abstracts.value:phantom
abstracts.value:smarr and abstracts.value:wormhole
abstracts.value:smarr and abstracts.value:"scalar potential"
abstracts.value:"first law" and abstracts.value:phantom and abstracts.value:"black hole"
abstracts.value:"first law" and abstracts.value:"black universe"
abstracts.value:"first law" and abstracts.value:"black bounce"
abstracts.value:"first law" and abstracts.value:"ghost" and titles.title:"black hole"
abstracts.value:"first law" and abstracts.value:"Noether charge" and abstracts.value:"scalar"
abstracts.value:smarr and abstracts.value:"scalar charge"
abstracts.value:"Smarr" and abstracts.value:"Iyer-Wald" and abstracts.value:"scalar"
abstracts.value:"first law" and abstracts.value:"Misner-Sharp" and abstracts.value:"scalar"
QS
