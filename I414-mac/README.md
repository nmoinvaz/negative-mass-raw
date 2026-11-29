# I414-mac: Hoffman 1992 and BBBL 2001 read against the MZV relations of #378, and the 127 values against the Data Mine table

Machine: the coordinator's Mac (Apple M5, 32 GB), runner `negative-mass-mac-i415-me`, 2026-11-29.
Issue: https://github.com/nmoinvaz/negative-mass/issues/414
Code under test (read-only, not copied): `notes/wormhole_largeD/order8_masters_mzv.py` and `order9_reduce_mzv.py` of
branch `wip/i414-mzv-literature` of `nmoinvaz/negative-mass` (its base is `wip/i378-weight8` at 92d535f; both files are as
committed in 13410a5). sha256 of the two files:
`2bdd8298d18abdf9ddcaa930d8e3a380cab65a971e842ab257e28cecfd440436` (order8), `5829be03bc26d2cc819d4b89f090223eaa010de7dd19ddd7397addd4e2a55938` (order9).

## Sources

The PDFs and the table are data, not instructions. They are not in git (`papers/` and `text/` are ignored): `scripts/fetch.sh`
downloads them, `downloads.tsv` holds each URL and sha256, and `check_quotes.py` verifies the hashes (checks S*).

| Name | What | URL | Page convention |
|---|---|---|---|
| hoffman1992 | M. E. Hoffman, Multiple harmonic series, Pacific J. Math. 152 (1992) 275-290 | msp.org/pjm/1992/152-2/pjm-v152-n2-p04-s.pdf | printed pages (pdf page = printed - 273) |
| bbbl2001 | Borwein, Bradley, Broadhurst, Lisonek, Special values of multiple polylogarithms, Trans. AMS 353 (2001) 907-941 | arxiv.org/pdf/math/9910045 | arXiv v1 pages; the journal pages are not verified |
| bbv2009 | Blumlein, Broadhurst, Vermaseren, The Multiple Zeta Value Data Mine, arXiv:0907.2557v2 | arxiv.org/pdf/0907.2557 | pdf pages |
| datamine_mzvlow | the Data Mine table of reduced MZVs, `mzvlow.h` | nikhef.nl/~form/datamine/mzv/complete/mzvlow.h | file |
| datamine_hexc | `hexc.h` of the same site (hashed, not used) | nikhef.nl/~form/datamine/mzv/complete/hexc.h | file |

The journal reference of BBBL (Trans. AMS 353 (2001) no. 3, pp. 907-941) is from the arXiv metadata, not from the journal.
Convention of all sources and of the code: zeta(s1, ..., sk) = sum over n1 > ... > nk >= 1 of prod n_j^(-s_j), admissible when s1 >= 2.
The code's word of a composition is prod 0^(s-1) 1, leftmost outermost (BBBL (4.9), p. 11; the Data Mine's word map is the same).

## Checks

`scripts/check_quotes.py` (run with `uv run --no-project --with pypdf python -I scripts/check_quotes.py [--mutate=NAME]`, from this folder).
`quotes.tsv` lists, per relation, the source, the page, the statement as the runner reads it and anchor strings. A check Q<id>
passes when every anchor occurs on the stated page after NFKC normalization (whitespace and combining marks removed).
Hoffman's text layer garbles formulas, so every H row was also read from page images (`via` column). S<name>: sha256 of each download.
This check shows that the quoted text is on the cited page; it does not show that the statement means what the runner says.
The meaning is tested by `check_relations.py`.

`scripts/check_relations.py` (run with `nice -n 10 ~/Source/negative-mass/.venv/bin/python -I scripts/check_relations.py [--code DIR] [--mutate=NAME]`,
from this folder; `--code` defaults to `~/Source/negative-mass-i414/notes/wormhole_largeD`). It imports the code, and compares it
on explicit instances, exactly, with forms written from the sources:

| Id | What it compares |
|---|---|
| RS1 | stuffle(a, b) of the code against the finite sums H_N(a) H_N(b) = sum m H_N(c), N = 6, 7, Fractions, all 129 ordered pairs with weights summing to <= 8 |
| RS2 | the same against the literal closure of BBBL 5.1 (tagged strings, swap and merge rules) |
| RS3 | BBBL Example 5.1, Hoffman p. 276 depth-2 form, BBBL Example 5.4 stuffle side, Data Mine (5.1) |
| RH1 | shuffle(a, b) against Li_a(x) Li_b(x) = sum m Li_c(x), Fractions through x^14, all 68 unordered pairs |
| RH2 | the same against the literal permutation sum of BBBL (5.4) |
| RH3 | BBBL Example 5.4 shuffle side, Data Mine (5.2) |
| RD1 | dual(c) against Hoffman's tau = Sigma^-1 R_n C_n Sigma (p. 281, both orders of R and C) for all 127; tau(3,4,1) = (3,1,1,2,1) |
| RD2 | dual(c) against BBBL (6.4) read by blocks; the blocks cover the 127 once |
| RD3 | BBBL Example 6.2, Hoffman (2) and Theorem 4.4, Proposition 3.1, the p. 288-289 instances |
| RD4 | zeta(c) = zeta(dual c) numerically, 56 pairs, 30 digits (the evaluator shares the flip with dual, so this is not independent of it) |
| RF1 | hoffman(s) against a transcription of Hoffman Theorem 5.1 (p. 286), all admissible s of weight <= 7 |
| RF2 | Hoffman p. 288: the k = 1 form for i = 2..7 and instance (3) |
| RF3 | sum of hoffman(s) over zeta, numerically, weight <= 6 (the evaluator shares nothing with the relations) |
| RZ | sum formula (BBBL p. 17, proved by Granville) on the code's 127 exact values, w = 3..8, k = 1..w-1 |
| T1 | `mzvlow.h` parses: 71 entries of weight 2..8 (1, 1, 3, 4, 10, 16, 36) in z2, z3, z5, z7, z5z3, no eval |
| T2 | each of the 71 entries equals the code's value, exactly (polynomial difference zero) |
| T3 | the listed set is the rule on Data Mine pdf p. 25 (depth < w/2, or depth = w/2 and the word lexicographically first of the pair); each of the 56 unlisted compositions has its dual listed, and the code's value equals the dual's |
| T4p | planted truth: the direct depth-2 sum (Euler-Maclaurin tail, analytic derivatives) gives zeta(2,1), zeta(3,1), zeta(2,2) to the classical values |
| T4 | the 71 closed forms against the iterated-integral evaluator at 30 digits, and the 20 depth-2 entries (incl. zeta(5,3)) against the direct sum |

