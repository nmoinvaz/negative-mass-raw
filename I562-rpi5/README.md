# I562-rpi5: #6's D at the two slowest l = 4 zeros of alpha_0 = 1.30, route 3 on planted needles and on the real roots

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores, 8 GB, shared with choptuik-large-d). Issue:
https://github.com/nmoinvaz/negative-mass/issues/562

Written 2026-12-16, before any run of record. Status words: *numerical evidence* throughout. Nothing here is proved or
certified. Code: branch `wip/i562-ell4-slow` of nmoinvaz/negative-mass, scripts `phase2/nonradial/ell4slow562_*`. #6's
`polar_solver.py` (through `compact_polar`), #551's route 3 and needle model, #556's `ellscale556_d6`/`_lib`, #560's
`ell2cand560_*` and #561's `miss561_d6` are imported unchanged. The `I556-rpi5` R1 results and the `I560-rpi5` star copy are
read, never written. The star is `I560-rpi5/needle/stars/snap/star_a1.3000.npz`, sha256
1d83afda0923fbc5efe9114abde8ffa848fb426073a4de8836a1677229dbba7d (the loader checks it).

A failed check is a result. No bar changes after data are seen; a change is an *Amendment* at the end with its date and the
old bar left visible. Cap: 4 h of compute from 2026-12-16 18:28 PST. At the cap I stop and report what exists.

## Question

#556's D1 found the two fastest l = 4 modes of alpha_0 = 1.30 (Re s 2.19e-5 and 1.81e-6) with route 3, and
`p3_registered` did not exit 1 there, so route 3 was not needed. The two slowest have Re s about 2.1e-8 and 1.5e-8, #556's
real-axis estimate, and their zeros lie a few widths from the real axis. Does #6's D with route 3 find them, and does the
registered secant fail there?

Time dependence is e^{s t}, s = i sigma + Re s. #554's pole p = sigma0 + i eta has Re s = -eta.

| id | sigma_T (#555) | eta_554 (#556 R1, middle ladder guess 1e-9) | sigma0_554 | R1 ok |
|---|---|---|---|---|
| 130l4n3 | 0.434445427 | -2.1399119547e-08 | 0.43444543344779507 | True |
| 130l4n4 | 0.561922638 | -1.4792660740e-08 | 0.5619226444804017 | True |

## What the codes share

All checks use #6's `polar_solver.py` through #502's `compact_polar_track502` (`T.new_problem`, `T.find_root`, `T.Logged`,
`T.run_variants`), #551's `needle_secant` and `Needle`, and #556's `cand` (the D1 driver, unchanged). The DP3 gate is mine
(`ell4slow562_d6.gate_dp3`), because #556's gate reads #556's DP2. The planted needles and the real roots therefore share
the secant. The real roots share D with #556's n1 and n2. #501's and #554's code are not imported (the script prints the
loaded module names). Nothing here is independent of #6's D; this task tests whether route 3 finds a root of it.

## Checks, bars, mutations

Every bar is fixed here. Exit status: 0 the check passes, 1 it fails (a mutated run must exit 1), 2 a crash, 3 a gate not
met. A mutated run that exits 1 only because nothing converged is vacuous, and the closing comment says so.

### DP3: planted needles, before any real root

`ell4slow562_plant.py --mode=plant`. #551's `Needle`: D = K u / sqrt(1 + |u|^2) + complex Gaussian noise, u = (z - p) / w,
K = `P3_K` = 5.1e-3, relative noise `P3_NOISE` = 3e-5 (absolute 1.5e-7). Zero p = Re s + i sigma_T.

