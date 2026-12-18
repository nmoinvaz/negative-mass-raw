#!/usr/bin/env python3
"""Log one web search: python3 logweb.py <id> <standard|extended> <n results> '<query>' '<what mattered>'
Appends a tab-separated row to queries_web.tsv (date, mode, id, query, n, note). Standard library only."""
import datetime, os, sys
here = os.path.dirname(os.path.abspath(__file__))
qid, mode, n, q, note = sys.argv[1:6]
row = "\t".join([datetime.datetime.now(datetime.UTC).strftime("%Y-%m-%d"), "web-" + mode, qid, q.replace("\t", " "), n, note.replace("\t", " ").replace("\n", " ")])
open(os.path.join(here, "queries_web.tsv"), "a").write(row + "\n")
print(row)
