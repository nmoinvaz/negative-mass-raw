
## 2. Results

Everything below is *numerical evidence* (floating-point shooting at two tolerances, a spectral check and a finite-difference
solve); nothing here is *certified*. The contours are rectangles with a stated cover, and a zero outside them is not
excluded. Output of record: `bounce_complex_output.txt`; raw logs and JSON in `I236-negative-mass-sprite1`.

### 2.1 Planted cases (run before any member) and the controls

| id | what | known answer | result |
|---|---|---|---|
| P-A1 | six-factor function with a complex pair and a zero 0.001 inside the edge, through `ap_count` | 5 zeros in C1 | 5, raw winding 5.0000 at both levels (106 and 208 nodes) |
| P-A2 | Poeschl-Teller determinants for nu = 2.3+0.2i and its conjugate, through the shooting code at R1 and R2 | 6 zeros on [0.1, 3] x [-0.6, 0.6] (three conjugate pairs), 4 on [1, 3] x [-0.6, 0.6] | 6 and 4 at R1 and R2, margins <= 1e-4 |
| D-S | D(conj W) = conj D(W), S m = 0.2 | 0 | 4.5e-10 |
| P-B1 | PT, nu = 3e-3, real path | W = 3e-3 | Richardson (n2, n3) 6.1e-8 relative; order 2.02 |
| P-B2 | the same through the complex contour (bump above x = 0) | W = 3e-3 | 4.1e-11; order 1.82 |
| P-B5 | Ellis wormhole (2/x^2 pole, short tail), complex contour | W^2 = 1.397052434332 | 2.9e-11 |
| P-B3 | V = 2 k^2 / sinh^2(k x), k = 0.03, a pole with a 2/x^2 tail, W = k | W = 0.03 | **FAIL as declared** (below) |
| P-B4 | the same with k = 0.08 (added after P-B3 failed) | W = 0.08 | **FAIL** (below) |

**P-B3 and P-B4 are not met.** P-B3 (run `planted_fd_run1.log`): the mode is lost at n1, found at n2 and n3 at 22 % and
5 % below the exact energy, with 2 to 6 copies of eigenvalues per grid (ARPACK copies of one eigenvalue within 1e-5) and
one extra eigenvalue of -2.1e-6 at n3. P-B4 (`planted_fd2.log`): the right eigenvalue at all three grids and an
extra eigenvalue of -2.7e-6 and -1.7e-7 at n1 and n2 (none at n3). Both fail the declared "exactly one eigenvalue" criterion.
What is known of the cause: (i) the same P-B4 in the smaller box K = 0.5 (X = 500, the `fd_box` control run) has one eigenvalue at all three
grids and Richardson errors of 2.7e-5 (n1, n2) and 1.7e-6 (n2, n3), so the planted pole itself is resolved and the extra eigenvalue belongs to the
long box (X = 3e4) at coarse grids, where it shrinks to zero as n grows; (ii) in the development runs of k = 0.01 the energy error was about
3 r^2 for the relative grid spacing r in the 2/x^2 part of the tail, against E = k^2 (A1), which is what makes P-B3 (E = 9e-4) lose its mode at n1.
The five members have exactly one eigenvalue in [3e-4, 0.1] at every grid (B4), so the extra eigenvalue does not occur there. The weak planted
state through the smooth contour (P-B2) and the pole with a short tail (P-B5) pass, so the combination "weak state through a 2/x^2
pole" is not demonstrated by a planted case. No threshold was loosened; P-B3 and P-B4 stay failed in the record.

Controls (each run once; exit status 1 means the mutation was caught; all as predicted in section 1.5 unless stated):

{{MUT}}

What the controls did, against section 1.5: `eps` at S m = 0.2 changes the count from 2 to 3 and `ned_off` at S m = 0.45 from 3 to 4 (the latter
runs fail the comparison with #223's roots, which the unmutated S m = 0.45 also fails; the change of count is what shows they fire). `merge_wrong` loses
both real roots at m = 0.10; `ned_off` moves the roots at m = 0.1 and the pair at m = 0.2 away from #223's. `pt_depth` gives counts 2 and 0 as predicted.
`fd_vhat` (V̂ x 1.05) moves the B3 q = 0.09 mode from W = 0.014650 to 0.0622 and the S m = 0.6 mode from 0.0023934 to 0.0084554. `fd_wall` removes the B3 q = 0.09 mode at
all grids. `fd_box` (K = 0.5) moves the planted state at W = 3e-3 by 14 % instead of losing it; `fd_box2` (K = 0.2) loses it. `fd_nodeform` on P-B2 (no
pole) only moves the result to the round-off floor of the real solver (2.7e-6 against the declared 1e-6); it removes the mode at P-B4 and P-B5, where there is a pole.
The first `fd_nodeform` run on P-B5 stopped with an exception (infinite V at the node on the pole, `nodeform_ellis_run0_crash.log`); the repaired run is in the table.
`ap_coarse` gives count -1 against 5.

### 2.2 The argument-principle counts

Counts of zeros of D(W) (growing modes e^(W t)) on the rectangles of 1.2. "AP" is the integer winding at level 1 and level 2
(the raw winding at level 2 in brackets, within 1e-15 of an integer on C1); "R2" is the same on the level-1 nodes at
rtol 1e-12. "Spectral" is `bounce.spectral_member` S-A (N = 401) and S-B (N = 801) on the same rectangle; its Y-form
(throat in the static region) output has a line of box eigenvalues at Re W = 0.04 to 0.06 (X = 800, `spec_*.json`) that is not a
mode, so only eigenvalues with Re W >= 0.1 are counted there, plus the AP's own real roots below 0.1 (a rule fixed after the
first spectral output, not before). The C0 rows are the thin strip Re W in [0.004, 0.03], |Im W| <= 0.1.

