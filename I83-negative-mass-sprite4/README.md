# I83-negative-mass-sprite4: sha256 of the arXiv files and INSPIRE records for the Shirokov–Nachevsky recheck

Machine: sprite4 (a Fly sprite). Issue: https://github.com/nmoinvaz/negative-mass/issues/83

Run 2026-12-17. The note and the check are `notes/novelty/shirokov_v2_83.md` and `shirokov_v2_83.py` in the repository.

- `sha256.txt`: sha256 of the downloaded arXiv files (PDFs and HTML pages of 2608.24577 v1 and v2, and the two abstract
  pages). The PDFs themselves are not stored. `shirokov_v2_83.py --arxiv DIR` downloads them again into an empty `DIR`
  and compares these hashes.
- `inspire/record_3195733.json`: INSPIRE record of 2608.24577 (citation_count 1, 0 without self-citations).
- `inspire/citers_of_3195733.json`: its citers (one: 2610.13206).