| axis | values |
|---|---|
| modes | 130l4n3, 130l4n4 (sigma_T) |
| Re s of the plant | 1e-10, 1e-12 |
| width w | 5e-8, 4e-10, 1e-11 (#556's DP2 widths) |
| second point of route 3 (step) | 1e-10 (registered), 1e-11, 1e-12 (#556's D1 fallbacks) |
| start offset | 0.5, 1, 2, 5 w from p, in 8 directions (+Re, +Re+Im, +Im, -Re+Im, -Re, -Re-Im, -Im, +Re-Im) |
| noise seeds | 3 (5620 + k) |

3456 runs. A run succeeds when |z - p| <= max(1e-12, 1e-4 w) (#556's bar) and the last step |z_n - z_{n-1}| <= 1e-10.

| id | check | bar | `--mutate=` |
|---|---|---|---|
| PB1 | starts at 0.5 w in all 8 directions, step <= w | every such run succeeds | `p3_registered`, `step1e-7`, `noise` |
| PB2 | starts at +-Re, 0.5 to 5 w, step <= w | every such run succeeds | same |

DP3 exits 0 when PB1 and PB2 hold. The three mutations each must exit 1: `p3_registered` uses #551's `SECANT_REG` (second
point s0 (1 + 1e-6)); `step1e-7` puts route 3's second point 1e-7 away; `noise` multiplies the noise by 1e3. Reported, not
barred: the success fraction of every other cell (Im and diagonal starts at 1 to 5 w, step > w), the lowest Re of any
iterate (starts at -Re leave Re s > 0), and for the 1e-12 plant the share of recovered runs with Re s > 0 (the bar 1e-12 does
not resolve the sign of Re s = 1e-12; the closing comment says so).

Gate. The D1 and `p3_registered` and `ell` runs read `runs/DP3.json` and `runs/DP3_<mutation>.json` and exit 3 unless DP3
passes and all three mutations fail. If the gate is not met I report DP3 as the result, then run the real roots with
`I562_UNGATED=1` (every output says "gate WAIVED") and treat them as numerical evidence without a passing plant.

### D1: #6's D with route 3 at the real roots

`ell4slow562_d6.py --mode=cand --id=<id>` is #556's `cand` with only the gate replaced. rtol 1e-12, route 3 on. Starts S1 =
|eta_554| + i sigma_T, S2 = |eta_554| + i sigma0_554, S3 to S6 = |eta_554| + i (sigma0_554 + {-1e-8, -1e-9, +1e-9, +1e-8}).
If none of the six gives a root within the bars, the six are rerun with second points 1e-11, then 1e-12.

Root bars: |D| <= 1e-8, last step <= 1e-10, inside the box |Im s - sigma_T| <= 20 |eta_554| + 2e-8 and 0 < Re s <= 10
|eta_554|. Then DV: eight variants of #502, each passing the root bars, spread <= 1e-8. B_ETA: |Re s - |eta_554|| <=
max(0.02 |eta_554|, the DV range of Re s, #554's variant range). DF: floor of D from 21 points at step 1e-14. Classes: FOUND
(all pass), FOUND-UNRESOLVED (a root within the bars, DV or B_ETA or the P bar fails), NOT FOUND. A candidate that shows only
|D| above 1e-8 is FOUND-UNRESOLVED.

| id | check | bar | `--mutate=` |
|---|---|---|---|
| A1 | the issue: both roots FOUND, in the box | class FOUND at 130l4n3 and at 130l4n4 | `ell`: D of l = 3 at the l = 4 point; must give NOT FOUND (exit 1) at both modes |
| A2 | the issue: route 3 is needed | `--mutate=p3_registered` exits 1 on at least one mode (no root within the bars from S1 to S6) | itself (the control is the run) |

A2 passes when the registered secant fails on a real mode, as #556's did not at n1 and n2. If `p3_registered` finds both
(exit 0), the report says route 3 is not exercised. Six runs: two modes of D1, two of `p3_registered`, two of `ell`.

### DS: |D| along four axes from the pole (reported)

`ell4slow562_d6.py --mode=struct --id=<id>`. #561's profile: |D| at 16 offsets 1e-14 to 1e-5 along +-Re and +-Im from
|eta_554| + i sigma0_554, three repeats of D at the pole, the 21-point floor, and #561's fit D = K u / sqrt(1 + |u|^2). Bar: fit
rms <= 0.3 (`FIT_RMS`). Mutation `shuffle`: the stored D values permuted over the points, refit; must exit 1. A shuffle on a
profile whose own fit already fails is vacuous, and the closing comment says so. DS is not an acceptance criterion. It
reports the real needle's w, K, p offset and noise/K, to compare with the planted map. Its fit gives D2's starts.

### D2: only if D1 is NOT FOUND at a mode and that mode's DS fit passes

The same `cand` with eight starts at 0.5 fitted widths around the fitted zero (the 8 directions of DP3), same bars, same
classes, same fallbacks. Its control is the `ell` run of D1. It is run once per mode.

## Predictions (registered, not bars)

1. DP3: starts on +-Re converge at every offset for step <= w, and Im and diagonal starts fail at 2 w and 5 w, as #561's
   basin |y| < 1 predicts. After the first step the iteration is a secant, so some Im starts may still converge.
2. D1: route 3 finds both roots (A1 met).
3. D1 `p3_registered`: fails at both modes (A2 met), because the second point 4e-7 away lies on the plateau.
4. DS: the fitted w lies between 1e-11 and 5e-8 and the fitted zero lies within 1e-9 of sigma0_554 in Im s.
5. DF: floors near 1e-10, as at n1 and n2 (6.1e-11, 1.0e-10).

## Order, queue, cost

`scripts/jobs.txt` is the run list of record, run by `scripts/run_jobs.sh jobs.txt gate` (two detached workers under
`systemd-run --user`, nice 10, one BLAS thread, a load gate below 4). Order: DP3 and its three mutations, then D1, DS, the
mutated D1 runs, and the shuffles. D2 only by the rule above. D eval about 5 s; D1 took 10 to 12 min per mode at #556. One
run of each; no replicates. Nothing stops or kills a process for memory.

Disclosure of dev runs (before this README; not evidence): `ell4slow562_plant.py --smoke` (one cell: 130l4n3, Re s 1e-10, w
5e-8, step 1e-10, start 0.5 w, 8 directions, 3 seeds; 0.8 s; exit 0; I saw the exit status and the absence of a traceback,
no per-run number) and `ell4slow562_d6.py --mode=cand` before DP3 existed (exit 3 at the gate, as written). Nothing else ran.

Reading: the issue says #556's real-axis eta + i sigma0 start. I use #556's own `starts()` (S1 to S6 above), which build on
the same R1 numbers.

## Amendment 1 (2026-12-16 18:45 PST, after DP3, before any D1 or DS run)

DP3 ran first (`runs/DP3*.json`, `logs/DP3*.log`, 0.2 s each). Result: PB1 holds (0 of 768 barred runs fail), **PB2 fails: 32
of 768 barred runs fail**, so DP3 exits 1. All 32 are at w = 5e-8 with step 1e-12 (24 runs: 2 w and 5 w, +-Re) or 1e-11 (8
runs: 5 w, +-Re); each hit the 40-step cap with last step above 1e-10. At the registered step 1e-10 no barred run fails. The
three mutations each exit 1 (PB1 fails 660, 480 and 572 of 768), so they fire on the barred cells. Prediction 1 holds for the
registered step and fails for the fallback steps at the widest needle. The bar is unchanged and DP3 stays FAIL.

The gate then blocked every D1 and DS job (exit 3, or 99 for the DS jobs that required DP3 exit 0; their `.rc`, `.start` and
logs are in `runs/gated_exit3` and `logs/gated_exit3`, kept). By the rule written above, the real roots now run with
`I562_UNGATED=1` from `scripts/jobs_ungated.txt` (the same jobs; DS waits for DP3 whatever its exit). Every D1 output says
"gate WAIVED". Results are *numerical evidence* without a passing plant. A1 and A2 are read with that label, and the closing
comment says DP3 failed.

## Amendment 2 (after DS_130l4n3, before any refit run; DS_130l4n4 and the D1 mutations were still running)

DS_130l4n3 exits 1: the fit of #561's `needle_fit` has rms 0.683 against the bar 0.3, with w -> 3e-90 and |K| 2.0e-4. The
registered DS bar stays FAIL. The profile is not a failed needle. |D| is linear in the offset (slope 3.6e5, from DF) out to
1e-9, then rises to a plateau of 1.7e-2 at 1e-6 and 1e-5. K/|slope| is 4.7e-8. #561's fit starts its widths at 1e-12 to
1e-9, so none of its starts reaches 5e-8; I read the failure as the start grid. I saw the profile before writing this.

Refit (`ell4slow562_refit.py`, post hoc, reads the stored profile, no D evaluation): #561's fit with the start grid
extended to widths 1e-11 exp(6.9, 8.5, 9.2) = 1e-8, 5e-8, 1e-7, every start's end point printed. The bar is the same rms
0.3. The DS result of record stays the unextended one; the refit is a separate row.

| id | check | bar | `--mutate=` |
|---|---|---|---|
| RP | planted needles on DS's own points and floor, same code path: A (w 5e-8, K 1.7e-2) and B (w 4e-10, K 5.1e-3), centre 6e-10i from DS's centre, Gaussian noise at DS's floor | the wide grid recovers w and \|K\| to 10 % and the centre to 0.05 w, rms <= 0.3, for A and B | `narrow` (#561's grid) must fail at A |
| RF | the stored DS profile of each mode | fit rms <= 0.3 | `shuffle` must exit 1 |

A planted control that fails stops the refit (the real-profile row is then reported as not trusted). The planted values A
are read off the profile above; the closing comment says so. Jobs: `scripts/jobs_refit.txt`, run after the queue ends.

## Amendment 3 (2026-12-16, after the queue and the refit ended, 21:55 PST)

Correction: Amendment 1's header says 18:45 PST. The DP3 results were read at about 18:40. No run changed because of it.

Results are in `ell4slow562_output.txt` (the record script over `runs/`), with the planted-start map in
`ell4slow562_dp3_map.svg` (`ell4slow562_graph.py`; not viewed in a browser, the host has none). Verdicts against the
registered bars:

| id | verdict | numbers |
|---|---|---|
| DP3 | FAIL (PB1 met, PB2 not) | PB1 0/768, PB2 32/768 barred runs fail, all at steps 1e-11, 1e-12 on w 5e-8; the 3 mutations fire |
| D1 A1 | met, gate waived | both modes class FOUND, 6 of 6 starts in the box, DV spread 7.4e-14 / 1.2e-13 |
| D1 A2 | NOT met | `p3_registered` exits 0 at both modes (FOUND-CANDIDATE, 3 of 6 and 2 of 6 starts converge): route 3 is not exercised |
| D1 `ell` | n3 fires (6 of 6 starts fail), n4 timed out (exit 124) | n4 control not run to completion |
| DS | FAIL at both modes | rms 0.683 / 0.804, bar 0.3; `shuffle` exits 1 (vacuous: the unshuffled fit fails) |
| RP | FAIL | A and B not recovered at either mode; `narrow` exits 1 (vacuous: the wide grid also fails) |
| RF | not trusted | RP failed, so the real-profile fits are reported unmeasured; rms 0.683 / 0.797 |
| D2 | not run | D1 FOUND at both modes |

The RF jobs ran with the RP jobs in one list, before RP's verdict. Amendment 2 says a failed RP makes RF untrusted,
and that is how the closing comment reports it. A rough width, plateau/|slope| (median |D| at offsets >= 1e-6 over the
slope from DF; not a fit), is in the record output under "DS width from the plateau": 4.5e-8 and 3.9e-8.
