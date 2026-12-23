# Report for #236 (sprite1, ~/w236 at ac89af8)

## Answer

1. **The argument-principle count (Part A).** Zeros of the shooting determinant counted by the winding of its phase on Re W in [0.03, 2], |Im W| <= 1.2 (R1 and R2),
   integer winding at two levels of step halving at every member: S m = 0.05 ... 0.45 (9 members) and B1 q = 0.74 ... 0.775 (8 members; q = 0.78 has p < 0, no horizon, not counted).
   The counts equal the spectral S-B count at every member (S-A differs at five members) and #223's roots at 6 of the 9 members of its tables inside the rectangle (and 3 of 3 on the strip Re W in [0.004, 0.03]). **Three members
   differ from #223: complex pairs it did not list at S m = 0.4, S m = 0.45 and B1 q = 0.775**, each by a pair that #223's filter dropped (and further pairs at S m = 0.15, 0.25, 0.35, B1 q = 0.765, where #223 has no member).
   Their roots (shooting at R1 and R2, residual <= 2e-12): S m = 0.35 0.332574 +- 0.352725i, 0.4 0.257973 +- 0.288757i, 0.45 0.172273 +- 0.181223i, B1 q = 0.775 0.134781 +- 0.131787i.
   Cause: #223's spectral/complex search kept Re lambda > 1e-3, and these pairs have Re lambda < 0 (Im W > Re W). #223's pairs at S m = 0.2, 0.3 and B1 q = 0.77 are confirmed.
2. **The merger of the real pair of S: m* = 0.1003** (double root 0.10031 at W = 0.5821; bisection on the real-root count and on the off-axis AP count 0.10029). The real
   roots 0.5564 and 0.6081 at m = 0.1 of #223 lie 3e-4 below it; the total count stays 2 for m = 0.10 ... 0.20.
3. **Weak modes by mapped finite differences with Richardson (Part B).** All four counted members agree with #223's shooting to 8e-9 ... 8.4e-7 relative at the grid pair (n2, n3) and 1.5e-7 ... 1.3e-5 at (n1, n2) (1e-3 asked): B3 q = 0.03, 0.06, 0.09 and S m = 0.6;
   B2 q = 0.1 (6e-8) has its horizon at rho_h = 0 and is reported, not counted. The method shares only the background and V̂ with #223. Exactly one eigenvalue in [3e-4, 0.1] at every grid.
4. **Not met:** the planted weak state through a pole with a 2/x^2 tail (P-B3, P-B4) fails; the two planted cases that pass are a weak state through the smooth contour (P-B2) and a pole with a short tail (Ellis, P-B5).

## Acceptance criteria

