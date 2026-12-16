# I557-rpi5: canonical energy and radiative flux of the l = 2..5 growing modes, identity gate, planted toy, 21-mode measurement

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores, 8 GB), runner `negative-mass-rpi5-i557-me`.
Issue: https://github.com/nmoinvaz/negative-mass/issues/557 (task of the comment of 2026-12-16).
Code: branch `wip/i557-energy-balance` of nmoinvaz/negative-mass, `phase2/nonradial/energy557*`, base c7f7843.
This file was written before any run of record.  Nothing below is changed after a run of record; a failed check is reported.

## Layout

```
derive/    sympy output: eqs.pkl (second-order rows), current_none.pkl, current_drop_H0F.pkl (E, J matrices), logs, .rc
toy/       energy557_plant.py output (nominal and the three mutations)
gate/      energy557_gate.py output at the three zeros (nominal and mutations)
real/      energy557_real.py output for the 21 modes (nominal and mutations), summary.json
logs/      every log of the runs of record, with exit codes
```

## What is built

Perturbation u = (H0, H1, H2, K, F, G)(t, r), Re(u^ e^{st}), polar sector in RW gauge, Einstein plus phantom complex scalar
(eps = -1, Phi = Z e^{-i w t}); the Z frame has d/dt at fixed Z as the symmetry, so E is E_Z = E_lab - w N.
`energy557_linearize.py` derives the six second-order rows (delta S / delta u).  `energy557_current.py` checks symbolically that
the rows are self-adjoint and derives the Noether pair (e, j) with  d_t e + d_r j + u_t (P u) = 0  holding exactly (*checked
symbolically*), as matrices E, J acting on x = (u^, s u^, u^_r).  Time averages: e_H = x† E x, j_H = x† J x, and
2 eta e_H + d_r j_H = 0 pointwise on a mode with s = -eta + i sigma  (sign: Re s = -eta; growth has eta < 0, Re s > 0).
E(<R) = 1/2 int_{r0}^{R} e_H dr, F(R) = 1/2 (j_H(R) - j_H(r0)).  The identity is 2 Re s E(<R) + F(R) = 0.
E is split by the factor pair of each term: kin (both factors u_t of scalar fields), grad (other scalar-scalar pairs: gradient,
potential, the w^2 term of the Z frame), metric (both factors metric), cross (one scalar, one metric); `other` must be empty
(asserted to 1e-12).  The sign of E(<R) is fixed up to e -> e + d_r A, j -> j - d_t A; A at a radius beyond the scalar tail is of the
order of the wave amplitude squared, far below the cavity energy, so the plateau value is robust (see R_E below).

## Checks, bars, mutations (all declared here)

Every check has a runnable `--mutate=` that must make it fail.  A bar is a relative residual unless stated.

### Identity gate  (`energy557_gate.py --zero=<id> [--mutate=...] --out=FILE`)

