# I517-rpi5: restarting the growing l = 2 zero s1 of the compact phantom star at alpha_0 = 1.0550 and following it to the dilute star of #5

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores, 8 GB, shared with choptuik-large-d; at most 2 processes of mine, nice 10, one thread each).
Issue: https://github.com/nmoinvaz/negative-mass/issues/517 (follows #512, #505, #502).
Code: `phase2/nonradial/compact_polar_restart517.py` on branch `wip/i517-restart` (imports `compact_polar_dilute512.py`, `compact_polar_onset505.py`,
`compact_polar_track502_fine.py`, `compact_polar_track502.py`, `compact_polar.py`, `compact_polar_zero366.py` and runs `winding2.py` unchanged). Read-only inputs: `I512-rpi5`
(`runs/down_s1.json`, the stars `stars512/`, #5's dilute-star boxes `dil5_*`, `dils_*`). Everything below is **numerical evidence** from #6's `polar_solver` (the determinant D is shared
with #6, #366, #502, #505 and #512; the winding2 counts use the same D but not the secant).

Layout: `scripts/launch_I517.sh LIST` (flock'd queue worker, `lists/*.txt` job lines `name|command`), `scripts/env517.sh` (the environment of by-hand runs), `logs/`, `done/*.rc`, `runs/` (track json of record,
and the stored history of #512's s1), `dev/` (development runs, not of record), `cache/` (winding2 caches), `stars517/` (a copy of `I512-rpi5/stars512`: `snap/`, `follow.jsonl`, `mid/` midpoint builds).
`logs/superseded/` holds three report logs that crashed on a bug of the code (kept, with their rc files; reruns are `lists/dev_c.txt`).

## Declaration, part 1 (written before any real polish, track, box or count; nothing real has been read)

### The task, as I read it

#512 followed s1 (the growing l = 2 zero of D, Re s about 1.5e-4 to 1.7e-4) from alpha_0 = 1.10 down to 1.0575 and lost it at 1.0550 (NONCONV, the secant ended at 6.0e-3 + 0.0926i).
Its two nested boxes `ln1`, `ln2` at 1.0550 both counted +1 (Re [-1e-4, 5e-4], Im [0.0885, 0.0910] for `ln2`), so a zero of D was still there. #5's boxes at the dilute star
(alpha_c = 1.0095759485, omega = 0.7603) count 0, and s1 extrapolated to the dilute star lies inside #5's `n1_l2`. This task:

1. **Step 1.** Count a winding2 box around -8.7e-3 + 0.118i (the point where #512's failed secants end) at alpha_0 = 1.0550 and 1.0800, planted first, with a positive control box around s1 itself at 1.0800.
2. **Step 2.** Restart s1 at 1.0550: polish the zero in `ln2` and continue with `--predict` toward 1.0095759485 with a CB box at every star. A star with no root after 2 h is given up and recorded.
3. **Step 3.** End state: s1 at the dilute star (inside or outside `n1_l2`), or the star where it is lost, with a box count; then reconcile with #5's count of 0.

### What is reused unchanged and what is new

Reused (`O` = #505, `F` = #502 fine, `T` = #502, `D` = #512, `CP` = `compact_polar.py`): the secant (`secant_fine`, #366's, tol 1e-14), the star limit (SIGALRM, 7200 s), the window guard
(|Re s| <= 0.2, |Im s| <= min(0.5, 0.88 (1 - w))), the bars (BAR_D 1e-8, BAR_STEP 1e-10, BAR_JUMP 0.05, BAR_SPREAD 1e-8, BAR_PLANT 1e-9, BAR_W 1e-6, BAR_START 1e-11), the 8 variants, the ratio
rule (a move over 10 times the previous accepted move halves the step, down to HMIN 0.0025), the star builder (`ensure_star`, which walks down under a lock into `stars517/mid/`), the planted-zero
machinery, #5's boxes (`dil5_*`, `dils_*` from `I512-rpi5`) and winding2 (its `--plant` and `--mutate` controls).

New in `compact_polar_restart517.py` (each has a check below):

| new | what |
|---|---|
| anchor | the track starts at alpha_0 = 1.0575, #512's last accepted star, re-solved from its stored root (T1'); the 8 variants of that star are #512's and are not repeated |
| steps | first step 0.0025 (to 1.0550), then 0.005 (nodes 1.050, 1.045, ... 1.010, then the exact end 1.0095759485) |
| predictor | quadratic through the last three accepted roots; #512's was linear, with start errors of 3e-4 to 8e-4 at 1.055 against a secant basin of 1e-4 to 3e-4 (`I512-mac-review`) |
| scan and fit | before every secant: D on a (2m+1)^2 grid of spacing h about the guess (h 1e-4, m 2, then m 2), the grid point of least \|D\|; recentre on it (same h, at most 6 times) if it lies on the edge; a complex-linear least-squares model D = d0 + d1 (s - s_k) on the 3 x 3 block about it; c = s_k - d0/d1; h/4; 5 rounds. Then the unchanged secant from c. This is #512's needle polish with l = 2 settings |
| planted P11 | a planted restart (below) |
| restart control RS | the scan and the secant on real D from starts 1e-3 from #512's s1 |
| step-1 boxes | `A_a1.0550`, `A_a1.0800`, `PC_a1.0800` with their `misplant` and `reverse` controls |
| CB boxes | continuity boxes at every accepted star (`T.boxes`, as in #505 and #512), read by `boxcheck` against this folder |

The real anchor is re-solved by the secant only (no scan); the scan is run at every later star, and at every star of the planted track including its anchor.

### Checks, bars, mutations

Each check can fail; the mutation named is kept runnable (`--mutate=`). Part 2 (written after the development runs, before any real reading) gives each mutation's measured effect.

| id | check | bar | `--mutate=` |
|---|---|---|---|
| T1' | the 1.0575 root re-solved on my star equals #512's | 1e-11 | `start_offset` |
| F1 | planted P11 recovered at every accepted star; the simulator equals the declared sequence (below); rejections as simulated | 1e-9, exact | |
| F3 | window rule recomputed from the json at every accepted step | exact | `no_window` |
| F4 | the track reaches its end or stops after its tail past a bracket; a loss is a result, not a defect, and is reported | | `timeout` |
| F5 | no star given up at the limit | | `timeout` |
| F6 | star identity at every star (alpha_c to 1e-9, w to 1e-6 against that star's own follow row) | | `star_shift` |
| F7 | 8 variants at every accepted real star: spread, root bars, each variant changed its parameter | spread 1e-8 | `variant_noop` |
| F8 | the window guard used at each attempt = min(0.5, 0.88 (1 - w)) from that star's w | 1e-12 | `wim_const` |
| P8 | `--predict` starts nearer to the root than the previous root | start_err < move | `predict_sign` |
| NP-scan | the secant moves the scan's estimate by at most BAR_SCAN, and the scan does not stop on the grid's edge, at every scanned star | 1e-8 | `scan_stop` |
| NP-fit | in every round whose grid point is at least 1e-11 from the secant root, the model's zero lands at most 0.5 times as far from the root as the grid point; at least one round qualifies | ratio 0.5 | `fit_sign` |
| RS | the scan-and-fit and the secant from s1 + RC1 and s1 + RC2 (+-(2e-6 + 1e-3i), the coordinator's starts of `I512-mac-review`) at 1.0575 and 1.08 return to #512's s1 | 1e-8, Re s > 1e-4 | `ref_shift` (compares against s1 + 1e-6) |
| B1 | CB boxes (the star's root and the previous root): rc 0, winding within 0.05 of 1, planted difference within 0.05 of 1 | 0.05 | `cb_off` (expects 2) |
| S1 | step-1 box: rc 0, count within 0.05 of an integer, planted difference 1; its `misplant` run (same cache) rc 1, difference 0, same count; its `reverse` run rc 1, difference -1, count of the opposite sign | 0.05 | `plant_off` (expects difference 2) and winding2's `misplant`, `reverse` |
| S2 | positive control `PC_a1.0800` counts 1 (#512's s1 at 1.08 is inside) | exact | |

NP-scan and NP-fit are tracks' checks: they read the stars that carry a scan record. A track with no scanned star (the anchor-only development runs) fails both by construction ("0 scanned stars"); this is stated, not a defect.

Part 3 below (written before any real run) adds the checks of step 3.

### Planted truth, first

**P11 (planted restart).** D times (s - p(alpha)), with u = 1.0575 - alpha:
Re p = 1.8e-4 + 1.0e-3 u + 1e-2 u^2, Im p = 0.040 + 1.284 u + 20 u^2 + 317 u^3. The coefficients are rounded from the finite differences of #512's accepted s1 at its first four steps
(`scripts/p11_derivs.py`, `dev/p11_derivs.txt`: d Im/du 1.286, d2 Im/du2 39.9, d3 Im/du3 1835, with 40/2 = 20 and 1900/6 = 317 the coefficients), so the quadratic
predictor's start error on p is of the order of the real track's (an estimate by hand: about 3e-5 at step 0.0025 and 1.2e-4 at 0.005). p stays 0.046 below s1 and ends at Im 0.182, under the window 0.2109 of the dilute star; Re p > 0 throughout (no bracket).
Started at p(1.0575) + 2e-4 (1 + i), 2.8e-4 off, ref0 = |p(1.0575) - p(1.06)|. Command: `track --plant=P11 --end=1.0095759485`.
Declared sequence (from the simulator `sim`, pure arithmetic, written before any planted run): accepted 1.0575, 1.055, 1.05, 1.045, 1.04, 1.035, 1.03, 1.025, 1.02, 1.015, 1.01, 1.0095759485; no rejection; no bracket.
The planted run is of the whole code path (predictor, scan, secant, step rule, stars, window, exact end) with a known answer. It runs before any real track, and passes (F1, NP-scan, NP-fit, F3-F8) first.

**RS (restart control on real D, known answer).** The scan and the secant restarted from RC1 = s1 + (2e-6 + 1e-3 i) and RC2 = s1 - (2e-6 + 1e-3 i) at 1.0575 and at 1.08, where the secant alone
failed (`I512-mac-review`: ended at -8.80e-3 + 0.1183i, 1.0575, and -8.61e-3 + 0.1165i, 1.08, or at the window edge; the basin of the secant is 1e-4 to 3e-4). The pass criterion is the coordinator's RC1, RC2, RC3
with the scan: the root equal to #512's s1 within 1e-8 and Re s > 1e-4. If RS fails, the scan does not restore what the secant lost, and the real restart is not trusted until the cause is known.

**Step-1 boxes** (the same code, winding2, `--y0` upper boxes, `--star=<spec>`; boxes fixed now and not moved after any count is seen):

| box | star | Re s | Im s | planted zero | purpose |
|---|---|---|---|---|---|
| `A_a1.0550` | a1.0550 | [-1.2e-2, -6e-3] | [0.112, 0.124] | -1.05e-2 + 0.121i | the attractor of the failed secants, 1.0550 |
| `A_a1.0800` | a1.0800 | [-1.2e-2, -6e-3] | [0.112, 0.124] | -1.05e-2 + 0.121i | the same box, 1.08 |
| `PC_a1.0800` | a1.0800 | [-2.85e-3, 3.15e-3] | [0.0583, 0.0703] | -1.35e-3 + 0.0673i | positive control: the same size around #512's s1 at 1.08 (1.523e-4 + 0.064314i) |

Each box runs three times on one cache: plain (with `--plant`), `--mutate=misplant`, `--mutate=reverse`. The plant must be found (difference 1), a moved plant must not (difference 0, same count, rc 1) and
a reversed contour must flip the count (difference -1, rc 1). `PC` goes first: a count other than 1 there stops the step-1 reading. The branch cuts of the scalar phase factor lie on Re s = 0 at |Im s| > about 0.24 and
below -0.24, clear of all three boxes, though `PC` straddles Re s = 0.
Reading rules, before any count is seen: (1) a count is a signed winding; it does not exclude a cancelling pair; (2) `A` = 0 means no net zero in the box, so the attractor is not a zero of D in it;
`A` != 0 is a zero or zeros of D at -8.7e-3 + 0.118i, reported with the star; (3) a non-integer count or a failed planted difference is reported as it stands, and the box is not moved or resized.

### Process rules kept

At most 2 processes at nice 10, one thread each; nothing is killed over memory (a watcher only reports); a star without a root after 2 h is given up and recorded; logs are never overwritten; no subagents;
no personal data in issue posts; commits carry no trailer. Every number quoted in the issue and in the output of record is generated from the logs by a script.

## Declaration, part 2 (written after the development runs; before any step-1 count, any CB count, any sweep count and the track of record)

Development runs read real D at 1.0575 and 1.08 (RS) and at 1.0550 (`dev_s1055*`, below); none of them is of record, and no winding2 count of step 1 had been read when this part was written.

### What ran in development, and on which code

Development runs are in `dev/` (track files) and `logs/dev_*`; they are not of record. The track runner (`cmd_track`, `attempt`, the scan and the predictor) is the code of `02131ae`
unchanged through `e10afd0` (`git diff 02131ae e10afd0` touches only `fit_ratios`, `checks_track`, `cmd_restart`'s reader, `read_log`, `cmd_step1` and adds the sweep). The development
tracks ran at `02131ae` (anchor-only runs, before it was committed) and at `fb8adce`..`e10afd0` (P11); every `*_report.log` named below was rerun at `e10afd0` on the stored track file.
Three report logs from an earlier crash of the reader (a bug of the code, fixed) are kept in `logs/superseded/` as `*.bug1.*`.

### The NP-fit amendment (made after development data; the bar is unchanged)

`02131ae` judged NP-fit on every round of the scan: the model's zero must land at most 0.5 times as far from the secant root as the grid point. The first development run of RS
(`logs/dev_rs.log`, `logs/dev_rs_m_ref_shift.log`, kept) failed that check in round 1 at every start:

| alpha_0 | start | round-1 ratio |
|---|---|---|
| 1.0575 | RC1 | 18.0381 |
| 1.0575 | RC2 | 18.2953 |
| 1.08 | RC1 | 19.7395 |
| 1.08 | RC2 | 20.1909 |

Rounds 2 to 5 read 0.06 to 0.25. In round 1 (h = 1e-4) the 3 x 3 block is not linear enough for the model to beat its grid point; my reading is that the model's truncation error
is of the order sqrt(2) resid h, with resid the model's own residual per h, so a round can meet the bar 0.5 only when the grid point is at least 2 sqrt(2) = 2.83 resid h from the root.
`fb8adce` makes a round count only if (i) it is not on the grid's edge, (ii) the grid point is at least FIT_FLOOR = 1e-11 from the root, and (iii) the grid point is at least
FIT_RESID = 3.0 resid h from the root; at least one round must count. The bar 0.5 is unchanged. This was decided after seeing development data and is the only criterion changed after data;
the closing comment states it. Under it `dev_rs2` passes 12 of 12 and `dev_rs2_m_ref_shift` fires RS four times (table below); P11 has 53 counting rounds and 7 excluded.

### The planted predictor error, corrected

Part 1 says, by hand, 'about 3e-5 at step 0.0025 and 1.2e-4 at 0.005'. The development run of P11 measures (`dev/dev_P11.json`, key `start_err`):

| alpha_0 | start error of the quadratic predictor | move |
|---|---|---|
| 1.055 | 2.972e-05 | 3.340e-03 |
| 1.05 | 1.189e-04 | 7.549e-03 |
| 1.045 | 1.981e-04 | 8.905e-03 |
| 1.04 | 2.378e-04 | 1.050e-02 |
| 1.035 | 2.377e-04 | 1.233e-02 |
| 1.03 | 2.377e-04 | 1.440e-02 |
| 1.025 | 2.378e-04 | 1.671e-02 |
| 1.02 | 2.377e-04 | 1.925e-02 |
| 1.015 | 2.378e-04 | 2.204e-02 |
| 1.01 | 2.377e-04 | 2.506e-02 |
| 1.00958 | 7.600e-06 | 2.272e-03 |

The error reaches a constant 2.38e-4 at step 0.005, twice the by-hand 1.2e-4, and sits in the 1e-4 to 3e-4 range where the plain secant's basin ends (`I512-mac-review`). The scan is what
makes a restart from there converge; P8 compares each start error with the move (bar: start error < move), and the worst ratio is the one the log prints.

### Measured effect of every mutation on a development run

Generated by `scripts/dev_effects.sh` (PASS and FAIL lines of each log; an id with `xN` failed N times):

| log | PASS | FAIL | failing checks |
|---|---|---|---|
| `dev_P11_edit_f3_report` | 9 | 3 | NP-fit NP-scan F3 |
| `dev_P11_m_fit_sign_report` | 8 | 2 | NP-fit NP-scan |
| `dev_P11_m_predict_sign_report` | 8 | 2 | P8 NP-scan |
| `dev_P11_m_scan_stop_report` | 9 | 1 | NP-scan |
| `dev_P11_report` | 12 | 0 | - |
| `dev_anchor_m_star_shift_report` | 3 | 5 | T1' F6 NP-fit NP-scan F4 |
| `dev_anchor_m_start_offset_report` | 5 | 3 | T1' NP-fit NP-scan |
| `dev_anchor_m_timeout_report` | 4 | 4 | F5 NP-fit NP-scan F4 |
| `dev_anchor_m_wim_const_report` | 5 | 3 | F8 NP-fit NP-scan |
| `dev_anchor_report` | 6 | 2 | NP-fit NP-scan |
| `dev_rs` | 8 | 4 | NP-fitx4 |
| `dev_rs2` | 12 | 0 | - |
| `dev_rs2_m_ref_shift` | 8 | 4 | RSx4 |
| `dev_rs_m_ref_shift` | 4 | 8 | RSx4 NP-fitx4 |
| `dev_s1055_m_variant_noop_report` | 9 | 1 | F7 |
| `dev_s1055_report` | 10 | 0 | - |

Reading the table: `fit_sign` fires NP-fit and NP-scan; `scan_stop` NP-scan; `predict_sign` P8 and NP-scan; `star_shift` T1', F6 and F4; `timeout` F4 and F5; `start_offset` T1'; `wim_const` F8;
`ref_shift` RS (four of four). Every anchor-only track also fails NP-fit and NP-scan: it has no scanned star, so those two checks have nothing to read (by construction, see part 1).
`variant_noop` (F7): P11 has no variants, so two development runs on the real star 1.0550 (`dev_s1055`, unmutated; `dev_s1055_m_variant_noop`) measure it: the unmutated report passes 10 of 10,
the mutated one fails F7 only. These two runs read D at the real 1.0550 star: they found a root there before the step-1 counts and before the polish of record (not of record, `dev/dev_s1055.json`;
the track of record has its own log and is not copied from them). `no_window` (F3) is inert on P11 and on any track here: a step is rejected by the ratio rule only when its move exceeds 10
times the previous move, and that needs a move above 0.03 after moves under 0.003, which BAR_JUMP (0.05) and the predictor leave no room for in this chain (largest ratio 2.3 on P11). So F3's
control is the edited track: `scripts/mk_edit_f3.py` writes a copy of the P11 track whose star 1.04 has Im s raised by 0.2, and `dev_P11_edit_f3_report` fails F3 (with NP-scan and NP-fit). `no_window` stays runnable
and is expected to change nothing on this task's tracks; it is not claimed as a control.

### B1 on synthetic continuity-box logs

`mk_fake_cb.py` writes winding2-format logs for the 11 CB boxes of the planted track (A: all count +1; B: one count 0, one planted difference 0, one rc 1, one log missing; C: all count 0); `boxcheck` reads them:

| case | `boxcheck` last line | expected |
|---|---|---|
| A | 11 of 11 box checks pass | all pass |
| B | 7 of 11 box checks pass | 4 fail |
| C | 0 of 11 box checks pass | all fail |
| A, `--mutate=cb_off` | 0 of 11 box checks pass | all fail |

The effects of the step-1 and sweep checkers on synthetic logs are in part 3. B1 has not been read on a real winding2 run yet.

## Declaration, part 3: step 3 (written before any real run; nothing real has been read)

**End state.** The last accepted star of the real track (`down_s1.json`): either the dilute star (alpha_c = 1.0095759485) with s1 there, or the star where s1 is lost (the star given up at the 2 h limit,
the star past which the tail of 3 finds no root, or a star at which the window or a bar fails), with s1 at the last accepted star before it. Each accepted star carries its CB box (B1).

**#5's boxes (reader `dilute --root=I512-rpi5 --track=down_s1.json`, #512's `cmd_dilute` unchanged).** #5's `n1_l2` (Re 1e-4 .. 0.1, |Im| <= 0.23, symmetric, planted 2, count 0) and `n3_l2`
(Re -1e-3 .. 1e-4, Im 0.01 .. 0.23, upper box, planted 1, count 0) are read from #512's logs `dil5_*` (#5's own star) and `dils_*` (the chain star a1.0096); no box is rerun: the track ends on the chain star a1.0096 that
#512's `dils_*` logs use, and `dil5_*` use #5's own weak-field star. Its checks are B3 (each box's planted count and misplant), B6 (#5's printed count reproduced) and B4 (the tracked s1 at the dilute star lies in a box that counted >= 1: if s1 is inside
`n1_l2` or `n3_l2`, a count of 0 there FAILS B4). A failed B4 is the disagreement with #5 and is reported as it stands; no box is moved or resized. Mutations: `s1_in`, `n5_off`.

**The sweep (reader `sweep --track=down_s1.json`, jobs by `sweepjobs`).** Run only if (a) s1 is lost before the dilute star, or (b) s1 reaches the dilute star and B4 FAILS. It is run on the last accepted star.
Region Re -1e-2 .. 0.1, Im 0.01 .. 0.23, as 12 upper-box tiles with column edges (-1e-2, -1e-3, 1e-4, 1e-2, 0.1) and row edges (0.01, 0.06, 0.12, 0.23), the union box `ALL`, and a positive control `PC`
(Re +-3e-3, Im +-6e-3 around the tracked root, planted at s1 + (-1.5e-3, +3e-3)). The edges -1e-3 and 1e-4 are those of #5's `n3_l2` and `n1_l2`. Every box runs three times on one cache (plain with `--plant`,
`--mutate=misplant`, `--mutate=reverse`). Fixed now, never moved after a count is seen. The planted zero of a tile sits at (x0 + 0.37 w, y0 + 0.41 h).

| id | check | bar | `--mutate=` |
|---|---|---|---|
| SW1 | every box: rc 0, count within 0.05 of an integer, planted difference 1; misplant rc 1, difference 0, same count; reverse rc 1, difference -1, opposite count | 0.05 | |
| SW2 | the 12 tile counts add up to the count of `ALL` (the shared edges cancel) | exact | `sum_off` (expects the sum + 1) |
| SW3 | `PC` counts at least 1 (the tracked root is inside) | exact | `pc_off` (expects at least 2) |
| SW4 | the tile that holds the tracked root counts at least 1 (skipped if the root lies outside the region) | exact | `tile_off` (expects at least 2) |

Measured effect of each (development run on synthetic logs `dev/fake_sw_{A..E}`, made by `scripts/mk_fake_sweep.py`; no D is evaluated): A passes 17 of 17; B (ALL 0 against a tile sum 1) fires SW2; C (PC 0)
fires SW3; D (the root's tile 0) fires SW4; E (the misplant run of a tile exits 0) fires SW1; the mutations `sum_off`, `pc_off` and `tile_off` on A fire SW2, SW3 and SW4. The same kind of control for step 1:
`dev/fake_s1_{A,B,D,E,F}` (`scripts/mk_fake_step1.sh`): A passes 4 of 4; B (the misplant run of PC exits 0) fires S1; E (PC counts 0) fires S2; F (the reverse run of `A_a1.0550` keeps the sign) fires S1;
D (both `A` boxes count 1) passes all four and READING reports a zero; `plant_off` on A fires S1 in all three boxes.

**Reading rules for the end state** (no thresholds beyond the checks above; every statement carries its status word):
1. A winding is a signed count of zeros inside; it does not exclude a cancelling pair. A count of 0 in a box is not an exclusion of a zero.
2. s1 inside a box of #5 with count 0, B4 failed: the disagreement stays, in the report, with the sweep's tile counts and `ALL`. If the tile that holds s1 counts >= 1 while `n1_l2` counts 0, the tile
   and `n1_l2` disagree, which is reported as it stands and not resolved here; if the tile counts 0 as well, the zero is not found by winding at the dilute star (SW4 fails).
3. s1 lost at star X: the sweep at the last accepted star says in which tile the net zeros of the region are (compare the tile that holds the tracked root, and the extrapolated root of the quadratic predictor).
4. s1 at the dilute star outside both boxes of #5: no sweep; the position of s1 against the boxes is reported (outside by Re < -1e-3, Re > 0.1, or Im outside 0.01 .. 0.23), and #5's count of 0 is not in conflict.
5. Time: a star with no root after 2 h is given up and recorded; the sweep is not given a limit but every box log is kept.

## Results and deviations (written after the runs; the numbers are in `phase2/nonradial/compact_polar_restart517.md` and its output of record, not repeated here)

- The track report reads 16 of 19. The declared checks that fail are F4 (the track ends at 1.0175), F5 (1.0125 given up at 7200 s) and NP-scan (the scan stopped on its grid edge at four stars). No bar, step or limit was changed after reading them.
- Part 3's sweep condition (a) holds (s1 is not followed to the dilute star), so the sweep ran at the last accepted star, 1.0175. SW4 is skipped there because the tracked root lies outside the region; `tile_off` is therefore inert on the real logs, and its control is the synthetic `dev/fake_sw_*` set.
- Added after the track was read, not declared in advance: `scripts/diag_threshold.py` (reads `runs/down_s1.json`, evaluates no D; its readings are a hypothesis for the 1.0125 timeout, not a measurement) and `dev/graph517_check.svg` (the graph script's output at the time of the output of record).
- The closing comment is generated by `scripts/post_close.py` into `logs/close_post.md`; `logs/posts.txt` records the posts.
