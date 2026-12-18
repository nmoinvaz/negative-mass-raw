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

## Run log (2026-12-17 local / 2026-12-18 UTC; the files use UTC dates)

- Plan commit a9312f7 (negative-mass, `wip/i44-types-across-d`) precedes every query. Planned: Q01 to Q53.
- Added after the plan, with the reason:
  - Q20 page 2: the Living Review has 311 citers, the first page holds 250.
  - Q54: control for the phrase syntax (type I and type II and critical and collapse). 16 hits, so phrases work.
  - Q55 to Q60: relaxed forms of the planned Q25, Q26, Q29, Q34, Q35, Q36. Those six returned 0 hits, and the cause is the
    quoted wildcard (`"dimension*"`, `"higher dimension*"`), which INSPIRE does not expand. Q55 relaxes Q25, Q56 Q26, Q57 Q29,
    Q58 Q34, Q59 Q35, Q60 Q36. The planned rows stay in `queries.tsv` with their 0 counts.
- Q42, Q44 and Q45 (arXiv API) got HTTP 429 on the first run (four tries each, old helper, nothing logged). `queries_failed.tsv`
  lists the failed attempts. Their rows in `queries.tsv` are from the rerun with the slower helper (60 s x attempt backoff).
  choptuik-large-d shares this IP and may also use the arXiv API.
- `screen44.py` (keyword screen of the 14 citer lists), output `screen44_output.txt`.
- Web searches: `queries_web.tsv` (8 standard-mode searches, 10 results each as returned).
- Added Q61 to Q70 (`batch7.sh`): identification lookups, one hit each, for papers found by the web searches, the screen
  and the reading before they were used as references: XZ26, CP26, SL05, SH02, GGS09b, TS13, ST17, EXP19, QF26, SUR26.
- Added Q71 (`batch8.sh`): citers of Sarbach-Lehner (recid 655519), the one paper with a type I rate against dimension.
  Q72 (`batch8.sh`): identification of Kol 2005, missing from the plan though three of the gamma(D) papers cite it.
  Q73 (`batch9.sh`): citers of Kol 2005 (recid 676109).
- Sources: `fetchA.sh` (first priority) and `fetchB.sh` (second priority) fetched the arXiv e-prints one at a time (6 s
  between requests) into `~/Source/negative-mass-i44-papers/<id>/`, outside both repositories; `extract_src.sh` unpacks
  them; `sha256_sources.txt` holds their sums. `fetchA.out` and `fetchB.out` are the fetch logs.
- `refs44.py` looked up every reference of the note on INSPIRE and stored `refs/<key>.inspire.json`; `refs_lookup.tsv`
  and `refs44.out` log the lookups. The 40 rows of the note's reference table all have an INSPIRE record.
- `g44.sh` searched the TeX of one paper and logged each pattern with its match count in `source_greps.txt`.
- `screen44.py` was edited after its first run (the key AGH12 became AGH11, the 2011 paper); `screen44_output.txt` is the
  rerun, and `screen44_flagged.txt` lists the 29 flagged records.
- The checker `notes/novelty/types_across_d44.py` reads this folder with `--raw` (R2, Q2, T2, FL2, C3) and the sources
  with `--papers`. Its output, with the 20 `--mutate=` runs, is `notes/novelty/types_across_d44_output.txt`.
- Totals: 74 query rows (58 INSPIRE, 8 arXiv API, 8 web), 53 planned and 21 added; 16 citation trails with 1352 list
  entries.
