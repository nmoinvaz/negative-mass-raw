# I312-negative-mass-sprite2: sources read for the first law and the Smarr-type relation (#312)

Machine: a Fly sprite (8 cores, 16 GB; run with at most 4 processes, `nice -n 10`). Issue: https://github.com/nmoinvaz/negative-mass/issues/312
Date: 2026-12-24. The design (saved before any run of record) is `~/out312/DESIGN.md`; its first lines state what had been run.

Contents
- `papers/iw94/` Iyer & Wald, PRD 50 (1994) 846, arXiv gr-qc/9403028 v1 (only version, 15 Mar 1994): `gr-qc_9403028.pdf`, `eprint.bin` (the arXiv source, gzip), `9403028.tex`.
- `papers/w93/` Wald, PRD 48 (1993) R3427, arXiv gr-qc/9307038 v1 (only version, 29 Jul 1993): same three files.
- `papers/bch73/` Bardeen, Carter & Hawking, CMP 31 (1973) 161: empty. Project Euclid answered with a bot challenge page, Springer with HTTP 503 (`access_log.txt`). Not read.
- `papers/second_hand/` the second-hand sources for BCH's law and the Smarr-type papers (TeX or text as downloaded).
- `queries/` the INSPIRE and arXiv queries with their hit lists (`run_queries_output.txt` of each batch, `qNN.json`).
- `quotes.tsv`, `runs/` the quote table and the logs of the runs of record.

The PDFs and sources are third-party content: not committed to the repository.

Added during the work
- `DESIGN.md` the design as saved at 14:08 UTC, before any run of record (copy of `~/out312/DESIGN.md`).
- `runs/` the logs of the runs of record (`derive.log`, `planted.log`, `derive_eps1.log`, `quotes.log`, `mut_<name>.log`, `codes.txt`, `codes_extra.txt`),
  `md5.txt` (the script they used), `run_all.sh` (the launcher), `dev_aborted*/` (launches discarded because the script was edited during or after them).
- `quotes.tsv` the quote table (`first_law_lit.py dump`): id, source, path under this folder, text.
- `eqnum.py` equation numbers from TeX (found to be 2 too high for Iyer–Wald from their (20) on; the printed numbers were read from the PDFs with `tools/pdftext.py`).
- `tools/` the scripts that built the note section and the report from the logs (`build_note.py`, `build_report.py`, `assemble.sh`, `mkquotes.py`, the templates).
- `papers/second_hand/` Wald's review (gr-qc/9912119 v2), Gibbons–Kallosh–Kol (hep-th/9607108), Ballesteros–Ortín (2308.04994 v2), Ding et al. (2407.16916 v2),
  Myung–Nakas (2505.02368 v1): TeX or tar as downloaded, PDFs for the three whose equation numbers were read.
- `queries/` three INSPIRE batches (`first_batch/`, `second_batch/`, the third in the folder itself), `q01` (BCH record), `q02` (the erratum-type record 3136394),
  `q70` (records of the Smarr candidates), and the arXiv API replies.

Coordinator's note: `papers/` holds only `bch73/access_log.txt` and `SOURCES.tsv` (each fetched file with its bytes, sha256 and arXiv page); the files themselves are not kept here. `mac_review/`: the coordinator's rerun on the Mac (`run_review.sh`: derive, planted, quotes against the sources as fetched, `derive --mutate=m_noN`). See `notes/literature.md`, the section of #312, Coordinator's review.
