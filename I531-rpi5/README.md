# I531-rpi5: equilibrated bordered Newton at L >= 70 and the planted l = 3 check of #501's solver

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores, 8 GB; shared with choptuik-large-d). Issue:
https://github.com/nmoinvaz/negative-mass/issues/531 (task agent `negative-mass-rpi5-i531-me2`).

Code of record: branch `wip/i531-ell3` of nmoinvaz/negative-mass at cae4bd3 (`indep_polar501.py` with `Problem.solve(...,
equil=True)`; the multi-start driver `indep_polar501_ell3.py`; the bit-for-bit check `indep_polar501_ell3_bitcheck.py`).
Base source for the bit-for-bit check: `indep_polar501.py` at main 2452c44, stored in `data/indep_polar501_main2452c44.py`.
Every log's first line carries its date, commit and arguments; its last line the exit code. No log is overwritten.

    I531-rpi5/
      README.md
      data/    indep_polar501_main2452c44.py
      scripts/ run_job.sh  make_jobs.sh -> jobs_records.txt  launch_records.sh   (runs of record, 3 at a time, nice 10)
               compare_newton.py  compare_count.py                                   (comparisons of two logs)
               diag_border.py  diag_scan.py  dev_mut.sh                              (development)
      logs/dev/   development runs, all before this README was written (listed below)
      logs/real/  runs of record, tags as declared below

## What the option does

