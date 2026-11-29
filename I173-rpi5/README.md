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

## Answer

[GGS09c] (arXiv:0906.0420, PRD 80, 024023; v1 and v2 read) proves one unstable radial mode for every subcritical and critical
member (Sec. IV.A, IV.B). For supercritical members it gives no count. It reports numerical evidence of "a similar unstable
mode" (Abstract) from a single-term fit of the throat amplitude (Sec. IV.C) and from a one-root Wronskian match on a complex
Gamma (Sec. IV.D). It says nothing about a second mode, a zero mode or a merger. Its eigenvalue is real below nu* ~ 0.55 and
complex above (Sec. V). Statement table: closing comment on the issue; every quote is in `quotes.json` (68 records).

## Predictions against results

| id | result |
|---|---|
| P1 | Held. Subcritical (IV.A): the regular master equation has a zero mode (TeX line 606), which is the first excited bound state, so the operator has precisely one negative eigenvalue. Critical (IV.B): a unique bound state from [hApQ95]. Supercritical: numerical, as the note says; "zero mode" does not occur in IV.C, IV.D or V (N2). |
| P2 | Held in substance. No "two modes" for any member. "One" appears for sub-critical and critical only; for supercritical members there is no count (N1, N2 in `quotes.json`, absence checks C7). |
| P3 | Partly wrong. The search is for a complex Gamma = beta + i omega, not for a real growth rate (IV.D, Eq. 70). It allows a complex pair or a real value but follows one root by fine-tuning Gamma. It cannot, as written, report a second root. |
| P4 | Not as written. The abstract has two sentences, "We prove ..." for subcritical and critical members and "numerical evidence" for supercritical ones (A1, A2). The body adds the qualifications (IV.C "Short of an analytic proof", the three possibilities for beta as nu -> 1 "beyond the scope of this paper"). |

## Files

| file | what |
|---|---|
| `fetch.sh`, `fetch.log` | the fetch (plain curl, generic user agent, 3 s apart); log has status, bytes, sha256 |
| `meta/` | arXiv abs page and INSPIRE record read to verify the id |
| `src/` | e-prints and PDFs of v1, v2 and "latest" (latest = v2, same sha256), extracted into `src/0906.0420v1/` and `src/0906.0420v2/`. Nothing in them was run. |
| `sha256sums.txt` | sha256 of every file in `src/` and `meta/` (paths from this folder); regenerated once after `meta/` was added, so the first version (paths relative to `src/`) is not kept |
| `pdftext/` | `pdftotext -layout` cache of the two PDFs, used by C4, C6 and C7 |
| `build_quotes.py` -> `quotes.json` | the 68 records: verbatim quote, version, section, equation or figure number, status words, expected pages |
| `pages.json` | page locator output of `check_quotes.py --pages`, read back by `build_quotes.py` |
| `check_quotes.py` | checks C1-C8 (below) and the mutations |
| `nu_map.py` | derived map between [GGS09c] (gamma_1 = 0) and [BGKKN25]; not printed in either paper |
| `run_checks.sh`, `run_checks.log` | clean run and every mutation with exit codes |
| `*.log` | `check_quotes.log`, `check_quotes_mutate_<name>.log`, `nu_map*.log` |

