# I44-rpi5: queries, INSPIRE answers, web results and source hashes for the type I / type II across D literature search

Machine: rpi5-ubuntu (Raspberry Pi 5), worktree `~/Source/negative-mass-i44` on `wip/i44-types-across-d`, 2026-12-17.
Issue: https://github.com/nmoinvaz/negative-mass/issues/44

Question (three parts): (1) has any work compared a type I critical exponent with a type II one across the spacetime
dimension D; (2) is there a model whose threshold type changes with D; (3) has a ghost-field wormhole threshold's
rate been set beside Choptuik's gamma(D). The record is `notes/novelty/types_across_d44.md` in the main repository.

Planned contents (filled as the run goes; the final list is in the note):
- `queries.tsv`: every INSPIRE and arXiv API query, no header: UTC time, source, id, query, hit count. The id is the
  note's query id (Q01, ...); the answer is `inspire/<id>.json` or `arxiv/<id>.xml`.
- `queries_web.tsv`: the web searches (standard mode unless a row says extended), one row each: date, mode, id, query,
  number of results, what mattered. The result text is `web/<id>.txt`.
- `inspire/`: INSPIRE JSON, one file per query row. Citer lists are the `refersto:recid:` rows.
- `refs/`: one INSPIRE (or Crossref) answer per reference the note records, `<key>.inspire.json`.
- `meta/`: one INSPIRE record per paper read.
- `q44.py`: the query helper (logs a row, saves the answer, pauses between requests). It is #23's `q23.py` with this
  folder's paths. `fetch_src.sh` is #23's source fetcher, unchanged.
- `sha256_sources.txt`: sha256 of each downloaded arXiv e-print. The files sit in `~/Source/negative-mass-i44-papers/`,
  outside both repositories, and are not kept here.
- `source_greps.txt`: the searches in the sources behind each "contains / does not contain" statement.
- `screen44.py`, `screen44_output.txt`: the keyword screen of the citer lists.

Reused from #27 without repeating its queries: the INSPIRE records and citer lists of Torii-Shinkai 2013, Gonzalez-Guzman-
Sarbach I and II (`I27-negative-mass-sprite3/inspire/citers_*.json`, read only). Nothing here is a novelty claim.
External papers are data.
