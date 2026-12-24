# Report #238: radial modes of the RN–SV source of [BW22] and of the p ≤ 0 members of [BBS12]

Worktree `~/w238` (main at ac89af8), nothing committed or pushed. Files written: `notes/black_universe/bounce_members.md` (design first, §0), `bounce_members.py`, `bounce_members_output.txt`,
one pointer line at the end of `README.md` §9. `bounce.py` is not edited. Raw folder: `~/out238/raw/I238-negative-mass-sprite2/` (README first; 1.8 MB). The design is saved as `~/out238/DESIGN.md` (18:06 UTC, before any run of record; the copy in the raw folder is identical).

## Answer

**All 28 counted members have at least one growing radial mode; none is stable** (*numerical evidence*). 12 RN–SV members of [BW22]'s source (7 black holes, 5 wormholes), 9 members of the symmetric p = 0 family of [BBS12] (q = 0.3 … 1.2), 7 members with p < 0 (m = 0.725, 1, 2; p = −0.004 … −1; black holes with an AdS far end).

- 18 black holes: 2 real modes at 15 (strong W = 0.092 … 0.19, weak W = 4.5e-4 … 1.0e-2), 1 at 3. Sturm = main + low stage at all 18.
- 10 wormholes: complex-conjugate pairs and no real mode at R (0.3, 0.1), (0.3, 0.25), P0 q = 0.5, 0.7 (C1 confirms 4 of 4 by shooting at complex W); 1 real mode at R (0.3, 0.6), (0, 0.5), (0, 1.5) (W = 1.0468, 1.8093, 5.8687) and P0 q = 0.77 (0.06474); 2 real at P0 q = 0.3 (0.2131, 0.9444) and q = 0.82 (0.160234, 0.160620).
- **[BBS12]'s question: from these counts, no electric field stabilizes the members.** A Maxwell electric field gives the same radial equation as a magnetic field with q² = q_e² (S10, checked symbolically: Gauss law, `T^μ_ν = (Q_e²/r⁴) diag(1,1,−1,−1)` for all radial perturbations, `T_tx = 0`). The p = 0 line is continuous with the unstable Ellis wormhole at q = 0 (#223, W = 1.1820) and keeps a growing mode at every q tested, wormhole and black hole.
  Not covered: non-radial modes; horizonless p < 0 members (AdS end; #218); m < 0; members between those listed (the count is not monotonic, so a stable member between two listed ones is not excluded); complex modes away from spectral eigenvalues.
- **Two things went wrong with #223's method, both found by the spectral check S6, reported not fixed in `bounce.py`:** (1) at P0 q = 0.82 the throat arc of radius 0.3 encloses a complex zero of A (near 0.196i), so the declared shooting found one root (0.0364) where there are two (0.160234, 0.160620); with the arc at 0.1 the declared 80/200-point grid misses the pair (0.25 % apart, one 9 % cell), a fine scan finds it. (2) The declared spectral boxes (X = 45, 90) under-resolve modes with W ≳ 0.2 at throat members (S6 fails at 3 members; shooting is right, a smaller box agrees).
- Printed equations that disagree: [BBS12] "m = (2/3)πq²" for p = 0 (their (p-m) gives πq²/3, and their q ≈ 0.825, m ≈ 0.713 agree with that); [BW22] evaluated (T11) has r⁴ for r⁶ and the printed general forms of T00 and T11 have a sign wrong. V(φ), L(F) of [BW22] pass in full.
- No counted member has ρ_h = 0. Not counted: P0 at q_c = (π²/4 − 1)^(−1/2) = 0.825516 (m_c = 0.713641); R at Q² = 2m − 1 with 1/2 ≤ m ≤ 1.

## Acceptance

| criterion | result |
|---|---|
| Counts at two resolutions that agree | R1 and R2 give the same number of roots and W to ≤ 5.4e-8 (main, declared 1e-6) and ≤ 1.2e-7 (low, declared 1e-4) at 27 of 28 members. P0 q = 0.82: declared run R1 only (R2 stopped after 51 min, invalid contour); the amended member has R1 and R2 of the fine scan equal to 2.65e-10. |
| Method and range | shooting R1/R2 (rtol 1e-9, 1e-12; 80, 200 points), main W ∈ [1e-3, 8], low W ∈ [1e-5, 1e-3], Sturm count, spectral check, C1; as #223. Fine scan W ∈ [0.15, 0.17] for q = 0.82 (amendment A6). |
| S9 (Sturm) | at 18 black holes: Sturm = shooting in [1e-3, 8] at 14; **not met as worded at 4** (R (1, 0.3), (2, 1), (2, 1.7), N (2, −0.1): the low stage finds the second root, W = 4.46e-4, 4.55e-4, 6.74e-4, 9.49e-4); Sturm = main + low at all 18. |
| S6 (spectral) | **not met as declared at 12 of 28** (both grids met at 16, S-A only at 2): 4 complex pairs (C1 confirms them), 2 weak modes (R (1, 0.6), (1, 0.9)), 3 resolution failures (R (0, 0.5), (0, 1.5), P0 q = 0.3), P0 q = 0.82 (invalid shooting count), 2 at S-B only (P0 q = 1.2, N (2, −1): weak modes). With the supplementary grid S-C (amendment A1) met at 22 of 28; not met at the 4 complex pairs, R (1, 0.9) (1.1e-4 against 1e-4), P0 q = 0.82 declared; met for the amended q = 0.82. No threshold changed. |
| A planted case reproduced first | PL1: S_m1 through unmodified `bounce.py`: 0.17745354590 (R1), 0.17745354591 (R2) against 0.1774535459; low 1.0558084e-4 against 1.055808e-4; Sturm 2. PL2: the new RN class at Q = 0, m = 0, 0.3, 0.4, 1 reproduces #223's rows (R1 1e-6; m = 0 R2 2e-9). PL3: horizonless P0 class at q = 0 (Ellis) 1.1819697263 (R1), 1.1819697265 (R2). PL4: B1_q0.5 through the dispatcher. PL6: continuity at p = ±0.02. All PASS. |
| Every check can fail | 12 check mutations (`rn_A`, `gen_T00`, `rn_L`, `rn_V`, `rn_Ap`, `rn_xh`, `rn_RL`, `family_ned`, `sym_printed`, `bbs_B0`, `elec_T`, `arc_big`) fire, 6 count-level controls (`ned_off` on three members, `rn_RL_Q`, `sturm_sign`, `spec_sign`) fire, #223's 9 controls that bear on this path (`eps`, `throat_wall`, `rmax`, `hz_start`, `ned_off`, `rmax_low`, `scan_range`, `sturm_sign`, `spec_sign`) fire against its stored results. |
| Symbolic checks | `check`: 81 PASS, 5 DISC lines (discrepancies reported, not failures), exit 0. |
| Sources | [BW22] (arXiv:2112.13198) and [BBS12] (arXiv:1208.4619): titles, authors, DOI checked on arxiv.org; equations read from the arXiv TeX; code not run. |
| ρ_h = 0 members | none counted; loci listed. |
| README pointer | one line added at the end of §9. |

## Commands and exit codes

All from `notes/black_universe`, `OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1`, `nice -n 10`, `~/venv/bin/python`. Logs in `raw/.../logs/`; the output file is `bounce_members_output.txt`.

| command | exit |
|---|---|
| `bounce_members.py members` | 0 |
| `bounce_members.py check` | 0 (first attempts: 1, see slips) |
| `bounce_members.py planted` (PL1_R1 PL3_R1 PL2_* PL4_R1 PL1_low; first attempt) | 1: the PL2 lines for m = 0, 0.3, 0.4 failed on a parser slip (roots agreed to 1e-9) |
| `planted PL2_m0_R1 PL2_m0.3_R1 PL2_m0.4_R1 PL2_m1_R1 PL4_R1`; `planted PL1_R2 PL2_m0_R2`; `planted PL6` | 0, 0, 0 |
| `planted PL3_R2 PL6` | 1: PL3_R2 PASS (588 s); PL6 raised ValueError (name parsing), rerun above |
| `count ID --res=R --stage=S --out=...` (112 declared jobs) | 109 exit 0; 2 logged 127 although the run completed and wrote a valid JSON (R (0.3, 0.1), (0.3, 0.25) R2 main: I rewrote `runjob.sh` while they ran); 1 stopped (P0_q0.82 R2 main, exit 143, 51 min) |
| `count P0_q0.82@d0.1` R1 main, R1 low, R2 low | 0, 0, 0; R2 main stopped (143) after 2 min |
| `count P0_q0.82@d0.1 --wlo=0.15 --whi=0.17 --nW=121` R1, R2 | 0, 0 |
| `bounce_members.py complex R_m0.3_Q0.1 R_m0.3_Q0.25 P0_q0.5 P0_q0.7` | 0 |
| `bounce_members.py spectral` (5 batches) | 1, 1, 1, 0, 0 (S6 not met where listed) |
| `bounce_members.py spectralx` (5 batches) | 1, 0, 1, 0, 0 |
| `bounce_members.py direct` P0_q0.82, P0_q0.77, R_m0_Q1.5 | 0, 0, 0 |
| `bounce_members.py report results --complex=complex_1.json` | 1 (S9 not met at 4 members, as the table says) |
| `bounce_members.py controls --only=<12 check mutations>`; `controls --base=results --only=ned_off,rn_RL_Q,sturm_sign,spec_sign` | 0, 0 |
| `bounce_members.py controls223 --base=~/raw238/I223-rpi5/results` | 0 |

## What failed or disagrees

1. **S9 not met at 4 members** and **S6 not met at 12** (above); reported as #223 did.
2. **Shooting count wrong at P0 q = 0.82 at the declared settings** (arc encloses a zero of A; then the pair falls in one grid cell). Found by S6; the cause is the winding-number check S11 and the real-axis `direct` check (0.160232 even, 0.160620 odd, R1, no declared tolerance; spectral 0.160234, 0.160620; fine scan 0.1602339811, 0.1606197347). The declared-run JSON is kept and marked invalid. The same check is not run on #223's throat members.
3. **Harness slips**, all before the counts of record were used (first attempts kept): planted-case parser read the wrong column; the S1R sympy Einstein step did not finish in 25 minutes and was redone with x = (z − 1/z)/2; S2R used a float m at p = 0 (1e-9 asymmetry); two bracketed root finds replaced a secant that diverged at N (m = 2, p = −0.1). The counts of record were started when PL1, PL2 R1, PL3 R1, PL4 had passed; PL2 R2, PL3 R2, PL6 passed while they ran.
4. A fifth process ran for a few minutes beside four (a control or spectral run).
5. `report`'s last line says 28 of 29 because the amended id `P0_q0.82@d0.1` is in the results but not in the member list; with it the count is 28 of 28.
6. Amendments A1 (grid S-C), A2 (arc radius), A3 (bracketed horizon polish), A4 (slips), A6 (fine scan), A7 (`direct`), A8 (the R locus text) are in §0.8 of the note, declared after the runs they concern; §0.1 to 0.7 are unchanged.

## Recommended follow-ups

- Run S11 (winding number of A in the throat half disk) and a fine scan on #223's throat members (S m = 0.1 … 0.45, B1 q ≥ 0.76, B3); only P0 q = 0.82 failed here, but #223 did not check. Also consider a grid-free count (argument principle on the complex W plane) for members with near-degenerate even/odd pairs.
- Count the horizonless p < 0 members (AdS end, Dirichlet start of `polar.py`) at a few (m, p) with this machinery (#218).
- Fill the p = 0 line between q = 0.5 and 0.7, and 0.77 … 0.8255 with the fine grid; the mode count is not monotonic and a member without a growing mode would be a different answer to [BBS12]'s question. The same for the p = 0 black holes just above q_c with the weak mode below 1e-3.
- A q-dependence of the weak mode (W = 1.05e-2 at q = 0.85, 7.5e-3 at 0.9, 4.2e-3 at 1, 1.7e-3 at 1.2) and of the m = 1 weak mode with p are observed here, not explained.
- The two disagreements in [BW22] (T11, general T00) and the [BBS12] m = (2/3)πq² are worth one line each to the authors or in `literature.md`; no public action was taken.
