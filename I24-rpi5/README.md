# I24-rpi5: reference lookups and the citation check behind the Paper III one-mode attribution

Machine: rpi5-ubuntu (Raspberry Pi 5), worktree `~/Source/negative-mass-i24` on `wip/i24-paper3-attribution`, 2026-12-17.
Issue: https://github.com/nmoinvaz/negative-mass/issues/24

Task: correct what Paper III (`paper/3-wormhole-largeD/main.tex`) and `notes/wormhole_largeD/README.md` say about who
proved the unstable-mode count of the ghost wormhole. A text task; no new physics computation.

Contents:
- `lookup/`: the arXiv API, INSPIRE and Crossref answers (JSON or Atom) for each reference added to the paper, one file
  per source and key. Fetched once each on 2026-12-17.
- `lookup.sh`: the fetch script that wrote `lookup/` (each URL once, with a pause between requests).
- `compare_refs.py`, `refs_compare.txt`: compares volume, article number, year, title and authors of each added bibitem
  with `lookup/`, and its four `--mutate=` runs (volume, title, author, year), each of which fails.
- `check_citations24_output.txt`: output of `paper/3-wormhole-largeD/check_citations24.py` on the final main.tex,
  and the output of its `--mutate=` runs.

Code commits (negative-mass, branch `wip/i24-paper3-attribution`): 38f0544 (main.tex), d38c397 (README), 92a0239
(`check_citations24.py`), dca88ff (`references_check.md`).
