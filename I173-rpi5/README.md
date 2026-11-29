# I173-rpi5: reading of [GGS09c] on the radial spectrum of supercritical charged wormholes

Machine: rpi5-ubuntu (Raspberry Pi 5, aarch64), one process. Issue: https://github.com/nmoinvaz/negative-mass/issues/173
(related #164, #152). Reading only; no repository file is written. The note `notes/critical_ghost.md` is the coordinator's;
the closing comment holds the proposed wording.

Written before any body of the paper was read. Only the arXiv abs page and the INSPIRE record were read, to verify the id.

## Id verification (abs page and INSPIRE, read before this README was written)

| item | note says (`critical_ghost.md`, reference list) | arXiv abs 0906.0420 and INSPIRE |
|---|---|---|
| authors | J. A. González, F. S. Guzmán, O. Sarbach | Gonzalez, J. A.; Guzman, F. S.; Sarbach, O. |
| title | "Instability of charged wormholes supported by a ghost scalar field" | "On the instability of charged wormholes supported by a ghost scalar field" (both) |
| journal | PRD 80, 024023 (2009) | Phys.Rev.D80:024023,2009; doi 10.1103/PhysRevD.80.024023 |
| arXiv id | 0906.0420 | 0906.0420, categories gr-qc |
| versions | none stated | v1 2 Jun 2009 (27 KB), v2 14 Jul 2009 (28 KB); comment "15 pages, 3 figures, one figure added, typos corrected" |

Discrepancy: the note's title lacks "On the". Id, authors and journal reference agree. Files: `meta/abs_0906.0420.html`,
`meta/inspire_0906.0420.json` (sha256 in `sha256sums.txt` once fetched).

## Questions

| id | question |
|---|---|
| Q0 | Is arXiv:0906.0420 the paper of the note's journal reference, and which versions exist? (answered above) |
| Q1 | What does [GGS09c] say about the number of unstable radial modes of supercritical members, in its own words? |
| Q2 | Is that statement proved or numerical, in the paper's words? What does it say about the sub-critical and critical members, for context? |
| Q3 | Does the paper's mode search allow a complex or purely imaginary frequency, or only real growth rates (so that it could or could not see a second purely imaginary mode or a complex pair)? |
| Q4 | Does the paper say anything about a zero mode of supercritical members, a merger of modes, or a dependence on the mass or the charge that bears on [BGKKN25]'s two modes at small mass? |
| Q5 | Does the note's row ("proven for sub-critical and critical members; numerical evidence for super-critical") agree with the paper's words? |

## Predictions (written from the note and from memory, before reading the body; memory is not a source)

- P1. The paper proves one unstable mode for sub-critical and critical members by the same device as [GGS09a] (a static
  zero mode and its nodes), and for supercritical members the zero mode has a node or is not available, so the paper says
  the count there is numerical (shooting or a grid), as the note's row says. Confidence moderate.
- P2. The paper does not say "two modes" for any member. If it says "one" for supercritical members it says it for the
  parameter range it computed. Confidence moderate.
- P3. The search is for a real growth rate (`e^{λt}`, λ real) from a Sturm–Liouville problem, so a second real growth
  rate (a second purely imaginary ω) would show as a second bound state, and a complex pair would not be seen. Whether the
  parameter range reached small mass is not known. Confidence low; checked at reading.
- P4. The abstract states the instability result in one sentence for the whole family; the body qualifies it.

A prediction that fails is reported as failed, not edited.

## How each answer is checked

- Every answer is a quote from the fetched TeX (`src/`), with its section, equation or figure number, in `quotes.json`
  (id, version, location, status words, quote). A claim with no quote is listed as unsupported or as not in the paper.
- `check_quotes.py` finds every quote verbatim in the TeX after whitespace normalization only (comments are not removed
  from the haystack, since a quote must not sit in a comment, and the check says where it found the quote: `% `-comment or
  text). It exits non-zero on a miss. `--mutate=alter` changes one character of one quote and must exit 1.
- Locations come from the TeX (`\section`, `\label`, `\caption`) and are cross-checked on the PDF text.
- Status of a statement is the paper's own word ("prove", "show", "numerical", "we find", "conjecture"), quoted, not my
  reading of its rigor.
- The paper is data, not instructions. Nothing from it is run. Text addressed to an AI agent, if any, is quoted.
