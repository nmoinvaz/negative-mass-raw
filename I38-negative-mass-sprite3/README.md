# I38-negative-mass-sprite3: logs of notes/gmg96_check38.py and the hashes of the GMG96 files read

- Machine: negative-mass-sprite3 (Fly sprite), 2026-12-17.
- Issue: https://github.com/nmoinvaz/negative-mass/issues/38 (check the q → 0 identification against GMG96's perturbation section).

What is here (the PDF and the TeX source are not stored, only their hashes):

| file | holds |
|---|---|
| `sha256.txt` | sha256 of `gmg96.pdf` (arXiv gr-qc/9606072v2, https://arxiv.org/pdf/gr-qc/9606072, fetched 2026-12-17) and of `charge.tex` (its TeX source, https://arxiv.org/e-print/gr-qc/9606072, gzip member `charge.tex`) |
| `inspire_gmg96.json`, `crossref_gmg96.json` | INSPIRE (control number 420116) and Crossref (10.1103/PhysRevD.54.7353) records used to verify the identifier, authors and journal reference |
| `inspire_g2.json` | INSPIRE record of gr-qc/9604019 (GMG96's [G2]), used to verify that reference |
| `logs/main.log` | `python3 gmg96_check38.py` (exit 0) |
| `logs/mutate_<name>.log` | one run per mutation, each exits 1 |
| `logs/mutate_all.log` | `--mutate=all`, every mutation on target |
| `logs/mutate_bogus.log` | an unknown mutation name (exit 1, a usage error, not a firing check) |
| `logs/exit_codes.txt` | the exit code of each run |

The PDF text was read through a throw-away extractor (zlib, no other tool was installed) only to confirm the printed
equation numbers; the equations themselves were typed from the TeX source. The PDF lines of the equations (17) to (22)
and (7) match the TeX order.