{{AP}}

Findings:
- **Counts.** All 17 members on C1 have an integer winding at both levels, equal at the two levels, with no increment above
  0.7 rad (`PASS` (a), (b), (c) in every log); R1 and R2 agree at the members where R2 was run (S m = 0.1, 0.2, 0.3, 0.45,
  B1 q = 0.74{{R2NOTE}}). On C1 the smallest |D| on a contour is 0.235 of the median |D| (S m = 0.4), so no zero lies close to a node.
- **Against the spectral count.** With the rule above, S-B equals the AP count at all 17 members of C1. S-A agrees at 12 of 17
  and gives 5 at S m = 0.45, B1 q = 0.77 and 0.775, 12 at B1 q = 0.76 and 6 at 0.765 (box eigenvalues above 0.1 at N = 401): those
  S-A counts differ from S-B and are not counted as a disagreement of the AP. The C0 strip: AP 0, 0, 1, 0 at S m = 0.3, 0.35, 0.4, 0.45 against
  spectral S-A = S-B = 0, 0, 1, 0 (S m = 0.4: the real mode W = 0.0107 of #223); AP is also 0 at S m = 0.05 ... 0.25.
- **Against #223's roots.** 6 of the 9 members of #223's tables that lie inside C1 agree (and 3 of 3 on the C0 strip). **Three do not**: S m = 0.4 (AP 2: a complex pair; #223 lists only 0.0107, which is outside C1), S m = 0.45 (AP 3: the real
  root 0.094289 and a pair; #223 lists only the real root) and B1 q = 0.775 (AP 3: the real root 0.073779 and a pair; #223 lists only the real
  root). Each pair is a root of the shooting determinant at R1 and R2 (`refine`, residual <= 2e-12, R1 against R2 <= 5e-10), and
  the S-B spectral output contains it:

| member | W (Re, Im) | lambda = W^2 |
|---|---|---|
| S m = 0.35 | 0.332574042 +- 0.352725014i | -0.013809 +- 0.234614i |
| S m = 0.4 | 0.257973275 +- 0.288756513i | -0.016830 +- 0.148983i |
| S m = 0.45 | 0.172272583 +- 0.181222500i | -0.003164 +- 0.062439i |
| B1 q = 0.775 | 0.134780682 +- 0.131786846i | +0.000798 +- 0.035525i |

  Cause of the miss in #223: its spectral check keeps eigenvalues with Re lambda > 1e-3 (`LAM_MIN`, 1e-6 in the code) and its complex search
  starts from those; a pair with |Im W| > Re W has Re lambda < 0 and is dropped. The continuation of the pair of S m = 0.3 in m
  (`follow_pair`, R1, residual <= 1e-12) crosses Re lambda = 0 near m = 0.3 and stays a root up to m = 0.45
  (0.3984 + 0.3872i at 0.30, 0.2580 + 0.2888i at 0.40, 0.1723 + 0.1812i at 0.45). The other members without a value in #223's tables are S m = 0.05 (real roots 0.2338 and 0.9691, no #223
  value to compare), S m = 0.15, 0.25, 0.35 (a pair each) and B1 q = 0.765 (a pair, no real root: the two real roots of q = 0.76 have merged).
- **A transition in B1.** Real roots 0.102543 and 0.152211 at q = 0.76, a pair alone at q = 0.765, a real root and a pair at q = 0.77 and 0.775.
  The horizon crosses the throat at q = 0.7594 (x_h = -7e-4 at q = 0.7595); q = 0.78 has p < 0 and no horizon and is not counted.
- **Horizon at rho_h = 0.** B2 q = 0.1 has x_h = 0; it is computed in 2.4 and not counted. No member of the argument-principle runs has
  a horizon at x = 0 (S m = 0.5 and the B2 family are outside them).
