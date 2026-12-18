#!/usr/bin/env python3
"""Reference lookups for I44: one INSPIRE query `arxiv:<id>` per key, saved as refs/<key>.inspire.json, one row per key in
refs_lookup.tsv (UTC time, key, query, hits, recid). Pauses 3 s. Usage: python3 refs44.py KEY=arxivid ...  Standard library only."""
import datetime, json, os, sys, time, urllib.parse, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__))
FIELDS = "control_number,titles,arxiv_eprints,authors.full_name,earliest_date,publication_info,dois"
for kv in sys.argv[1:]:
    key, ax = kv.split("=", 1)
    q = "arxiv:" + ax
    url = "https://inspirehep.net/api/literature?" + urllib.parse.urlencode({"q": q, "size": "5", "fields": FIELDS})
    req = urllib.request.Request(url, headers={"User-Agent": "negative-mass-literature-check/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        body = r.read().decode("utf-8", "replace")
    d = json.loads(body)
    open(os.path.join(HERE, "refs", key + ".inspire.json"), "w").write(body)
    hits = d["hits"]["total"]
    rid = d["hits"]["hits"][0]["id"] if hits else "-"
    open(os.path.join(HERE, "refs_lookup.tsv"), "a").write("\t".join([
        datetime.datetime.now(datetime.UTC).strftime("%Y-%m-%dT%H:%M:%SZ"), key, q, str(hits), str(rid)]) + "\n")
    print(key, q, hits, rid)
    time.sleep(3)
