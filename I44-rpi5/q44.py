#!/usr/bin/env python3
"""Query helper for I44 (from I23's q23.py): python3 q44.py {inspire|arxiv} <id> '<query>' [--size N] [--fields F] [--sort S] [--page P]
Logs one row in queries.tsv (UTC time, source, id, query, hits) and saves the answer under inspire/ or arxiv/.
Pauses 3 s after each request; retries up to 5 times on HTTP 429/503 (waits 60 s x attempt) and logs every failed attempt in queries_failed.tsv. Standard library only."""
import json, sys, time, urllib.parse, urllib.request, urllib.error, os, re, datetime
HERE = os.path.dirname(os.path.abspath(__file__))
UA = "negative-mass-literature-check/1.0"

def get(url, tries=5):
    for k in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            open(os.path.join(HERE, "queries_failed.tsv"), "a").write("\t".join([
                datetime.datetime.now(datetime.UTC).strftime("%Y-%m-%dT%H:%M:%SZ"), "attempt %d" % (k + 1), "http %d" % e.code, url[:200]]) + "\n")
            if e.code in (429, 503) and k + 1 < tries:
                time.sleep(60 * (k + 1)); continue
            raise
    raise RuntimeError("unreachable")

def main():
    a = sys.argv[1:]
    src, qid, q = a[0], a[1], a[2]
    opt = {"size": "25", "fields": "control_number,titles,abstracts,arxiv_eprints,authors.full_name,earliest_date,publication_info,citation_count,dois",
           "sort": "mostrecent", "page": "1"}
    i = 3
    while i < len(a):
        opt[a[i].lstrip("-")] = a[i + 1]; i += 2
    if src == "inspire":
        url = "https://inspirehep.net/api/literature?" + urllib.parse.urlencode(
            {"q": q, "size": opt["size"], "fields": opt["fields"], "sort": opt["sort"], "page": opt["page"]})
        body = get(url)
        d = json.loads(body); hits = d["hits"]["total"]
        path = os.path.join(HERE, "inspire", qid + ("" if opt["page"] == "1" else "_p" + opt["page"]) + ".json")
        open(path, "w").write(body)
    else:
        url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode(
            {"search_query": q, "start": 0, "max_results": opt["size"]})
        body = get(url)
        m = re.search(r"<opensearch:totalResults[^>]*>(\d+)<", body)
        hits = int(m.group(1)) if m else -1
        open(os.path.join(HERE, "arxiv", qid + ".xml"), "w").write(body)
    row = "\t".join([datetime.datetime.now(datetime.UTC).strftime("%Y-%m-%dT%H:%M:%SZ"), src, qid, q.replace("\t", " ") + ("" if opt["page"] == "1" else " (page %s)" % opt["page"]), str(hits)])
    open(os.path.join(HERE, "queries.tsv"), "a").write(row + "\n")
    print(qid, src, "hits", hits)
    time.sleep(3 if src == "inspire" else 6)

main()
