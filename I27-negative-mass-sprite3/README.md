# I27-negative-mass-sprite3: queries, INSPIRE JSON and PDF/source hashes for the Paper III prior-work check

Machine: sprite3 (Fly sprite, Linux), worktree `~/w27`, 2026-12-17.
Issue: https://github.com/nmoinvaz/negative-mass/issues/27

Contents:
- `queries.tsv`: every INSPIRE and Crossref query (UTC time, source, query, hit count).
- `queries_arxiv.tsv`: the arXiv API queries (same columns plus the number of tries; the API rate-limits).
- `queries_web.tsv`: the web searches (standard mode), with what each returned that mattered.
- `inspire/`: the INSPIRE JSON used. `citers_*.json` are the `refersto:recid:` lists; `s*.json` are the other searches;
  `meta/` holds one record per paper read; `union_ggs.json` is the de-duplicated GGS citer list.
- `arxiv/`: the arXiv API answers.
- `refs/`: INSPIRE and Crossref answers for each reference of Paper III (`<bibkey>.inspire.json`, `<bibkey>.crossref.json`).
- `screen_citers.py` and `screen_citers_output.txt`: the keyword screen of the citer lists.
- `sha256_sources.txt`, `sha256_pdfs.txt`: sha256 of the arXiv source tarballs and the two proceedings PDFs that were
  read. The files themselves are not kept here.
- `queries_arxiv_first_attempt_rate_limited.tsv`: the first arXiv API attempt; the service answered "Rate exceeded" and
  the hit counts are empty. The same queries were rerun with delays and are in `queries_arxiv.tsv`.
- One INSPIRE batch query (an `or` chain of 20 arXiv ids) returned only the first id; it is kept in `queries.tsv`
  with that remark and was redone one id at a time.
- `source_greps.txt`: the searches in the TeX sources behind the "contains / does not contain" statements (command, matches, exit status).