- **Spot check on the larger contour** (Re W in [0.03, 4], |Im W| <= 3, R1): {{BIG}}

### 2.3 The merger of the two real roots of S

| method | result |
|---|---|
| real-axis count (240 points of W in [0.4, 0.8], R1), bisection on m | 2 roots -> 0 in m in [0.100195, 0.100391], m* = 0.10029 |
| zeros with Im W > 0.01 on Re [0.2, 1], Im [0.01, 0.8] (AP, R1), bisection | 0 -> 1 in the same bracket, m* = 0.10029 |
| double root (minimum of D over W = 0, R2, Brent in m) | m* = 0.1003101 at W = 0.582102 |

The merger is at **m = 0.1003** (M1, M2 and M3 agree to 1.7e-5; the issue asked 1e-3). The real roots at m = 0.1 are 0.5564 and 0.6081, 3e-4 below
m*: the pair opens as the square root of m - m* with a large coefficient (about 3). The total count on Re [0.2, 1.0] x [-0.8, 0.8] is 2 at all
eleven values m = 0.10, 0.11, ..., 0.20; the real-root count is 2, 0, 0, ..., 0. #223's roots at m = 0.1 (0.55641, 0.608131) and the pair at m = 0.2
(0.506993 +- 0.36810i) are reproduced to 1e-5 and 1e-4. The pair at m = 0.2 is the product of this merger, which sits
just above the m = 0.1 of #223's table.

### 2.4 The weak modes by mapped finite differences

Reference: #223's R2 shooting (10 digits, `bounce_output.txt`), re-shot here (B5: 2.9e-9 to 8.6e-9 relative). The unextrapolated grid values are
shown to give the size of the discretization error; Richardson pairs are (n1, n2) and (n2, n3), n1 = 6241 to 6297 (throat members) or 814 and 847.

{{FD}}

All five members have exactly one eigenvalue with 3e-4 <= W <= 0.1 on each of the three grids (B4), the pairs of Richardson values agree to
1.3e-5 or better (B2, declared 3e-4), the box K = 30 and 40 agree to 9e-9 or better (B3), and the contour at eta = 0.3 against 0.5 agrees to
7e-7 or better (B6). Below the pole (eta = -0.5) the throat members give the same W to 1e-8 or better (reported, not gated):
there is no logarithmic term at the throat to that accuracy. **B1 holds for the four counted members with 8e-9 to 8.4e-7 (n2, n3) where 1e-3 was
asked; B2 q = 0.1, with its horizon at rho_h = 0, gives 6e-8 and is not counted.** The weak modes of #223's R1 and R2 shooting are
therefore reproduced by a method that shares with it only the background A(x), A'(x), R L_R and the expression of V̂ (`vhat_check`, run after the finite-difference runs: equal to
`Bg.Vhat` to 7.3e-12 at worst over 200 radii in [1e-2, 50] per member). A 5 % change of V̂ (`fd_vhat`) moves W at S m = 0.6 and B3 q = 0.09 by far more than 1e-3.

### 2.5 What this does not show

- Only the rectangles of 1.2: a zero with Re W < 0.03 and |Im W| > 0.1, or with |W| beyond the rectangles, is not excluded. The larger contour is a spot check at
  four members only.
- The pair of S m = 0.45 and the weak real mode at m = 0.4 are counted, but nothing is said about S m in (0.45, 0.5] or about the B2 family.
- The AP count assumes D is analytic in Re W > 0 up to the real positive scaling; the throat continuation is #223's (upper half circle), and the
  finite-difference check at B3 agrees with it above and below the pole.
- The planted case "weak state through a 2/x^2 pole" is not met (P-B3, P-B4).
- Radial modes in the static region only, as #223.

## 3. Reproduce

From this directory, `~/venv/bin/python` (numpy, scipy, sympy, mpmath), `OMP_NUM_THREADS=1`, `nice -n 10`:

```
bounce_complex.py planted_ap; bounce_complex.py planted_fd; bounce_complex.py planted_fd2; bounce_complex.py planted_ellis
bounce_complex.py ap ID --region=C1|C0|C1big --res=both|R1 --out=F.json; bounce_complex.py spectral_count ID --region=C1|C0 --out=F.json
bounce_complex.py ap_report DIR; bounce_complex.py merger [--quick]; bounce_complex.py follow; bounce_complex.py refine ID Re Im
bounce_complex.py fd ID --out=F.json; bounce_complex.py fd_report DIR; bounce_complex.py vhat_check; every command above takes --mutate=NAME
```

Cost on this machine at nice 10 (one process each): `ap` at R1 on C1 1 to 3.5 min, R2 4 to 40 min; C0 about 10 s; `merger` 12 min; `fd` at a throat
member 10 to 15 min (the grids go to 25 000 points), at the other members under 1 min; `planted_ap` 16 min.
