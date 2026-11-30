# I485-mac: the M 48 layout of #350: the D = 4 background and the wide upper-strip counts at D = 6, 10

Machine: the coordinator's Mac (Apple M5), runner negative-mass-mac-i485-me. Issue: https://github.com/nmoinvaz/negative-mass/issues/485 (follow-up of #350, whose
`I350-mac` and #486's `I486-mac` are read-only here). Branch `wip/i485-m48-layout` of nmoinvaz/negative-mass (from main ac525bf). New files in
`notes/wormhole_next/`: `ghost_dd_m48.py` (rebuild of a background at another M, compared with a native state), `ghost_dd_m48_locate.py` (a byte copy of
#486's `ghost_dd_pairs.py`, branch `wip/i486-image-pairs` 604e504, for the Delves–Lyness location of the zeros of a box), `ghost_dd_m48_lib.sh` (queue helpers),
`ghost_dd_m48_dev*.sh` (development queues), later `ghost_dd_m48_run*.sh` (runs of record) and `ghost_dd_m48_table.py`. The crate `ghost_dd/`, `ghost_dd.py` and
`ghost_dd.sh` are #350's, unchanged. This file was written after the development runs of section 7 and before every run of record (section 8); a count of record is
read only after the planted control of the same box has passed.

## 1. The task and how its acceptance is read

#350's M 48 layout (CLD's own states: `lowDn_D4.0000_M48` at D = 4, `down_D6.0000` and `up_D10.0000` at D = 6 and 10, 48 tau points) differs from M 64 and M 32 in two places:

- **D = 4.** Its Delta is 3.445452661587 against 3.445452404078 (M 64) and 3.445452402241 (M 80): 2.6e-7 off, 141 times the M 64 – M 80 difference. The ell = 0 control
  mu_0 misses §1.3 by -3.3e-8 and every D = 4 zero sits 7e-8 to 2e-7 from M 64's. #350 did not regenerate the state.
- **D = 6, 10.** The wide U0 counts (Re -2.5 .. aL, Im omega/2 .. 3 omega/2) are 6, 5 (D = 6, l = 1, 2) and 3, 4 (D = 10) at M 48 against 4, 3 and 2, 3 at M 32 and M 64
  (which agree). The Deltas agree to 1e-12 (D = 6: M 48 = M 64 to the last digit; D = 10: none).

Acceptance (the issue's), each part read so that it can fail:

- **(a)** mu_0 at D = 4 on the rebuilt M 48 within **1e-9** of §1.3 (-0.365120237200696).
- **(b)** every D = 4 zero (the four of #350's table) on the rebuilt M 48 within **1e-9** of M 64's.
- **(c)** the wide counts on the rebuilt M 48 at kt = 60 equal M 32's and M 64's at D = 6, 10, **or the cause of the difference shown**.

"Rebuilt" is `modecount_common.setup(SRC, M=48)` of CLD (Fourier resample of a state at another M, `fit_nodes`, Newton in double-double to |F| < 1e-20), run here with
`modecount_common.DATA` redirected to this folder's `states/`: the new states are written here, CLD's data is not touched. Two routes per D (D = 4: from M 64 and from M 80;
D = 6, 10: from M 64 and from M 32). A rebuild that equals the native state (S1) means the native state is the M 48 solution of the discretized equations, so
nothing about the M 48 background was wrong in #350's sense, and (a), (b) then depend on what the discretization at M 48 gives, which is what the convergence in M (K1, K2) tests.

## 2. Method

- **Determinant, layouts, counts.** #350's (`ghost_dd.py`: the Rust crate's (q, y) test field in double-double on CLD's setup, `modecount_wind.count`, `--polish`, `--zero`);
  Delves–Lyness of a box by `ghost_dd_m48_locate.py` (#486's, with its checks P1–P8). A count is the winding of g = det x (product over the candidate horizon poles); a planted
  pair is the two zeros p and conj(p) + 2 i omega multiplied into g (`--plantu`, the count path of #350's D = 4 U0 control), +2 to the count; the odd sector has period 2 i omega
  and zeros come in images under lambda -> conj(lambda) + 2 i omega (ghost_dd.md §1).
- **Rebuild** (`ghost_dd_m48.py`): `setup` as above; then S1 against the native state.
- **Cost** at D = 6, kt 36: 7.1 s a determinant at M 48 (3 s at M 32, 21 s at M 64), 2 threads, load 6 to 8; a rebuild 55 s.

## 3. Environment

CLD pin 794247c8 (`hp/` extracted to `~/Source/negative-mass-i350-cld`, read-only here: no state is written in it); crate and CLD's `modecount_cx` built by `ghost_dd/build.sh --cld`
in `~/Source/negative-mass-i485/notes/wormhole_next/ghost_dd/build` (digests ghostdd c47fc62f274f, modecount_cx 70c0ca586386; the `-- env:` line of every log has them; the
digests differ from #350's builds because the checkout path differs; hpkernel 17887e8835b6 is #350's). Reproduction of #350's value: ln|det| of D = 6, l = 1, `down_D6.0000` at
(1.0, 0) = -380.420604406350 (#350's cache: -380.42060440635), `logs/dev_repro_D6_M48_l1.log`. multidouble =5.1.0, multishoot =4.1.0, Python 3.13.15 (CLD's `.venv`), Apple M5.
At most two processes at two threads, `nice -n 5` (effective 15 as the other runner's jobs). 2 h limit per job.

## 4. States, boxes, expected values

| D | native M 48 | route a | route b | M 32 / M 64 for the counts | box U0 (Re) | omega | aL |
|---|---|---|---|---|---|---|---|
| 4 | `lowDn_D4.0000_M48` | from `lowDn_D4.0000_M64` | from `lowDn_D4.0000_M80` | (M 64, M 80 zeros: #350) | | 1.823616922 | |
| 6 | `states/down_D6.0000` | from `states/m64_D6.0000` | from `modecount_state_D6.0000_M32` | M 32, `m64_D6.0000` | (-2.5, 0.30) | 2.087795428 | 0.30 |
| 10 | `hp/data/states/up_D10.0000` | from `modecount_state_D10.0000_M64` | from `modecount_state_D10.0000_M32` | M 32, M 64 | (-2.5, 0.2593) | 2.492260460 | 0.2593 |

Reference counts of the wide U0 box (#350, kt 36, ghost_dd.md §2.4): D = 6 l = 1: M 32 **4**, M 48 6, M 64 **4**; D = 6 l = 2: **3**, 5, **3**; D = 10 l = 1: **2**, 3, **2**; D = 10 l = 2: **3**, 4, **3**.
Line zeros (Im = omega), #350: D = 6 l = 1: -1.0023984723947, -1.9541094600971; l = 2: -2.0091659889236; D = 10 l = 1: -0.9997960374704, -1.9935644961723; l = 2: -1.9999913964834.
D = 4 values of the other layouts (#350's `counts/polish.jsonl`, M 48 at kt 36, M 64 at kt 60, M 80 at kt 36): mu_0 -0.3651202704690 (M 48), -0.3651202372007 (M 64), -0.3651202369891 (M 80);
the four zeros (l = 1 U0 pair -0.371265760050 + 1.414697757800 i; l = 1 B0 pair -2.398026579562 + 0.445420020347 i; l = 2 B0 pair -0.640689550604 + 0.863581773322 i;
l = 2 line -2.1159374776091 + i omega, omega = 1.823616922).

## 5. Declared checks and bars (fixed before the runs of record)

Nothing is relaxed after seeing data. A failed check is reported as a result. "Predicted" is the outcome I expect, written before the run; a wrong prediction is reported as wrong.

| id | check | pass if | predicted | where |
|---|---|---|---|---|
| S1 | rebuild equals the native M 48 | |F| <= 1e-20; same nodes; \|Delta - Delta_native\| <= 1e-14 Delta; max \|z - z_native\| <= 1e-14 max \|z\| (double-double difference) | PASS at D = 4, 6, 10, both routes (dev: D = 6 route a: 0.0 and 2.9e-24) | `ghost_dd_m48.py` |
| C1R | mu_0 at D = 4 on the rebuilt M 48 (route a) | within **1e-9** of §1.3 | **FAIL**, -3.3e-8 as the native state | `ghost_dd.py --qy --zero` |
| ZR | the four D = 4 zeros polished on the rebuilt M 48 from M 64's values, kt 36 | each within **1e-9** of M 64's | **FAIL**, 7e-8 .. 2e-7 | `--polish` |
| CR | the rebuilt M 48's mu_0 and four zeros equal the native M 48's | within **1e-10** | PASS | table |
| K1 | the M-dependence is geometric: rho_Q = \|Q(48) - Q(80)\| / \|Q(64) - Q(80)\| for Q = Delta, mu_0, the four zeros | every rho_Q in **[50, 500]** | PASS (#350's numbers give 141 (Delta), 158 (mu_0), 141, 150, 141 for the three zeros with an M 80 value: this bar was set after reading them, so K1 restates #350's data with the rebuilt M 48 in place of the native one; it is not blind) | table |
| K2 | blind law: the D = 4 background and mu_0 at M 32 (rebuilt from M 64) follow rho | \|Delta(32) - Delta(80)\| in [1e-5, 1e-4] and \|mu_0(32) - mu_0(80)\| in [1.5e-6, 1.5e-5] (= rho x the M 48 offsets, within a factor 3) | PASS if the M 32 state converges (setup may refuse it: reported) | table |
| W0 | the build reproduces #350 | ln\|det\| at one point equal to the stored value to 1e-10 | PASS (`dev_repro`) | `--det` |
| W1 | planted pair counted | at D = 6 and 10, l = 1, 2 on the rebuilt M 48, kt 36 and kt 60: the count with the two planted zeros p and conj(p) + 2 i omega is N + 2 (p = -1.30 + 1.50 i at D = 6, -1.30 + 1.80 i at D = 10); planted outside the box: N | PASS | `--count --boxes=U0 --plantu` |
| W2 | the rebuilt M 48 is #350's M 48 | the kt 36 count on the rebuilt M 48 (route a) equals #350's M 48 count: 6, 5 (D = 6), 3, 4 (D = 10) | PASS | `--count` |
| W3 | acceptance (c) | the kt 60 count on the rebuilt M 48 equals the reference count (4, 3 at D = 6; 2, 3 at D = 10) | **not known**: the hypothesis H_kt (the extra zeros are Taylor-order artifacts, as #486's D = 5 M 32 zero) predicts PASS; the kt constraint and the segment plan (section 7) show nothing special at M 48, so I put it at about one half | `--count --kt=60` |
| W4 | the reference counts do not depend on kt | M 32 at kt 60 equals its kt 36 count (4, 3; 2, 3) | PASS | `--count --kt=60` |
| L1 | the extra zeros located (D = 10 l = 1, then D = 6 l = 1) | Delves–Lyness at M 48 kt 36 (`ghost_dd_m48_locate.py`): its checks P1–P7 of #486 (planted control first); the zeros beyond the reference's, with their distance to the nearest candidate pole and to the box edge, reported | the located set equals M 32's zeros plus the extra ones | locate |
| E1 | each extra zero is isolated | a box of half-width 0.05 around it: N = 1 at kt 36 | PASS | locate |
| E2 | each extra zero depends on kt | the same box at kt 60 (and kt 48): N = 0 if H_kt | not known (as W3) | locate |

The count's own bars are CLD's (a step of arg g within the alias rule, verified edge points). An error bar here is the spread of one estimator over layouts, routes and Taylor orders, never a bound.

## 5a. Added after the first count of record (before every other count of record): the Taylor segment plan

The first count of record, `m48_D10_R48a_kt36_l1` (D = 10, l = 1, rebuilt M 48 from M 64, kt 36), gave N = 2, planted run 4 (W1 passes), where #350's native M 48 gave 3 (W2 **fails**: my prediction that
the rebuilt state reproduces #350's count was wrong). The rebuilt state equals the native one to 1e-21 (S1), and the new build reproduces #350's native determinant at (1.0, 0) (W0), but the determinants of
the two runs differ at all 105 shared points of the box by up to 2.46 in ln|det| and 3.07 rad in phase (real axis: up to 0.80 in ln|det|, equal phase). The pivots (pmin, pmax) differ too. What differs is the
Taylor segment plan that CLD's `setup` computes (`Solver.plan(zh, zl, 1e-32, 0.05)`), the same code for both: native steps per block [2 2 2 2 3 4 4 5 6], rebuilt [2 2 2 3 3 4 5 5 6], segment points moved by
up to 2.7e-3 (`logs/dev_plan_*`, `ghost_dd_m48_plan.py`, `ghost_dd_m48_dev6.sh`). Development results (before the predictions below):

- **PL1** re-planning the unperturbed state repeats its plan (moves 0.0).
- **PL2** a perturbation of the state's low parts by a relative 1e-30 N(0, 1) (three seeds) already changes the plan (D = 10 native: block 1 gets a third step); 1e-26: 4 to 5 of 9 blocks change step count; 1e-20: all 9, steps
  [4 3 3 4 4 6 8 9 11] against [2 2 2 2 3 4 4 5 6]. The plan follows the noise floor of the stored state (the criterion's tolerance, 1e-32, is at double-double's rounding level).
- **PL3** setting the native plan on the rebuilt state at kt 36 reproduces the native ln|det| and phase **to 0.0** at (0.2593, 0) and (-2.5, 1.7801860426916332); the rebuilt state's own plan differs by 0.80 and 2.46
  in ln|det| (phase -0.0279 against +0.2453 at the second point). At kt 60 the own plan and the swapped plan agree to 2.3e-13 in ln|det| at (0.2593, 0) (the second point: `dev_plan_swap_D10_kt60`).
- The kt-36 determinant of the test field is therefore a function of the plan, i.e. of the noise of the state, at O(1) in ln|det| and in phase; at kt 60 it is not (2e-13).

Hypothesis **H_plan**: the extra zeros of the native M 48 states in the wide U0 boxes at D = 6, 10 are artifacts of kt 36 with the plan of that state (as #486's D = 5 M 32 zero); at kt 60 every plan gives the
reference count. Declared predictions, written before the runs they refer to (the kt 60 count of the rebuilt D = 10, l = 1 box, queue A, was running but not read):

| id | check | pass if | predicted |
|---|---|---|---|
| W3a | the **native** D = 10 M 48 state (plan A) at kt 60, l = 1: wide U0 count | N = 2 (M 32's and M 64's) | PASS |
| W3b | the rebuilt D = 10 M 48 (route a, plan C) at kt 60, l = 1 | N = 2 | PASS |
| W5 | the kt 36 count of the route-b rebuild of D = 10 (plan D), l = 1 | no bar: reported (2 or 3) as a third sample of the plan's effect | not predicted |
| W3c | D = 6, l = 1: the native and the rebuilt state at kt 60 | N = 4 | PASS |
| W2' | D = 6, l = 1: the rebuilt state (route a) at kt 36 | no bar: reported (4 or 6 or other) | not predicted |
| PL3k | kt 60 swap, second point (-2.5, 1.78) | own = swap within 1e-9 in ln|det| | PASS |

If W3a fails (N = 3 at kt 60 with plan A), H_plan is wrong and the extra zero is a property of M 48's kt-60 determinant: the location (L1) and the series-order checks follow. The l = 2 boxes and the M 32 references
at kt 60 (W4) follow in queue D if time allows. The mutation of W3a/W3b is `--mutate=signL` (N = 3 at D = 6, M 32: section 6).

**First results of the 5a predictions** (before the D = 6 counts): D = 10, l = 1, wide U0: native M 48 (plan A) kt 36 **3** (#350), kt 60 **2** (W3a PASS); rebuilt route a (plan C) kt 36 **2** (W2 fails as said), kt 60
**2** (W3b PASS); rebuilt route b (plan D) kt 36 **2** (W5). Planted pairs counted +2 in every run (W1).

## 5b. Added before queue E: does the plan also explain #486's D = 5 M 32 extra zero?

#486 found, in the D = 5, l = 1 wide U0 box at M 32 and kt 36, one unpaired zero (-1.5484 + 1.9933 i) that is absent at kt 60 and at M 64 (N = 5 against 4); it asked whether #485's extra zeros are the same.
The test with this folder's tool: rebuild the D = 5 M 32 background from `m64_D5.0000` (a different plan from the `down_D5.0000`-derived M 32 state of #486, whose count was 5), count the wide U0 box at kt 36
with a planted pair, and compare.

| id | check | pass if | predicted |
|---|---|---|---|
| S1d5 | the rebuilt D = 5 M 32 equals #486's M 32 state | |Delta - Delta_ref| <= 1e-14 Delta (the two are resamples of different states: not required to be equal; reported) | reported (#486 found the D = 5 M 32 Delta 1.7e-7 off M 48 and M 64) |
| W6 | the planted pair counted | N + 2 | PASS |
| W7 | the plain count on the rebuilt D = 5 M 32 at kt 36 | N = 4 (the reference; #486's M 32 state gave 5) | PASS if the unpaired zero is a plan artifact; **not known** |

Mutation of W6/W7: planted outside (as section 6). The plants: p = -1.30 + 1.50 i and conj(p) + 2 i omega (omega 1.9503: Im 2.4005).

## 6. Mutations and their computed effects (development runs, section 7, before this file's runs of record)

| check | mutation | effect (dev) | log |
|---|---|---|---|
| S1 | `--mutate=zshift`: one component of the reference moved by 1e-10 max \|z\| | max \|z - z_ref\| 3.07e-10 against 3.1e-14: FAIL, exit 1 | `dev_rb_D6_from64_zshift` |
| S1 | `--mutate=dshift`: the reference's Delta moved by 1e-10 Delta | \|Delta - Delta_ref\| 3.01e-10 against 3.0e-14: FAIL, exit 1 | `dev_rb_D6_from64_dshift` |
| C1R | `--mutate=signT` (#350's) | the zero is lost, exit 1 (#350 README §6) | `mu0_D4_M64_signT` in I350 |
| CR | the rebuilt value compared with M 64's instead of the native M 48's | differs by 2e-7 .. 3e-8: FAIL (table `--mutate=cr_m64`) | table |
| K1 | M 80 reference moved by 1e-6 (`--mutate=refshift`, table) | rho_Q near 1 or 1e-1: FAIL | table |
| W0 | `--kt=35` at the same point | ln\|det\| -377.396704507513 against -380.420604406350 (difference 3.02; limit 1e-10): fires | `dev_repro_kt35` |
| W1 | planted pair outside the box (Re -3.0 < aLL = -2.5) | D = 6, l = 1, M 32: N = 4, unchanged (inside: 6 = 4 + 2): the +2 check fails | `dev_w1_D6_M32_l1_plant`, `dev_w1_D6_M32_l1`, `dev_w1_D6_M32_l1_plantout` |
| W2 | the M 32 state in place of the rebuilt M 48 (`--mutate=swap32` in the table: the stored M 32 count) | 4 against 6: FAIL | table |
| W3, W4 | `--mutate=signL` (the angular term with the wrong sign), D = 6, l = 1, M 32 | N = 3 against 4: fires. (**kt = 8 has no effect** on the count: 4 at kt 8 and at kt 36, `dev_cnt_D6_M32_U0wide_l1_kt8`; `--mutate=noL` has none either: 4, `dev_cnt_D6_M32_U0wide_l1_noL`: not used) | `dev_cnt_D6_M32_U0wide_l1_signL` |
| L1, E1, E2 | `ghost_dd_m48_locate.py --mutate=` noimage, wrongimage, shiftref, lineshift, coarse, fakepole | effects as #486 README §6 (the script is a byte copy); the box of E1 shifted by 0.1 has N = 0 | #486 `dev_mut_*`; E1 shifted: section 7 |

Controls that need no mutation: the planted pair is found to the bit by the locator; the line zeros of #350 are recovered by a box around each.

## 7. Development runs (before this file; logs in `logs/dev_*`)

- `dev_repro_D6_M48_l1`: the new build gives ln|det| -380.420604406350 at (1.0, 0) on `down_D6.0000`, l = 1, kt 36; #350's cache has -380.42060440635. 7.1 s.
- `dev_kt_D{6,10}_M{32,48,64}` (`ghost_dd_kt.py`, kt 36 and 60, lambda = -0.2 + 0.3 i): the constraint T q + y - c (p - m)/x of random unit-vector columns after each Taylor block. Block 1 (the centre,
  x 0.02 .. 0.05) is 1.4 .. 2.6 at kt 36 and 0.02 .. 0.05 at kt 60 at every M and D (not M 48-specific). Blocks 2 .. 9 at kt 36: 1e-4 .. 1e-3 at the outer blocks for all M; D = 6 block 2: 1.6e-8 (M 32),
  7.8e-6 (M 48), 3.2e-6 (M 64); D = 10 block 2: 1.2e-4, 1.8e-4, 7.7e-2; at kt 60 every block from the third is 1e-15 at all M and D; block 2 at kt 60: D = 6 2.8e-15, 9.9e-11, 1.7e-15; D = 10 1.2e-10, 1.8e-10, 4.1e-6.
  **No pattern that singles out M 48** (D = 10 M 64 is the worst in block 2). Taylor steps per block: D = 6: M 32 2 2 2 3 3 4 4 4 5, M 48 2 2 3 4 4 6 6 6 7, M 64 2 3 4 5 6 8 9 9 9;
  D = 10: M 32 2 2 2 2 2 3 3 4 4, M 48 2 2 2 2 3 4 4 5 6, M 64 2 2 3 3 4 6 6 7 8: the plan grows smoothly with M.
- `dev_rb_D6_from64`: the D = 6 M 48 rebuilt from `m64_D6.0000` (|F| 3e-8 at the start, Newton, 55 s): |F| 4.2e-30, same nodes, **|Delta - Delta_native| 0.0, max |z - z_native| 2.9e-24** (limit 3e-14). S1 passes; and the two mutations fail it (section 6).
- `dev_cnt_D6_M32_U0wide_l1_kt8`: the count at kt 8 is 4 (as at kt 36): kt 8 is no mutation of the count (a prediction of mine, that a short Taylor order would change it, failed).
- `dev_cnt_D6_M32_U0wide_l1_noL`, `_signL` (queue 3, M 32 kt 36): N = 4 (noL, no effect), N = 3 (signL: fires). A second prediction of mine failed (that noL would change the count).
- S1 and K2 (rebuilds of record, run 1, section 8) are read by `ghost_dd_m48_table.py`; `dev_w1_D6_M32_l1*` (queue 4, M 32 kt 36, D = 6, l = 1, planted pair -1.30 + 1.50 i and its image Im 2.675590856): planted inside N = 6, plain N = 4, planted outside the box N = 4 (W1's mutation fires). `dev_repro_kt35` (queue 5): ln|det| at (1.0, 0) at kt 35 is -377.3967 against -380.4206 at kt 36 (the determinant's modulus is not converged in kt at Re lambda = 1; the zeros are what the checks use).
- `dev_plan_sens_D10`, `dev_plan_swap_D10_kt36`, `dev_plan_swap_D10_kt60` (queue 6): section 5a.

## 8. Runs of record (queues; every log is in `logs/`, the checks are read by `ghost_dd_m48_table.py`, output `results/table_final_2026-11-30.txt`)

| queue | what | logs |
|---|---|---|
| run 1 (`ghost_dd_m48_run1.sh R1`) | S1: the M 48 backgrounds rebuilt by two routes at D = 4 (from M 64, from M 80), D = 6 and 10 (from M 64, from M 32); the D = 4 M 32 background from M 64 (K2) | `rb_*` |
| run 2 (`ghost_dd_m48_run2.sh A`, B stopped after its first job) | the rebuilt D = 10 / D = 6 M 48 (route a) at kt 60, l = 1 then l = 2 (planted run, then plain), the kt 36 count of the rebuilt D = 10, l = 1 | `m48_D10_R48a_kt36_l1*`, `m48_D10_R48a_kt60_l1*`, `m48_D6_R48a_kt60_l1_plant`, `loc_D10_R48a_l1_plant` (stopped, section 9) |
| run 3 (`ghost_dd_m48_run3.sh C`) | the D = 4 chain (mu_0, four zeros polished, mu_0 at M 32), the native D = 10 and D = 6 M 48 at kt 60 (l = 1), the route-b kt 36 count, the M 32 kt 60 references (l = 1), the rebuilt D = 6 M 48 at kt 36 | `mu0_D4_*`, `pol_D4_R48a_*`, `m48_D10_N48_kt60_l1*`, `m48_D10_R48b_kt36_l1*`, `m48_D*_M32_kt60_l1*`, `m48_D6_R48a_kt36_l1*`, `m48_D6_N48_kt60_l1*` |
| run 4 (`ghost_dd_m48_run4.sh E`) | the D = 5 M 32 background rebuilt from M 64, its wide U0 count at kt 36 (section 5b) | `rb_D5_M32_from64`, `m48_D5_R32_kt36_l1*` |
| run 5 (`ghost_dd_m48_run5.sh A2`) | queue A's rest: the plain D = 6, l = 1 kt 60 count, the rebuilt D = 10 and D = 6 at kt 60, l = 2 | `m48_D6_R48a_kt60_l1`, `m48_D10_R48a_kt60_l2*`, `m48_D6_R48a_kt60_l2*` |
| run 6 (`ghost_dd_m48_run6.sh D1`, D2) | the native D = 10 and D = 6 M 48 at kt 60, l = 2; the M 32 D = 10, l = 2 reference at kt 60 (D2's second job, the M 32 D = 6, l = 2 reference, was not run: its shell was stopped by PID) | `m48_D10_N48_kt60_l2*`, `m48_D6_N48_kt60_l2*`, `m48_D10_M32_kt60_l2*` |

Not run, as declared in section 5 and not replaced: L1, E1, E2 (the location of the extra zeros and the boxes around them: the counts and the plan swap made them moot for the cause, section 10), W4 for D = 6, l = 2, and kt 60 at M 64.

## 9. Incidents

1. Queue B (run 2) was stopped by PID after its first job (the kt 36 count `m48_D10_R48a_kt36_l1`) and while `loc_D10_R48a_l1_plant` was running, because the count made the location of the extra zeros on the rebuilt state moot (section 5a); its remaining jobs are in run 3 (queues C, D). The partial cache `counts/m48loc_D10_R48a_l1_raw.jsonl` and the log `loc_D10_R48a_l1_plant.log` stay (no exit line).
2. While checking the plans (`ghost_dd_m48_plan` was not yet written: an inline script) I sent SIGSTOP to the `gtimeout` wrapper of the locate job instead of its python, so for about 10 s three processes ran (the two queues and the check); SIGCONT sent. No other effect.
3. Queue A (run 2) was stopped by PID (its shell, not its job) during `m48_D6_R48a_kt60_l1_plant` so that queue E could run before its l = 2 jobs; the job finished as an orphan, so its log has no `== ... exit` line (the count line is there), and its plain run and the l = 2 jobs run in queue A2 (`ghost_dd_m48_run5.sh`). The waiter that would have started `ghost_dd_m48_run3.sh D` after queue A was killed by PID (obsolete: run 6 replaced it).
4. I tried `rm -f gr/*` on scratch preview thumbnails; the safety check refused and the command did not run. The rule is no `rm` at all (coordinator's reply): the previews are written into fresh directories in the scratchpad and nothing was deleted.
5. The machine load was 20 to 33 for part of the runs (other jobs): determinants took up to 3 times as long as in the development runs. No check uses a timing.
6. Predictions of mine that failed: kt 8 and `noL` change the count (section 6: they do not); the rebuilt state reproduces #350's M 48 counts (W2: it does not, section 5a). The table's mutations `cr_m64`, `refshift` and `kt35` were run after the D = 4 rows existed (their effect does not depend on the data, but it was not computed before the rows).

## 10. Final table and answer (`results/table_final_2026-11-30.txt`, `ghost_dd_m48_table.py`, exit 1: 55 rows, 47 PASS, 7 FAIL, 1 n/a)

The 7 FAIL rows: C1R and the four ZR (declared as predicted fails) and the two W2 (a prediction of mine that failed). Mutations: `table_mutate_cr_m64.txt`, `table_mutate_refshift.txt`, `table_mutate_kt35.txt` (section 6).

- **Acceptance (a), (b) at D = 4: not met.** The M 48 background rebuilt from M 64 and from M 80 equals CLD's native M 48 (3.2e-26 and 1.5e-26, Delta identical), so the state is the M 48 solution; mu_0 misses §1.3 by -3.33e-8 and the four zeros
  sit 7.2e-8 .. 1.84e-7 from M 64's, exactly as on the native state. The cause is the truncation in M: Delta, mu_0 and three zeros have |Q(48) - Q(80)| / |Q(64) - Q(80)| = 141, 158, 141, 150, 141 (K1), and the blind M 32 background follows (K2: 3.85e-5 and 5.45e-6 from M 80, declared ranges met).
- **Acceptance (c) at D = 6, 10: met, with the cause shown.** At kt 60 the native and the rebuilt M 48 states give M 32's and M 64's wide counts in all four boxes (4, 3 at D = 6; 2, 3 at D = 10), each with its planted pair counted +2; M 32 at kt 60 equals its kt 36 count (D = 10 l = 1, 2; D = 6 l = 1).
  The extra zeros of #350's M 48 counts (6, 5, 3, 4) come from kt 36 on that state's Taylor segment plan, which follows the state's last bits: the rebuilt state (equal to 1e-21) counts 4 and 2 at kt 36 (route b: 2); the native plan set on the rebuilt state reproduces #350's determinant to 0.0 (rebuilt own plan: 0.80 and 2.46 away in ln|det|); native and rebuilt determinants differ by up to 2.46 at kt 36 and 1.4e-12 at kt 60.
  The same rebuilt-state test removes #486's D = 5, l = 1 M 32 extra zero (N = 4 against 5 at kt 36).
- Not done: L1, E1, E2 (locating the extra zeros), M 64 and the D = 6, l = 2 M 32 reference at kt 60, other D, l >= 3. `plan_sensitivity.svg` (script `ghost_dd_m48_graph.py`).
