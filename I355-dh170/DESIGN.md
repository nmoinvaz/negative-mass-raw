### Design (written before any run of record; saved as `DESIGN.md` of the raw folder at the same time)

Machine: dh170-fedora (Intel Core i7-7700, 8 cores, Linux 7.2.11; shared with other projects). Base 3a6fc452; the crate change is commit f8e6e8b8.
**Toolchain, pinned:** rustc 1.100.0 (0ef1bc386 2026-11-09) and cargo 1.100.0 (3acc79c0c 2026-11-05) from Fedora; every build is
`cargo build --release --locked -j 2` against the `Cargo.lock` of the base, which this change does not touch (multishoot 5.0.0 and 10.2.2,
multidouble 6.1.0 and 10.5.1). **Python:** `~/Source/negative-mass-venv314/bin/python` = Python 3.14.10, scipy 1.18.1, numpy 2.5.4.

**What the pilot found (development runs, `I355-dh170/dev/`, alpha_0 = 1.30 unless said).**

1. *The window.* A thin-wall star lies above phi_b, the larger root of the central slope c(P) = 1 - lam P + mu P^2 - w^2 Z_c (P = phi_c^2), at
   x = phi_c - phi_b = 1.7e-7 to 3.4e-7. It is the separatrix between a shot that falls (u goes negative, oscillates and turns up) and one that
   rises (u > 0 throughout, phi grows to 0.6, 1.0, ...). The old class rule (u > 0 at r > 0.05 is undershoot) calls both sides undershoot, so the
   scan of `bracket_pc` (phi_c from 0.008 to 0.03 in 220 steps of 1e-4) sees no change, and the step is 300 to 600 times the window:

   | alpha_0 | phi_b | phi_c of #6's BVP star | x = phi_c - phi_b | relative dP | c(phi_c) |
   |---|---|---|---|---|---|
   | 1.10 | 0.0190162966 | 0.0190166365 | 3.400e-07 | 3.576e-05 | 7.189e-05 |
   | 1.15 | 0.0189273743 | 0.0189276352 | 2.608e-07 | 2.756e-05 | 5.344e-05 |
   | 1.20 | 0.0188734698 | 0.0188736866 | 2.168e-07 | 2.297e-05 | 4.356e-05 |
   | 1.25 | 0.0188353021 | 0.0188354896 | 1.875e-07 | 1.991e-05 | 3.715e-05 |
   | 1.30 | 0.0188059336 | 0.0188060996 | 1.660e-07 | 1.766e-05 | 3.255e-05 |

   (phi_c from `I6-mac/stars/follow.jsonl`, the rows with `"target": true`; Z_c = 1/alpha_0^2; `dev/window.log`, `dev/class2_a130.log`.)
2. *Precision.* The shooting problem is unstable: an error grows as e^(kappa r) with kappa about 1.4 inside and e^(2k (r - r_s)), 2k about 1.8, outside the
   wall. In double-double (eps 1.2e-32) the shot of the 1.30 star leaves the decaying solution at r = 48.7, before r_m + 1 = 52.69 and before the
   normalizing radius 67.65: `starsteps`, `starcheck` and `d` stop with "more than 200000 Taylor steps by r = 4.87e1 (the shot has left the decaying
   solution)". So the star of a thin-wall model is solved and built in quad-double (eps 1.5e-64) and rounded to double-double steps for the table,
   the plane and D. Changing the bracket alone cannot give a usable star.
3. *Other bounds.* The quad-double secant's F2 reaches a floor of about 1e-37, so 50 eps_QD is out of reach; the lane stops at 50 eps_DD = 6.16e-31
   (6 to 7 secant steps). The star's Taylor tolerance is 1e-45 in the quad-double lane (1e-50 changes phi_0 at r = 52 by 2e-17 relative, M and alpha by 1e-29).
   Planted truth for the lane: on the weak-field star (omega = 0.7603, where the double-double lane is valid) the quad-double lane gives
   P_c = 3.86682473052039692307928581646120e-04 against double-double's ...646122e-04, Z_c = 9.8111972688634189570471151947896e-01 against ...478970e-01,
   as 10^-30 relative differences (251 s against 11 s; `dev/`, `p1_weak_qd.out`).

**The change** (commit f8e6e8b8; `star.rs`, `main.rs`).

