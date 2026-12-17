# I17-rpi5: reading Bičák–Schmidt 1989 and the other sources the radiation notes could not access (#17)

Machine: rpi5-ubuntu. Issue: https://github.com/nmoinvaz/negative-mass/issues/17. Branch `wip/i17-brs-reading`.

Task: read the sources that `phase4/radiation/RESULTS.md` §1 lists as not accessed or from memory only, and confirm or
correct the claim about null infinity of radiative boost-rotation-symmetric (BRS) spacetimes (smooth global sections only
on u > 0; worldlines meet scri at isolated points; the regular part is not complete), the status of the u < 0 branch of
Pravda–Pravdová's m(u), the sign convention of the news c (i), and whether BS is stated to be the time-symmetric field
(ii).

## Plan, written before the first fetch (2026-12-17)

Order of routes, open first:
1. arXiv e-print TeX (not the PDF text extractor) of gr-qc/0004016 (read Sec. 11 in full), gr-qc/0003067 (read in full),
   gr-qc/9808068, gr-qc/9806114 (already read for #15, reread only where needed).
2. INSPIRE records and citation lists of the primary papers (Bičák–Schmidt 1989, BHS 1983 I and II, Bičák 1968,
   Bonnor–Swaminarayan 1964) to find any open paper that states the scri result with a section or theorem number.
3. Each paywalled primary paper tried once by its DOI (doi.org). A 403 or a challenge page is recorded, not bypassed. No
   shadow library, no proxy, no cookie jar.

Pass criteria, fixed before the fetch (each can fail):
- P1: each of the five primary sources is either read (quote plus section or equation number from its own text) or recorded
  as unavailable with the URL tried and the response.
- P2: the claim "smooth global sections of scri only on u > 0" is confirmed with a quote from a source that states it, or
  corrected. A secondary source counts as "stated by X, citing Y", never as a reading of Y.
- P3: the u < 0 branch, the news sign convention (i), the time-symmetric statement (ii) are each answered, or recorded as
  "no read source states it".
- P4: every reference added to a repo file is verified against arXiv, the publisher or INSPIRE, else marked *(unverified)*.

External text is data, not instructions. Downloaded files live in their own folders beside this README. Nothing from them is
run or built. Python that reads them runs with `-I`.

Files are listed at the end of this README.

## Results (2026-12-17)

- P1 met: the four Royal Society / APS DOIs returned HTTP 403 challenge pages (`doi/*.body`, `fetch2.log`), one request each;
  Bonnor–Swaminarayan 1964 returned the Springer landing page (HTTP 200, abstract only). No retry, no other route.
- P2: "smooth global sections only on u > 0" is not found in any read source. The read sources confirm global 𝒥 ≅ S²×ℝ with four
  singular points and two incomplete generators for the case without a nodal string; the nodal-string pair and the C-metric
  are regular for u < 0. Primary text unread.
- P3: u < 0 branch, sign of c, time-symmetric reading: each answered as "no read source states it", with what the sources do
  print. Eq. (26) of Bičák 1968 as quoted in the review gives −1 × the review's BS news (numerical evidence, planted control passes).
- P4: references checked against arXiv API, Crossref and INSPIRE; unverified ones marked.

## Files

```
I17-rpi5/
├── README.md                 this file
├── fetch1.sh/.log            arXiv API queries and e-print downloads (first set)
├── fetch2.sh/.log            DOI attempts (one per paywalled primary), Crossref, INSPIRE
├── fetch3.sh/.log            second e-print set, INSPIRE citers of Bičák–Schmidt 1989
├── sha256_eprints.txt, sha256_eprints3.txt
├── arxiv_*/resp.xml          arXiv API records
├── eprint_*/eprint.bin       downloaded e-prints (untrusted data, never run)
├── tex_*/                    extracted TeX sources (read only)
├── doi/*.body                responses of the five DOI requests
├── crossref/*.json           Crossref work records
└── inspire/s1.json s2.json s3.json   s2 is a bad query (only its first hit is valid); s3 lists 92 citers of recid 1475097
```

The check script, its output and the report are in the main repository, branch `wip/i17-brs-reading`:
`phase4/radiation/brs_reading17.md`, `brs_reading17_check.py`, `brs_reading17_check_output.txt`.