External pin: `../I164-rpi5/src/2510.11406v2/main.tex`, sha256 f9584b53ac0c9b6dcf89a9e120b0ce814a5d370359bf0188826b42a339057938
([BGKKN25], read in #164, checked by C8). Quotes B1-B4 are from it.

## Checks in `check_quotes.py`

| id | check |
|---|---|
| C1 | the quote is in the TeX, found after whitespace normalization only, in text and not only in a `%` comment; number of occurrences reported |
| C2 | the section computed from the TeX headings at the quote equals the stated one |
| C3 | the equation, figure or lemma number computed from the TeX labels (and the printed number on the PDF page) equals the stated one, with the stated position (before, after, in, ref, text) |
| C4 | the TeX-free runs of the quote are found on the stated PDF page (SKIP, said in the log, for the three math-only records II1, II2, II4) |
| C5 | each status word (prove, numerical, ansatz, ...) occurs in the quote |
| C6 | figure legend strings (F1-*, F2-*) are on the stated PDF page and not in the TeX |
| C7 | absence: terms that would signal a second mode or a count (N1, N2) have 0 hits in the TeX and in the PDF body before its reference list, for both versions; controls show terms that must hit do hit, in the right sections |
| C8 | sha256 of every file in `sha256sums.txt` and of the external pin; no unlisted file in `src/` and `meta/` |

Mutations, each must exit 1 (`run_checks.log`): `alter` (one character of one quote), `comment` (one record's quote replaced by text that sits only in a `%` comment of the v2 TeX), `sec`, `num`, `words`, `pages`, `pdfnum`, `pdf`, `lacks`, `control`, `sha`, `unlisted`, `external`. The clean run
exits 0 (341 checks, 0 failed, 3 SKIP). `nu_map.py` has `--mutate=mass|time|inverse`.

## Figures 1 and 2 (visual, not machine-checked; page 11 and 12 of the v2 PDF)

- Fig. 1 left: omega (vertical, 0 to 1.2) against beta (horizontal, 0 to 1.2), one point per nu, three methods (2nd order,
  8th order, matching). omega = 0 for beta from about 1.2 down to about 0.55. At beta about 0.55 omega leaves 0 nearly
  vertically, reaches about 1.15 at beta about 0.1 and the point "nu = 0.96" is at beta near 0. Single curve, no branch.
- Fig. 1 right: beta (0 to 0.3) against nu from 0.9 to 1; beta = 0.25 at 0.9 falling to about 0.005 at 0.96.
- Fig. 2: the same (beta, omega) plane for gamma_1 = 0.1, 0.2, 0.3, 0.4; same shape, onset of omega at beta about 0.55 to 0.62.
  The caption says only "a threshold between purely exponential growth and exponential oscillating growth". No matching
  points are plotted for Fig. 2.
- Neither figure shows a second curve, a second growth rate or a point marked as a second mode.

## Comparison with [BGKKN25] (derived, `nu_map.py`; figure values read by eye)

For gamma_1 = 0, b = 1, gamma_0 = 0 (so B = r_T = 1) and Lambda = i nu: r = cos(nu y)/cos(y), r_T = 1, M = nu sin(nu pi/2) r_T,
the asymptotic time is T = t/cos(nu pi/2). So omega_I r_T = beta cos(nu pi/2) with beta per throat proper time.

| quantity | value | source |
|---|---|---|
| (r_T/c)/tau_0 at r_T = 10 km, tau_0 = 28 us | 1.191 | [BGKKN25] text, arithmetic; [GGS09c] beta(0) about 1.2 (Fig. 1 left, by eye) |
| nu* = 0.55 | M/r_T = 0.418 | [GGS09c] IV.C text, derived map |
| BGKKN25 merge M/r_T = 0.28 (Fig. 3, by eye) | nu = 0.440 | derived inverse |
| BGKKN25 merge omega_I r_T = 0.42 (by eye) at nu = 0.44 | beta = 0.545 | derived; [GGS09c] Fig. 1 onset beta about 0.55 (by eye) |
| nu = 0.9, beta = 0.25 (Fig. 1 right) | M/r_T = 0.889, omega_I r_T = 0.039 | derived |

Not decided here: the onset in beta agrees, the onset in nu does not (0.55 against 0.44). Inference, mine and untested: a
fit of one term A cos(omega tau - delta) exp(beta tau) sees only the dominant root and the real part of a conjugate pair, so
it sees a pair above the merger and misses the weaker second imaginary mode below it; and omega ~ sqrt(nu - nu_b) is hard to
resolve in a finite-time fit just above the bifurcation.

## Slips

- First `check_quotes.py` run: `KeyError: 'pages'` (pages.json not yet generated); added the `--pages` locator.
- The page locator returned two-page windows and false positives (II1's run also occurs in the abstract, Greek letters lost by
  the squash); fixed by span-0 first, raw NFC search for PDF-kind records, and manual pages for II1.
- C7's first PDF absence run counted the reference list ("bifurcation 2-sphere" in [9], "number of bound states" in [23]); the
  PDF scan now stops at the reference list `[1] `, and the control that this start is found is a check of its own.
- C7's term "second" hit IV.C ("second-order accurate stencils"); the terms are now "second mode" and "second unstable".
  No term was dropped to make a check pass.
- `sha256sums.txt` was regenerated from this folder's root after `meta/` was added.
