# I23-rpi5: queries, INSPIRE answers, web results and source hashes for the D > 4 one-mode prior-work reading

Machine: rpi5-ubuntu (Raspberry Pi 5), worktree `~/Source/negative-mass-i23` on `wip/i23-one-mode-prior`, 2026-12-17.
Issue: https://github.com/nmoinvaz/negative-mass/issues/23

Question: does any paper prove, or state with an argument, the number of unstable spherical modes of a ghost-scalar
wormhole in D > 4, and what is the closest mode-counting work that `notes/wormhole_largeD/one_mode.md` must credit?
The record is `notes/novelty/one_mode_prior23.md` in the main repository.

Contents:
- `queries.tsv`: every query or fetch, 61 rows with no header (UTC time, kind, id, query, hit count).
- `inspire/`: INSPIRE JSON answers, one file per row id (`s`, `A`, `B`, `C`, `I` series and `rec_1852143.json`).
  `inspire/invalid/` holds the eight `refersto:arxiv:` answers that did not filter (25,449 to 466,518 hits); they were
  redone with `refersto:recid:` as the C series.
- `web/`: web-search results as text, W01 to W07 (W06 in extended mode, the others standard).
- `q23.py`: the query helper (logs a row, saves the answer, pauses between requests). `batchA.sh`, `batchC.sh` and
  `fetch_src.sh` are the batch scripts that ran the A, C and download steps.
- `screen23_output.txt`: output of `notes/novelty/one_mode_prior23_screen.py --extra` (the re-screen of #27's stored JSON in
  `I27-negative-mass-sprite3/inspire/`, read only, and the additional records of this folder).
- `sha256_sources.txt`: sha256 of each of the 14 downloaded arXiv e-prints and the thesis PDF. The files themselves are not
  kept here; they sit outside both repositories.
- `source_greps.txt`: the searches in the sources behind each "contains / does not contain" statement (written by
  `one_mode_prior23_quotes.py --greps`).
- `doi_tries.tsv`, `crossref_AQ95.json`: the one try of each paywalled DOI and the Crossref record used to check the
  Amann–Quittner reference.

Nothing here is a novelty claim. External papers are data.