Zeros: 130l2n1 (l = 2 s1, stored Re s 9.926839e-5, Im s 0.01906807, #502/#512), 130l3n1 (l = 3 c01, Re s 4.180437873229e-5, #548),
130l3n3 (l = 3 c03, Re s 3.0538728e-8 < 1e-7, #548/#550).  s is polished on #6's D (analytic, rtol 1e-12) before use; the polished
value and its distance from the stored one are recorded; a polished s more than 1e-6 (relative) from the stored one is reported as
a discrepancy and the gate is run at the polished s regardless.  The regular 3-plane is carried back to every Gauss node with the
QR chain recorded and matched to #6's decaying plane at r_m.

| check | bar | mutation (must fail) |
|---|---|---|
| G1  max over five radii (0.2, 0.4, 0.6, 0.8, 1.0 r_m) of abs(2 Re s E + F) / max(abs(2 Re s E), abs(F)) | 1e-4 at each zero | `drop_H0F`: zeroes the H0-F cross entries of L1 (a metric-scalar cross term) and re-derives E, J; `swapFG`: F and G swapped in x; `noH0p`: H0' set to 0 in x |

The split residual (sum of the parts minus e_H) is printed and stored (`split_resid`), not part of the exit code; the real-axis
script enforces it at 1e-12.

Mutations are run at 130l3n1 (and `drop_H0F` at all three zeros).  Exit 0 only when G1 holds.

### Planted toy  (`energy557_plant.py [--mutate=...] --out=FILE`)

phi (E < 0 for sg = +1) in a cavity x < 4, weakly coupled (g0 = 0.1, 0.05, 0.025) to a radiating chi; the control sg = -1 has the
same cavity with positive energy (g0 = 0.1, 0.05).  Complex frequency is the root of an explicit 4 x 4 determinant.

| check | bar | mutation (must fail) |
|---|---|---|
| P1  eta_rec(R) = -F/(2E) equals eta_exact at five radii; identity residual at five radii | 1e-8 | `drop_cross`: drops the phi-chi term |
| P2  real-axis golden rule eta_GR = -L_e/(2E(<R_E)), L_e = 4 L_out (Breit-Wigner, see below), at g0 = 0.05 | 5 %; error(0.025) <= error(0.1)/2; control sg = -1 at g0 <= 0.05 within 5 % | `inL` (L from the incoming component), `noBW` (no factor 4) |
| P3  signs: sg = +1 has E_phi < 0, E_chi > 0, eta > 0 (growth), E_real < 0; sg = -1 has E_phi > 0, eta < 0, E_real > 0 | exact | - |

History: the first P2 was written as -L_out/(2E) and came back at 0.25 of eta_exact at all couplings.  Cause: on the real axis
|W_in| = |W_out| and at the center of the resonance S = -S_bg, so the emitted amplitude is 2 W_out and L_e = 4 L_out.  The factor and
the falloff criterion (error(0.025) <= error(0.1)/2) were written after seeing toy data and before any real-axis run; the literal
ratio is reported at every mode too.

### Real-axis measurement  (`energy557_real.py --id=<mode> [--mutate=...] --out=PREFIX`)

Eigenfunction: #554's real-axis solution at sigma_0 (`realaxis554_star.Star`, unchanged), the 21 modes of `ellscale556_lib.MODE`,
sigma_0 and the known eta from #556's R1 records.  Field map from #554's y = (H0, w1, K, a, a1, b, b1) to u^:
H1 = i w1, H2 = H0, F = c f (a + b), G = c f (a - b)/i, c = 1/2, f the background scalar.  The solution is carried outward to r_end
(scalar sidebands decay, the wave is neutral).  Checks per mode:

| check | bar | mutation (must fail) |
|---|---|---|
| R0  residual of the six perturbation rows on the mapped fields at every node, sum-of-terms scale; fourth-order central stencil, step 3e-4 r | 1e-6 | `swapab`, `c2` (c = 1), `noH0p`, `noi` (H1 = w1) |
| R1  j_H = 0 at every node (standing wave; vacuous for the map, a sanity check of the E/J code) | 1e-10 | `noi` |
| R2  L_out read at r_edge + 18 and r_edge + 25 agrees | 1e-6 | `noH0p` |
| RM  carried solution at r_end equals #554's wave decomposition (cc, cs) on the metric components | 1e-6 | `csign` |
| split  parts sum to E | 1e-12 | - |

Exit 0 when all five hold.  A failed check at any mode is reported and the mode drops out of the count.

Estimator.  R_E = r_edge + max(12, ln(1e3)/(2 kappa)), kappa = min(sqrt(1-(w-sigma)^2), sqrt(1-(w+sigma)^2)) (the slowest decaying
scalar sideband; all 21 modes have w + sigma < 1).  E = E(<R_E).  Settled: the spread of E over R_E + (-3, 0, 3, 6) is at most 10 %
of E.  L_out is the flux of the outgoing Zerilli component alone, read at r_edge + 18/+25; L_e = 4 L_out; predicted Re s =
-L_e/(2E) (positive when E < 0).  Ratio = predicted / known Re s (known Re s = -eta of #556's R1 record).  The literal ratio uses
L_out alone (expected 1/4 of the first).  Estimator mutations, run at the 12 known modes: `Ecut3` (E at r_edge + 3, inside the scalar
tail) and `noBW` (L_e = L_out): A1 must fail for both.  `drop_H0F` (derivation without the cross term) is run for the sensitivity of
the ratio, with no pass criterion (it moved the ratio of 130l3n1 by 13 % in development).

### Acceptance  (`energy557_summary.py --dir=DIR`), declared before any l = 4, 5 mode is read

* A1  at least 11 of the 12 known l = 2, 3 modes (130l2n1-4, 130l3n1-4, 110l2n1-3, 110l3n1) have per-mode checks passing, E settled,
  E < 0 and ratio predicted/known in [1/3, 3] (the brief: within a factor of 3).
* O   at alpha_0 = 1.30, l = 3 the order of the predicted rates of 130l3n1-4 equals the order of their known Re s.
* S   the sign report: the sign of kin, grad, metric, cross and of E at every mode (21 rows).  Not an acceptance.
* l = 4, 5: the ratio is reported with the same rule, no acceptance.  Modes whose recorded |eta| is below #556's ETA_FLOOR (1e-11)
  are marked below floor and their ratio is not read as a test.
The summary exits 0 only when A1 and O both hold.

## What was seen in development (disclosure)

* The gate was run unpolished at 130l3n1 (c01) during development (max rel 7.8e-8; mutations failed at 0.11, 1.8, 0.8).
* The toy was developed and its P2 criterion revised after seeing toy data (above).
* energy557_real.py was developed on 130l3n1 only: ratio 1.007 (literal 0.252), all four parts of E negative, E plateau at
  R_E = 43.47.  The R_E rule (DE_MIN = 12 and the tail-rate term) was set from the E(<R) profile of 130l3n1 and the tail-rate
  argument, not from a ratio at any other mode.
* Blind pass over the 21 modes before the README: printed R_E, kappa and the five checks only (all five held at all 21); no E, L
  or ratio was read at any mode except 130l3n1.

## What the codes share

* #6's `polar_solver.py` and my second-order rows both use `lincommon`, `bgsub`, `angsub` (the linearization); the real-axis
  residual R0 compares #554/#501's coefficient code, which shares none of it, with those rows, so R0 checks the linearization
  itself.  #554/#501 is independent of `lincommon`.
* The gate, the toy and the real-axis script share the E/J evaluation (`energy557_lib.EJ`) and the derived matrices (the real-axis
  script and the gate use the same pickle).  The toy shares only System/EJ/lib code with the polar pipeline.
* The real-axis script shares `Star` with #554 and the R1 records of #556.
* The golden rule (L_e = 4 L_out) is calibrated on the toy, not fitted on the star.

## Runs of record (order)

1. toy: nominal, `drop_cross`, `inL`, `noBW`.
2. gate: 130l3n1, 130l3n3, 130l2n1 nominal; then `drop_H0F`, `swapFG`, `noH0p` at 130l3n1 and `drop_H0F` at the other two.
3. real: 21 modes nominal; field-map mutations at 130l3n1; `Ecut3`, `noBW`, `drop_H0F` at the 12 known modes.
4. summary on the nominal and on each estimator mutation (A1 must fail for `Ecut3`, `noBW`).
Processes: at most 2 at a time, `nice -n 10`, one BLAS thread each, started with `systemd-run --user`.

## Results of record (appended after the runs; the sections above are unchanged)

Launched 2026-12-15 with `energy557_launch.sh A` and `B` (`systemd-run --user`, nice 10, one BLAS thread); both lanes finished in under
an hour.  Exit codes of every run are in `logs/exit_codes.txt`, each log in `logs/<name>.log`.  Code commit: 367c03f on
`wip/i557-energy-balance` (checks and estimator as declared; `energy557_real.py` last changed in 8930b25).

* Toy: nominal exit 0; `drop_cross`, `inL`, `noBW` exit 1.
* Gate: 130l2n1, 130l3n1, 130l3n3 exit 0 (max rel 9.4e-8, 7.8e-8, 2.7e-5); `drop_H0F` (three zeros), `swapFG`, `noH0p` exit 1.
* Real axis: 21 modes exit 0; `swapab`, `c2`, `noH0p`, `noi`, `csign` at 130l3n1 exit 1.
* Summary: A1 11 of 12 and O met (exit 0); `Ecut3` 6 of 12 and `noBW` 0 of 12 exit 1; `drop_H0F` 11 of 12 exit 0 (sensitivity, no criterion).
* The 12th known mode, 110l2n3 (ratio 1.0000), fails the settled test only: its E(<R) is constant to 3e-5 between R = 32.8 and 48.1
  and moves at R_E + 3, R_E + 6 where the outward carry degrades.
* `real/table_none.txt` (parts of E, flux constant 1/(512 pi) to 4e-10 at 21 modes, rate = 2 f Q), `real/collect.txt` (all check
  values and mutation outcomes), `real/summary_*.json`.

Closing comment as posted: issuecomment-7757558832 (`logs/closing_comment.md`).