| Part | Change |
|---|---|
| `bracket_pc` | The default path is the base's, line for line: the guess search g(1 +- w), w = 1e-4 doubling to 0.5, then the 220-step scan, then (new) `anchored_bracket`, then the base's panic. A star that the guess and the scan serve never reaches the new code. After the first fallback `late` stays true within one `solve_central`, so the later secant steps go straight to the ladder. |
| `anchored_bracket` | No guess is needed: it is anchored on P_b, the larger root of c(P) = 0 at the trial Z_c (closed form). Probes P_b (1 + d), d = 1e-12, 2e-12, 4e-12, ... up to 0.5 (26 shots when the window is 1.8e-5 wide: d reaches 3.4e-5 at the 26th probe), with the **late class rule**: u > 0 counts as undershoot only after u has been negative, and P growing past 4 P_c while u has not been negative counts as overshoot. The first overshoot closes the bracket, its lower end the last undershoot probe before it. |
| `shoot` | The class rule has the flag `late`; `late = false` is the base's text (`x0 > 0.05 && u > 0` and `u < -50`). |
| errors | `anchored_bracket` returns nothing when c has no real root, when no undershoot probe comes before the first overshoot (the window is below P_b (1 + 1e-12)), or when 0.5 is passed without an overshoot. `bracket_pc` then panics "no bracket of the central amplitude for zc = ..." as before, so a missed window is an error (exit 101). The shot's own panic (200000 steps) stays. |
| `starlane=qd` | `star`, `starsteps`, `starcheck`, `jtable`, `jtablehash` and `d` take `starlane=dd` (default) or `qd`. `qd`: `star` solves and prints 64 digits with `startol=1e-45` and the secant stop `ftol` (default 50 eps_DD), the others build the star from 64-digit `pc=` `zc=` in quad-double and round each step's coefficients to double-double (`Star::to_dd`). `ftol=` is a new argument; its default for `dd` is the base's 50 eps. |
| `pcguess=` | **Not added.** The ladder is anchored on the closed-form P_b, so a thin-wall star needs no amplitude guess, and a wrong guess cannot hide a window. The arguments the runner supplies are below. |

**How the five stars get their arguments.** From #6's scipy stars, `I6-mac/stars/follow.jsonl` (the rows with `"target": true`, in the order
alpha_0 = 1.10, 1.15, 1.20, 1.25, 1.30; the BVP star of #10 at tolerance 1e-8, snapshots `I6-mac/stars/snap/star_a1.{1000,...,3000}.npz`), as `crate_star` of the pilot
`I6-mac/pilot/compact_polar_v1.py` passed them: `omega` = the row's `w`, `zguess` = 1/alpha_0^2, `rnorm` = r_s + 25/k and `rclass` = r_s + 40/k with k = sqrt(1 - omega^2) and r_s the row's `rs`
(the defaults 32, 60 and 0.98 are those of the weak-field star), `eps=-1 lam=10240 mu=21845333.333333332`.

| alpha_0 | omega | zguess | rnorm | rclass | BVP phi_c | BVP M |
|---|---|---|---|---|---|---|
| 1.10 | 0.43125267717778815 | 0.8264462809917354 | 50.23033886100045 | 66.85578928937866 | 0.019016636544975516 | -0.9503982753067494 |
| 1.15 | 0.4228383219690106 | 0.7561436672967865 | 55.19501414925024 | 71.74755767255883 | 0.01892763518283 | -1.9321614861877305 |
| 1.20 | 0.422998999631687 | 0.6944444444444444 | 59.66318497418941 | 76.21709836310188 | 0.01887368658437337 | -3.1925472726169937 |
| 1.25 | 0.4269071267868463 | 0.64 | 63.771557498494616 | 80.35905619103708 | 0.018835489563460088 | -4.717834972055361 |
| 1.30 | 0.4328271212979357 | 0.5917159763313609 | 67.65203419733598 | 84.29139483402705 | 0.018806099642715807 | -6.501539990528183 |

**The check of the guess.** Nothing about the star is taken from the BVP except these arguments. The star is accepted only by the STAR bars below,
which compare it with the BVP star, so a bracket on the wrong separatrix or a wrong root gives a star that fails them.

**Checks. Each has a control that must fire, and a pass rule written here (declared before any run of record; none is changed afterwards).**