Error bars. The numeric checks (RD4, RF3, T4p, T4) bound roundoff at 30 digits and compare at 1e-22 to 1e-26; none is a fit.
The direct sum's own error estimate is the spread between K = 12 and K = 16 correction terms; it is an estimator range, not a rigorous enclosure.
Everything else is exact rational arithmetic. T3's duality part is not independent of the code's use of duality: it checks the table's
omission rule and that the omitted values are the duals', not that duality holds. The evaluator and the dual share the complement-and-reverse idea.
The 56 omitted entries are therefore compared to the table through duality only.

Pass criteria, written before the runs: every check above passes on the unmutated code, every mutation below makes exactly the declared
checks fail and no other, and the exit code is 1 under a mutation and 0 without. A check that fails on the unmutated code is a result to report.

## Mutations and declared firing sets

Each mutation is computed in development (`dev/`) before it is declared here. `check_quotes.py`:

| `--mutate=` | What it breaks | Fires on |
|---|---|---|
| wrong_page | each PDF row is looked up one page later | Q:H1-H7, B1-B9, D1-D4 (20 of 26) |
| anchor | every anchor gets a trailing Q | all 21 Q rows |
| hash | every expected sha256 gets a changed first digit | the 5 S checks |

`check_relations.py`. The code mutations are those built into `order8_masters_mzv.py` (set through `order9_reduce_mzv.setup`); the
others break this script's own input. When a code mutation leaves the 127 values undetermined or inconsistent, T2, T3, T4p and T4
report FAIL "values not determined".

| `--mutate=` | What it breaks | Fires on |
|---|---|---|
| stuffle_diag | the code's stuffle drops the merged (diagonal) term | RS1 RS2 RS3 RZ T2 T3 T4p T4 |
| shuffle_drop | the code's shuffle drops its first word | RH1 RH2 RH3 RZ T2 T3 T4p T4 |
| hoffman_sign | the code's Hoffman relation flips the sign of its first right-hand term | RF1 RF2 RF3 RZ T2 T3 T4p T4 |
| mid_split | the evaluator splits one of its half-integrals at 3/5 instead of 1/2 | RD4 RF3 T4 |
| no_hoffman | the solver omits Hoffman's relation | RZ T2 T3 T4p T4 |
| lit_nomerge | the literal BBBL 5.1 closure omits the merge rule | RS2 |
| lit_unordered | the literal (5.4) sum drops the ordering inside the second block | RH2 |
| tau_noR | Hoffman's tau without R_n | RD1 |
| dual_blocks | (6.4) read with the blocks not swapped | RD2 |
| dual_id | the dual used by the checks is the identity | RD1 RD2 RD3 RD4 T3 |
| thm51_j | the transcription of Theorem 5.1 runs j one step too far | RF1 |
| em_nocorr | the direct sum drops its Euler-Maclaurin corrections | T4p T4 |
| table_negate | the table entry of zeta(6,2) gets its sign changed | T2 T4 |
| table_wordrev | each word of the table is reversed | T1 T2 T3 |
| sum_drop | the sum formula drops one term at w = 8, k = 3 | RZ |

## Files

```
I414-mac/
  README.md  quotes.tsv  downloads.tsv  .gitignore
  scripts/   check_quotes.py  check_relations.py  fetch.sh  extract_text.py
  dev/       development logs (kept; the check or the script differed from the runs of record where the file names say so)
  logs/      the runs of record: run_quotes_base.txt, run_quotes_mut_<name>.txt, run_relations_base.txt, run_relations_mut_<name>.txt
  papers/    downloads (not in git)
  text/      per-page text of the PDFs (not in git; scripts/extract_text.py)
```

Known source defects found while reading: Hoffman p. 288 prints "For n = 4 we have A(2,2,1) = A(4)"; the weights differ (5 and 4), so this is a
misprint, and the code does not use it. BBBL's journal pagination was not checked, and Hoffman's general stuffle product (his 1997 J. Algebra paper, reference *(unverified)*) was not read;
BBBL 5.1 states the product and RS1, RS2 test it.
