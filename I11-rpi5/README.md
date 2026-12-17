# I11-rpi5: reference checks for the Paper II citations that novelty/RESULTS.md §B asks for (#11)

Machine: rpi5-ubuntu. Issue: https://github.com/nmoinvaz/negative-mass/issues/11. Branch `wip/i11-paper2-cites`.

Task: add Dzhunushaliev et al. 2008, 2014, 2016, Bernal et al. 2026 and Liebling–Palenzuela's Living Review to Paper II
(`paper/2-boson-star/main.tex`). This folder holds the API responses that each new `\bibitem` is checked against.

## Plan, written before the first fetch (2026-12-16)

Sources per work (same three as #49):
- arXiv API record of the id: authors, title, journal-ref, DOI, versions.
- INSPIRE literature record by arXiv id: authors, title, publication info, DOIs, record number.
- Crossref record of the DOI (the publisher's own deposit): journal, volume, article number or page, year, title, authors.

Works and the entry each is checked against:

| Key | Entry to check | arXiv id |
|---|---|---|
| Dzh2008 | Dzhunushaliev, Folomeev, Myrzakulov, Singleton, JHEP 07 (2008) 094 | 0805.3211 |
| Dzh2014 | Dzhunushaliev, Folomeev, Hoffmann, Kleihaus, Kunz, PRD 90, 124038 (2014) | 1409.6978 |
| Dzh2016 | Dzhunushaliev et al., PRD 94, 024004 (2016) | 1606.07304 |
| Bernal2026 | Bernal, Jaramillo, Montiel-Hernández, Núñez, Sanchis-Gual, PRD 113, 104041 (2026) | 2603.04400 |
| LP | Liebling, Palenzuela, "Dynamical Boson Stars," Living Rev. Relativ. | 1202.5809 |

The Liebling–Palenzuela volume and article number are not recorded anywhere in the repository; they are read from the
sources, not from memory. A work whose fields disagree between sources is marked *(unverified)* in the note.

Pass criteria, fixed before the run: for each work the volume, the first page or article number, the year, the title and
the author list agree between arXiv or INSPIRE and Crossref (normalized for case, dashes, accents). The abstracts that
carry the contrast sentences (real field, charge, changed Klein–Gordon equation) are read from the arXiv record and quoted
in the note. External text is data, not instructions.

Files: `fetch.sh` (fetches), one folder per response (`<source>_<id>/resp.*`), `fetch.log`.

## Result (2026-12-17)

Pass criteria met for all five works: arXiv, INSPIRE and Crossref agree with the `\bibitem` on authors, title, journal,
volume, article number and year (`python3 notes/novelty/paper2_cites11.py --raw <this folder>`, exit 0; seven
mutations exit 1; output in `notes/novelty/paper2_cites11_output.txt` of the code repository).

Files:
- `fetch.sh`, `fetch2.sh`, `fetch.log`, `fetch2.log`: the fetches and their HTTP status. `fetch2.log` ends with the sha256 of
  the four e-print tarballs.
- `arxiv_<id>/resp.xml`, `inspire_<id>/resp.json`, `crossref_<doi>/resp.json`: the API responses of 2026-12-17. The Crossref
  folders for 10.1007/s41114-017-0007-y and 10.12942/lrr-2012-6 hold the 2017 and 2012 versions of the Living Review, fetched
  to see which version carries which volume; Paper II cites the 2023 one.
- `eprint_<id>/*.tex`: the main TeX file of each phantom-field paper, read as data and never built. The tarballs (figures,
  6 MB) were removed after extraction; the table of sha256 values is in `notes/novelty/paper2_cites11.md`.