| id | check | pass rule | control (must fail) |
|---|---|---|---|
| B0 | The base 3a6fc452 rebuilt (`--locked`, default and `lib_plane`) reproduces the stored outputs, all with default arguments: (a) `star` pc and zc against the head of `I196-mac/crate_star_steps.jsonl`; (b) `starsteps rend=62` (163 steps), every x0, x1 and 20-digit coefficient string against that file; (c) `s3_steps.py` of #288 on the base binary, the six `--out` files `cmp` with `I288-negative-mass-sprite2/s3_steps_out_final`; (d) `jtablehash` of the six cases against the table hashes of `I288-negative-mass-sprite2/C1b_hash_bh_default_bh_libtable_new.log`; (e) the 22 default checks of `taylor_polar.py`, the check lines token by token against `I288-negative-mass-sprite2/c2/G1.log G2.log G3.log` | (a) to (d): equal. (e): equal in every token that is not a time; S2 and V4 may differ as #288 found (their values depend on the checks before them and on the platform) and are then listed. If anything else differs: stop; nothing after B0 is trusted until the cause is known | `mutate=start_term` on the base-equivalent new binary changes pc (dev: the 17th digit), so (a) and (b) fail; `s3_steps.py --mutate=lib_last4` exits 1 |
| BI | The new binary against the base, the same commands, outputs equal after the time fields (`seconds`, `t_*`, `wall`) are blanked: `star` at default, `zguess=0.95` and `zguess=1.0` (the guess path of `f2` runs in every secant step after the first; dev: exit 0, equal on base and new, 6 secant steps each); `starsteps rend=62`; `starcheck`; `jtablehash` of the six cases; `d lane=dd l=2 gammas=1,10,100` and `d lane=f64 l=6 gammas=1,100` on the default star; and R1 (which also runs `d` at l = 2 and 6 in f64, dd and qd, `planted` and `star`) of the 22 checks with `target/bins` holding the base builds as old and the new builds as new (65 + 65 records, every field but the times) | all equal; every command exits 0 on both; 22 passed, 0 failed (TS needs a scipy timing file and is not run, as in #288) | `mutate=start_term` on the new binary: the `star` output differs (dev: the 17th digit); R1's own control `r1_ulp` |
| BRK | The five stars: `star starlane=qd` with the arguments of the table; each exits 0 | `secant_iters` < 30 and the star is accepted by STAR | `mutate=anchor_step` (below) on every star |
| STAR | alpha_c = Z_c^(-1/2), phi_c = sqrt(P_c) and M_ext (of `d`'s `setup` record, from the star's tail) of each star against alpha_0, the BVP phi_c and the BVP M of the table | each within 1e-7 relative (the BVP's own tolerance is 1e-8; dev, alpha_0 = 1.30: 1.3e-9 in alpha_c, 4.3e-11 in phi_c, 1.3e-9 in M; alpha_0 = 1.10: 1.2e-9 and 5e-11 in alpha_c and phi_c) | `mutate=zc1`: alpha_c = 1 in the printed record, |alpha_c/alpha_0 - 1| = 0.0909, 0.1304, 0.1667, 0.2000, 0.2308 |
| REACH | The quad-double star reaches r = 62 (`starsteps starlane=qd rend=62` exits 0 with `r_end` >= 62, 406 steps at alpha_0 = 1.30); the double-double lane does not: `starlane=dd` with the star's pc and zc rounded to double-double stops with the 200000-step panic before r_m + 1 | the first exits 0 on all five; the second reports each star's departure radius, and it must stop on alpha_0 = 1.30 (departure 48.7 < 52.69) | the double-double lane on alpha_0 = 1.30 (the unmodified lane is the control) |
| MISS | A missed window is an error: `anchor_step` (probes at phi_c = phi_b + 1e-4 k, the old step) and `anchor_root` (the smaller root P_a, where no window exists) and `late_off` (the old class rule in the ladder) each give exit 101 and the panic "no bracket of the central amplitude" on each of the five stars, and print no star | exit 101 on all five stars for each of the three, stderr names the bracket | these three are the controls of BRK; their unmutated runs exit 0 |
| X | Evaluator only: D(gamma) at gamma = 1, 10, 100, l = 2, of scipy's `DriftProblem` (`taylor_drift.py`, plant `crate`, rtol 1e-10, phi_cut 1e-9) on the crate's own star (`starsteps` lines as `CrateStar`, R = 62, its M_ext) against the crate `d lane=dd l=2 starlane=qd rm=<r_m> gammas=1,10,100` on the same star and the same r_m (scipy's rule, `PolarProblem(...).rm` on the T10 star). eta = \|D(extra_chunks=1)/D(extra_chunks=0) - 1\| and tau = \|D(rtol 1e-12)/D(rtol 1e-10) - 1\|, scipy's own scatter, measured at each of the three gamma (#196's floor) | **AGREE** when \|gap\| = \|D_scipy/D_crate - 1\| <= 1e-8. **FLOOR** when \|gap\| <= 3 max(eta, tau). A star-gamma passes if either holds; the record says which. A gap above both is reported as a discrepancy and nothing is loosened | `d mutate=mext0` (M_ext = 0 in the exterior) against the same scipy value: gap far above both (dev, alpha_0 = 1.30, gamma = 1: scipy with M_ext = 0 changes D by +3.19 of its value, the crate's mutation by +3.04) |
| Y | End to end, the issue's comparison: the crate's D on its star against scipy's `PolarProblem` on the BVP star at tolerance 1e-10 (T10, rtol 1e-10, phi_cut 1e-9, #6's settings) at its own r_m, the same gammas | \|gap\| <= 1e-8 (the acceptance of task 6 of `compact_polar.md`), or a **named difference**: Y's gap is the sum of the evaluator gap (X) and the star gap (scipy on the crate's star against scipy on the T10 star), each reported, so a gap above 1e-8 is attributed to one of them | the same `mext0` run |
| WEAK | The weak-field star (omega = 0.7603, the crate's defaults) through the same X and Y code at gamma = 1, 10, 100, l = 2 | the same pass rules | `mext0` |
| STORED | For alpha_0 = 1.10, 1.20, 1.30 the stored scipy D of `I6-mac/data/dcmp_a1.{10,20,30}.json` (T8 and T10, gamma = 1, 10, 100) against Y's scipy value | equal to 1e-8 relative (the same code and settings on another machine; the stored T8 and T10 values differ by 1.5e-10 to 5e-9) | none (a reproduction); a gap above 1e-8 is reported as a discrepancy |

**Mutations, with the expected effect computed before it is declared** (all in the crate's `mutate` hook; each run alone).

| mutation | what it does | expected effect | declared from |
|---|---|---|---|
| `anchor_step` | the ladder's probes are phi_c = phi_b + 1e-4 k | the first probe is a rise (x is 1.7e-7 to 3.4e-7 and the step is 300 to 600 times it), no undershoot before it, no bracket: exit 101 on all five stars | analytic; dev run, alpha_0 = 1.30: exit 101 after 20 s (`dev/mut_anchor_step.err`) |
| `anchor_root` | the ladder is anchored on the smaller root P_a | the probes (to P_a (1 + 0.5), phi up to 1.22 phi_a = 0.0131) lie below phi_b where no probe rises: no overshoot, exit 101 | analytic; dev run: exit 101 after 23 s |
| `late_off` | the ladder uses the old class rule | every probe is undershoot, the ladder ends at d = 0.5 with no bracket: exit 101 | analytic; dev run: exit 101 after 27 s |
| `zc1` | Z_c = 1 after the solve | alpha_c = 1, the STAR bar fails (values above) | analytic |
| `mext0` | the exterior of `d` takes M_ext = 0 | D moves by about +3 of its value at gamma = 1 (alpha_0 = 1.30 dev: -1.4706e-3 to -5.945e-3); X and Y fail | dev run |
| `start_term` | the series term of the central state is dropped | `star` at default changes pc at the 17th digit; BI and B0 fail; STAR does not see it (1e-16 against 1e-7) | dev run |

**Time.** One star solve at alpha_0 = 1.30: 527 s (1.10: 416 s) at one process; `starcheck` 0.4 s; the crate's D at three gamma 28 s (table 23 s); scipy's
D on the crate's star at gamma = 100: 112 s, `PolarProblem` about 50 s (#6: 1.4, 4.4 and 49 s at gamma = 1, 10, 100). Projection of the runs of record
at one process: five stars 45 min; five X (three gamma, eta and tau) about 1 h; five Y 10 min; the 22 checks of BI about 1.1 h (#288: 3800 s on a loaded
machine); B0 and the controls 1 h more. About 5 h of cpu, 3 h of wall at two processes, far below 24 h, so no reduced plan. The pilot is alpha_0 = 1.30
(the costliest, the narrowest window), timed. Processes: `nice -n 19`, `OMP_NUM_THREADS=1`, at most two (one while the 1-minute load average, other
projects included, is above 18), long runs under `systemd-run --user`, logs written line by line.

**Not done (scope).** gamma = 300 and l = 3 of task 6 and the J-table check of #192 on a compact star; stars other than #6's five; a second root of c
(a star of more nodes); a bracket for a star whose window is below P_b (1 + 1e-12).