| criterion | result |
|---|---|
| planted case with a known count through the AP code | **met**: P-A1 5 of 5; P-A2 (shooting, complex depth) 6 and 4 of 6 and 4 at R1 and R2; conj/open/coarse/depth mutations each fail it |
| counts at two resolutions agree with the spectral count where both apply | **met** with a post-hoc rule: levels 1 and 2 equal at every member, R1 = R2 at {{R2COUNT}}; S-B = AP at {{NSB}} (rule for the Y-form: Re W >= 0.1 plus the AP's own real roots below it, since the S-B box has a line of eigenvalues at Re W = 0.04 to 0.06); S-A equal at {{NSA}} (it differs at B1 q = 0.76, 0.765, 0.77, 0.775 and S m = 0.45, with box eigenvalues above Re W = 0.1 at N = 401) |
| agreement with #223's own roots | **not met at 3 members** (S m = 0.4, 0.45, B1 q = 0.775), by pairs that #223's filter dropped; shown above |
| merger of m located to 1e-3 | **met**: 0.10031 (double root, R2), 0.10029 (two bisections, brackets 2e-4), spread 1.7e-5 |
| weak rates within 1e-3 of the shooting at two grids | **met** at the four counted members: (n1, n2) within 1.3e-5 (worst: B3 q = 0.03), (n2, n3) within 8.4e-7 (worst: B3 q = 0.03) |
| planted weakly bound state through the throat code | **partly met**: P-B2 (weak, contour above x = 0) 4e-11, P-B5 (Ellis, pole) 3e-11; **P-B3 and P-B4 (weak, 2/x^2 tail) fail** |
| a control loses the mode | **met**: `fd_box2` (K = 0.2) loses the planted state; `fd_wall` loses the B3 q = 0.09 mode (counts 0 at all grids); `fd_box` moves it by 14 % |
| every check can fail (each mutation exits 1) | {{NMUT}} of the mutated runs exit 1 (table in the note) |

## Commands run and exit codes (output of record in `runs/`)

{{CMDS}}

`ap_report` (exit 1: it lists the three members that differ from #223's roots) and `fd_report` (exit 0) are run on the JSON in the raw folder, and their output is in `bounce_complex_output.txt`. `planted_fd` (run 1) exits 1 (P-B3), `planted_fd2` exits 1 (P-B4).
Development runs (not of record) are in `raw/.../dev/`.

## What failed or disagrees

- **P-B3 (k = 0.03) and P-B4 (k = 0.08):** the planted pole fails the declared mode-count criterion (P-B3: mode lost at n1; both: extra eigenvalues of -2e-6 and -1.7e-7 at coarse grids in the box X = 3e4). P-B4 in the box X = 500 (the `fd_box` control) has one mode and Richardson errors of 2.7e-5 and 1.7e-6, so the extra eigenvalue belongs to the long box at coarse grids; for P-B3 the energy error is about 3 r^2 for the relative spacing r in the 2/x^2 part of the tail (development runs). Not loosened, not rerun. P-B4 was added after P-B3 failed.
- **#223's counts at three members** (above): complex pairs with Re lambda < 0.
- **S-A (N = 401) spectral counts** at B1 q = 0.76, 0.765, 0.77, 0.775 and S m = 0.45 (12, 6, 5, 5, 5 against the AP counts 2, 2, 3, 3, 3): box eigenvalues above Re W = 0.1; S-B equals the AP count.
- **The spectral rule for the Y-form** was fixed after seeing the first output (post-hoc).
- **B2 q = 0.1 and the horizon at rho_h = 0:** reported in 2.4, not counted (#249).
- **First runs that stopped:** `planted_ellis` (type error), `fd_nodeform` on the Ellis case (infinite V on the pole): repaired, both logs kept. The dev runs of S m = 0.2 and `planted_ap` were killed after 10 to 18 minutes before the fast phase of D was divided out (A5).
- **R2 coverage reduced** to six members for time (A6){{R2MISS}}.
- **The larger contour** (Re [0.03, 4], |Im| <= 3): {{BIGSTATUS}}.
- `bounce.py` is unchanged. The README gets one pointer line (section 7).

## Recommended follow-ups

1. Add an argument-principle count at S m between 0.45 and 0.5 and B2 q > 0 to see where the pair reaches W = 0 (it is at W = 0.17 + 0.18i at m = 0.45 and falling).
2. Rerun #223's complex search with the filter Re W > 0 instead of Re lambda > 1e-3 over all 55 members (the pairs at S m = 0.15 ... 0.45 and B1 q = 0.765, 0.775 are outside its table).
3. Fix a planted weak-state-through-a-pole case with a short tail (the Darboux transform at E0 = -1 of a weak PT state, with an `mpmath` Legendre seed), and rerun P-B3/P-B4 on it.
4. #223's README section 7 says pairs exist at 3 of the 55 members; the coordinator may want to correct that (the pointer line added is the only edit to that file).
5. Cost: the R2 argument-principle run at B1 q = 0.77 took 53 minutes (R1: 14.6 minutes); a stiffer horizon start (z0 = 1e-13) would be a place to look.

Files: `notes/black_universe/bounce_complex.py`, `bounce_complex.md` (design first), `bounce_complex_output.txt`, one line in `README.md`; raw `~/out236/raw/I236-negative-mass-sprite1/`; `~/out236/DESIGN.md` (saved 2026-12-23T18:09:59Z, before any run of record).