`Problem.solve(s0, equil=True)` solves the bordered Newton system [[M, M' z], [c^H, 0]] after positive real row and column
scaling to max |entry| = 1 (`equilibration`), then maps the step back (dz = C y). The zeros of M and the phase of det M are
unchanged by the scaling. The default (`equil=False`) path is not touched. `--mutate=eqcol` skips the column map, `--mutate=eqrow`
leaves the right-hand side unscaled; both act only with `equil=True`.

## Development runs (before the declarations; no reading of an l = 3 zero of the real star among them)

| log (logs/dev) | what | result |
|---|---|---|
| dev_bit_mini_L40_N161 | default path vs base, mini l = 2 (40, 161) | identical (s, history, z, RESULT line) |
| dev_bit_mutate_equil | same with the current module run with equil=True | not identical, exit 1 |
| dev_eq_3a_L50_N441 | equilibrated, start 0.1335j, mini l = 3 (50, 441) | 4 its, 1.75e-10 from #528 D1's raw zero |
| dev_eq_3a_L70_N631 | equilibrated, start 0.1335j, (70, 631) | not converged in 30 its, steps 1e-7 .. 1e-6, ends 1.05e-3 from #6's s_3a, rcond 1.6e-16 |
| diag_border_L70_N631 | M and the bordered B at #6's s_3a, (70, 631) | below |
| diag_scan_L70_N631 | sigma_min of the equilibrated M(s) near #6's s_3a, (70, 631) | below |
| dev_E1_mut_<m> | each mutation, equilibrated, (50, 441), start 0.1335j, ref #528 D1 | table E1 |
| dev_C1_mut_omega | counter at C1 (50, 451) with `--mutate omega` | 74 contour points (stored: 72), csv differs |

diag_border at (70, 631), equilibrated M: sigma_1 = 44.4, sigma_n/sigma_1 = 4.4e-16, sigma_(n-1)/sigma_1 = 4.5e-7 (#528's D8
value). The bordered B has sigma_min/sigma_1 = 5.2e-15 (LAPACK's rcond warning, 1.6e-16). The eigenvalue slope
|u^H M'_e y| = 5.8e-13 against |M'_e y| = 8.9e-2. The Riccati tolerance is not the cause: R(rtol 1e-11) and R(rtol 1e-13)
differ by 4.7e-14 (relative).

diag_scan, equilibrated M(s), sigma_min / sigma_1 along Im s through s_3a (Re s = -1.06e-7):

| Im s - 0.133217 | -1e-2 | -1e-3 | -1e-4 | -1e-5 | 0 | +1e-5 | +1e-4 | +1e-3 | +1e-2 |
|---|---|---|---|---|---|---|---|---|---|
| sigma_min / sigma_1 | 5.1e-15 | 2.6e-18 | 1.9e-17 | 2.1e-17 | 2.2e-17 | 2.3e-17 | 2.4e-17 | 2.9e-17 | 2.0e-17 |

and at Re s = -1e-3 and +1e-3 (same Im): 2.8e-17 and 3.4e-17. sigma_min is at the rounding floor (below 1e-15 absolute) over
the whole band -1e-3 <= Im s - 0.1332 <= +1e-2 and |Re s| <= 1e-3, while sigma_(n-1)/sigma_1 stays 4.3e-7 .. 4.7e-7.

## Declared checks, bars and mutations (written before the runs of record)

Starts: s_3a from 0.1335j, s_3b from 0.1385j (#528's). "Converged": last step |ds| < 1e-9 within 30 iterations.
#6's references: s_3a = -1.062289865e-07 + 0.133217383804i, s_3b = -8.968263267e-08 + 0.138146034155i. mini = the mini boson
star (omega = 0.853087). N = 9L + 1 except the t10 cells, which are #528's.

| id | check | bar (pass) | mutation, expected effect (dev result) |
|---|---|---|---|
| B1 | default path of the current `indep_polar501.py` equals the base at main 2452c44 on mini l = 2 (40, 161) and t10 l = 2 (50, 451): s, history, z with `==`, and the RESULT line of main() | all identical, exit 0 | `bitcheck --mutate equil` must differ, exit 1 (dev: differs) |
| B2 | the counter at #528's C1 (t10 l = 2, box 5e-5,1.5e-4,0.018,0.020, --lucheck 24) at (50, 451) and (60, 541), current source: COUNT and LUCHECK lines equal #528's with tag and time removed; csv byte for byte | identical, exit 0 | counter `--mutate omega` at (50, 451) must differ from the stored csv (dev: differs) |
| E1 | equilibrated vs raw solve on mini l = 3 at (50, 441), both starts | both converge, \|s_equil - s_raw\| <= 1e-8 (compare_newton.py) | below |
| P1 | planted check, equilibrated, mini l = 3 at L = 70, 80, 90 (N = 631, 721, 811), both zeros | for each (zero, L): converged and within 1e-6 of #6's; and for each zero the offset falls strictly with L | the E1 mutations below (nothing converges at these cells to mutate) |
| P2 | raw solve on the same six cells | no start converges (#528: raw Newton stalls at L >= 70); one that does is a discrepancy to report | the same mutations |

E1 mutations, run equilibrated at (50, 441), start 0.1335j, against #528 D1's raw zero (-1.097318673297e-07 +
0.1332645117651i), bar 1e-8 (the check passes iff it hits):

| `--mutate` | expected | dev effect (dist to ref; converged) |
|---|---|---|
| ell | fires | 5.87e-3; yes |
| qsign | fires | 9.29e-6; yes |
| omega | fires | 1.17e-3; yes |
| kappa | fires | 4.40e-4; yes |
| moncrief | reported, does not fire | 8.8e-10; yes |
| lead | reported, does not fire | 3.6e-10; yes |
| eqcol | fires | 1.37e-6; no (30 its, steps shrinking by 0.85 per step) |
| eqrow | fires | s overflows, no return in 10 min (stopped by hand); the record run has `timeout 600`, exit 124 |

Gate: part 3 (the l = 3 zeros of the real T10 star at alpha_0 = 1.30 on a grid of L and N, and the l = 3 count in a box
narrower than `qsign`'s shift) runs only if P1 passes for both zeros at all three L. If P1 fails, the report and the stop
follow; part 3's grid and boxes would be declared in an addendum here before any real reading, and none is declared now.
A criterion is not loosened after a reading; a box is not moved after its count is seen.

Predicted before the runs (not bars): offsets from the Yukawa tails (kq 0.165 and 0.132, #528) of about 7e-7 for s_3a at
L = 70, and 1.2e-4, 3e-5, 8e-6 for s_3b at L = 70, 80, 90. P1 for s_3b can miss 1e-6 even with a converged Newton; the bar stays.

## Runs of record

`scripts/jobs_records.txt` (30 jobs), launched with `scripts/launch_records.sh` under `systemd-run --user
--unit=nm-i531-records --property=Nice=10`. Tags: `P1_<zero>_L<L>_N<N>`, `P2_<zero>_L<L>_N<N>`, `E1_<zero>_raw|equil`,
`E1_mut_<m>`, `B1_<case>`, `B1_mut_equil`, `C1_130_L50_N451`, `C1_130_L60_N541`, `B2_mut_omega`.

Started 19:15, finished before 19:52 (all 30 jobs ran; times in each log). Verdicts from `indep_polar501_ell3_record.py`
(output of record: `phase2/nonradial/indep_polar501_ell3_output.txt` on the branch; 22 PASS lines, 6 FAIL, 2 REPORT):

| id | verdict |
|---|---|
| B1 | met: default path identical on mini l = 2 (40, 161) and t10 l = 2 (50, 451); the `equil` mutation differs, exit 1 |
| B2 | met: COUNT and LUCHECK lines and csv identical to #528's C1 at (50, 451) and (60, 541); `--mutate omega` differs |
| E1 | met: equilibrated vs raw at (50, 441): s_3a 1.75e-10 (4 vs 5 its), s_3b 1.18e-9 (9 vs 6 its), bar 1e-8 |
| E1 mutations | ell 5.9e-3, qsign 9.3e-6, omega 1.2e-3, kappa 4.4e-4, eqcol (no convergence), eqrow (exit 124) fire; moncrief 8.8e-10 and lead 3.6e-10 do not (as in dev) |
| P1 | **not met**: no equilibrated solve converges at any of the six cells |
| P2 | met: the raw solve converges at none of the six cells |
| gate | **not met**: part 3 does not run |

P1 and P2 (30 iterations each; offset = distance of the last iterate from #6's zero; the iterates are not converged, so the
offsets are positions of a wandering iterate, not zeros):

| zero | L | N | equilibrated: last step, offset | raw: last step, offset |
|---|---|---|---|---|
| s_3a | 70 | 631 | 5.4e-8, 1.05e-3 | 4.5e-7, 1.05e-3 |
| s_3a | 80 | 721 | 1.6e-6, 4.02e-4 | 2.5e-6, 4.02e-4 |
| s_3a | 90 | 811 | 2.4e-6, 3.78e-5 | 4.0e-6, 3.97e-5 |
| s_3b | 70 | 631 | 2.5e-6, 4.64e-3 | 2.6e-7, 4.64e-3 |
| s_3b | 80 | 721 | 7.5e-6, 2.71e-3 | 1.1e-5, 2.71e-3 |
| s_3b | 90 | 811 | 1.7e-5, 1.01e-3 | 2.5e-5, 1.03e-3 |

The `P1_<zero>_shrink` lines of the output pass numerically (offsets fall with L) and mean nothing: the iterates did not
converge. The equilibrated and raw iterates end at the same place to two or three digits at L = 70 and 80; equilibration
changes nothing here. The development scan above is the reason.

## Diagnostic declared after P1 failed, before it ran (not a check; no bar; the exit status of its jobs is not a verdict)

D-ladder: equilibrated Newton, mini l = 3, start 0.1335j, reference #6's s_3a, at L = 62, 64, 66, 68 (N = 559, 577, 595,
613), to read where convergence stops between #528's L = 60 (Newton noise 1e-8) and L = 70, and the offset from #6 at the
cells that converge, against 1e-6. Tags `D_3a_L<L>_N<N>` in logs/real, launched by `scripts/launch_ladder.sh`.

Results (equilibrated, 30 iterations, none converged; offset = distance of the last iterate from #6's s_3a):

| L | N | last step | last iterate | offset from #6 | time |
|---|---|---|---|---|---|
| 62 | 559 | 2.1e-7 | -3.99e-4 + 0.13344i | 4.57e-4 | 115 s |
| 64 | 577 | 1.4e-7 | -1.187e-3 + 0.13369i | 1.28e-3 | 194 s |
| 66 | 595 | 2.5e-7 | -2.0007e-3 + 0.13377i | 2.08e-3 | 209 s |
| 68 | 613 | 9.5e-8 | +2.137e-3 + 0.13428i | 2.38e-3 | 219 s |

Every cell exits 1 (no convergence; the exit status is not a verdict). Convergence is already lost at L = 62, two
units above #528's L = 60 (Newton noise 1e-8, offset 5.85e-6). Steps stay between 1e-8 and 1e-6 after the first six
iterations and do not shrink. No (L, N) tried has both a converged solve and an offset below 1e-6 at L > 60.
