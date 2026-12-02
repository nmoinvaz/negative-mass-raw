# I512-rpi5: the growing l = 2 zero s1 of the compact phantom star below alpha_0 = 1.10, toward the dilute star of #5, and the l = 3 upper zero at alpha_0 = 1.30

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores, 8 GB, shared with choptuik-large-d; at most 2 processes of mine, nice 10, one thread each).
Issue: https://github.com/nmoinvaz/negative-mass/issues/512 (follows #505, #502).
Code: `phase2/nonradial/compact_polar_dilute512.py` on branch `wip/i512-dilute` (imports `compact_polar_onset505.py`, `compact_polar_track502_fine.py`, `compact_polar_track502.py`,
`compact_polar.py`, `compact_polar_zero366.py` unchanged). Read-only inputs: `I6-mac` (follow rows), `I505-rpi5/runs/down2_s1.json` (the 1.10 and 1.11 roots with their 8-variant records),
`I505-rpi5/runs/l3_hi.json`, `I5-rpi5` (the dilute star's boxes, as quoted in `phase2/nonradial/i5_boxes_output.txt`). Everything below is **numerical evidence** from #6's `polar_solver`
(the determinant D is shared with #6, #366, #502 and #505; nothing here is independent of it except the winding2 counts, which use the same D but not the secant).

Layout: `scripts/launch_I512.sh LIST` (flock'd queue worker, `lists/*.txt` job lines `name|command`), `logs/`, `done/*.rc`, `runs/` (track json of record), `dev/` (development runs, not of record),
`cache/` (winding2 caches), `stars512/` (own stars: `snap/`, `follow.jsonl`, `mid/` midpoint builds, `downB/` the route B build), `pilot/`, `diag/`.

## Declaration, part 1 (written before any run of the continuation, the boxes or the polish; stars were built and cost-read before it, the S checks below were met by that build)

### The task, as I read it

1. Build the stars below alpha_0 = 1.10 down to #5's dilute star (omega = 0.7603, alpha_c = 1.0095759485), or as far as the family builds.
2. Continue s1 from 1.10 with #505's `--predict` continuation (8 variants, F3-F8, continuity boxes) toward the dilute star. If Re s1 changes sign: a bracket and side boxes.
   If it does not: s1 followed to the dilute star, with its position there.
3. At the dilute star, #5's near-axis boxes at l = 2 (`n1_l2`, `n3_l2`), unmodified and on my own star, each with its `misplant`; report the agreement with #5's counts (no zero) or the disagreement.
4. The l = 3 upper zero at alpha_0 = 1.30 (Im s about 0.2587, unpolished in #505) polished to the F7 bar, or its failure reported.

### What is reused unchanged and what is new

Reused: the secant, window guard, bars, 8 variants, step rule, star limit and the planted-zero machinery of #505 (`O`), #502 (`F`, `T`) and `compact_polar.py` (`CP`): BAR_D 1e-8, BAR_STEP 1e-10, BAR_JUMP 0.05,
BAR_SPREAD 1e-8, BAR_PLANT 1e-9, BAR_W 1e-6; nominal step 0.01, halved to HMIN 0.0025 when a move exceeds 10 times the previous accepted move, doubled back; window |Re s| <= 0.2,
|Im s| <= min(0.5, 0.88 (1 - w)); star limit 7200 s; CB and SB boxes of `T.boxes`.

New in `compact_polar_dilute512.py` (each has a check below):

| new | what |
|---|---|
| route B stars | `build` walks the family down in alpha_c from the 1.10 star (`phantom_follow.solve_lapse`, step <= 0.01, halved on failure, R raised to `required_R` = r_s + 30/k) through 1.09 ... 1.01 and alpha_c = 1.0095759485. `compact_polar.py stars` (route A) goes only upward from its first target and its start at alpha_c < 1.0665 takes one negative step |
| exact end | the last target of a track is `--end` itself, not rounded to 4 digits; the star's snapshot is `star_a1.0096.npz`, its follow row lies in `stars512/mid/a1.0096/follow.jsonl` |
| midpoint stars | `ensure_star` (replacing #502's, which only builds upward) walks down from the nearest snapshot above, into `stars512/mid/a<alpha>/` |
| planted P9, P10 | planted zeros for the range 1.10 -> 1.0096 (below) |
| F10 | the end of a track that reaches its end is #5's dilute star |
| dilute boxes | `n1_l2` and `n3_l2` of #5 at the dilute star |
| needle polish | a polish for a zero whose D has a narrow zero on a plateau (the l = 3 upper zero), declared in part 2 after a diagnostic of D around it |

### Checks, bars, mutations

Each check can fail; the mutation named is kept runnable (`--mutate=`) and must fire exactly the checks named (effects in the development runs, part 2, written before any real track is read). Amended before any run: F1 does not name `mid_shift` or `round_end` (a shifted midpoint star does not change the planted sequence; a rounded end skips the declared-sequence line), and S4's mutation `end_shift` was added to the script.

| id | check | bar | `--mutate=` |
|---|---|---|---|
| S1 | own stars 1.10 ... 1.30 reproduce #6's `follow.jsonl` rows and `phantom_family.txt` rows (`stars`) | w 1e-6, alpha_c 1e-9 | `star_shift` |
| R | the matching wall of every route B star lies inside its grid: R >= r_s + 30/k | exact | `short_R` (solve at R = 40) |
| S2 | route B against route A at 1.09, 1.08, 1.07 | w 1e-6, N and M relative 1e-6 | `star_off` (route A's neighbouring star) |
| S3 | every route B star re-solved from scratch in the omega formulation `solve_star(w)` (shooting start, w >= 0.45); S3g where that start does not build (1.09, 1.08): the re-solve starts from the chain star, so it tests only that the star satisfies the omega-formulation BVP | alpha_c 1e-7, N and M relative 1e-6 | `omega_shift` (w + 1e-3) |
| S4 | the end star is #5's star: w = 0.7603, `solve_star(0.7603).alpha_c` equal to the constant 1.0095759485 | w 1e-6, alpha_c 1e-9, N and M 1e-6 | `end_shift` |
| T1' | the 1.10 root re-solved on my star equals #505's | 1e-11 | `start_offset` |
| F1 | planted P4 (1.30 -> 1.25, rejection (1.28, 1.27, ratio), bracket (1.275, 1.28) hi), P9, P10 recovered at every accepted star; the simulator equals the declared sequence | 1e-9, exact | `no_window` (the declared-sequence line of P9 and P10 is skipped, not failed, when `--end` is not 1.0095759485: `round_end` does not fire it) |
| F2 | planted bracket as simulated | exact | `sign_flip`, `bracket_shift` |
| F3 | window rule recomputed from the json at every accepted step | exact | `no_window` |
| F4 | the track reaches its end or stops after its tail past a bracket (a loss is a result) | | `secant_cap` |
| F5 | no star given up at the limit | | `timeout` |
| F6 | star identity at every star (alpha_c to 1e-9, w to 1e-6 against that star's own follow row) | | `star_shift`, `mid_shift`, `round_end` |
| F7 | 8 variants at every accepted real star: spread, root bars, liveness | spread 1e-8 | `variant_noop` |
| F8 | the window guard used at each attempt = min(0.5, 0.88 (1 - w)) from that star's w | 1e-12 | `wim_const` |
| F10 | the last accepted star of a track that reaches 1.0095759485 is #5's dilute star (alpha_0 exact, w to 1e-6) | 1e-6 | `round_end` |
| P8 | `--predict` starts nearer to the root than the previous root | start_err < move | `predict_sign` |
| B1 | continuity boxes (CB) pass: winding +1, planted difference +1 | 0.05 | `box_swap` |
| B2 | side boxes SBR/SBL at the two bracket stars if |Re s| >= 1e-5 (1 in R iff growing, 1 in L iff decaying) | 0.05 | `box_swap` |
| B3 | dilute star: each of `n1_l2`, `n3_l2` (unmodified #5 form and on `--star=a1.0096`) has rc 0 and planted difference 1 (+- 0.05); its `--mutate=misplant` run on the same cache has rc 1; N is read only if both hold | 0.05 | winding2 `misplant` |
| B4 | the counts agree with the tracked s1: a box that contains s1 at the dilute star counts >= 1, and a box that does not contains no root of s1 | exact | |
| L3 | the l = 3 upper-zero polish (part 2) | F7 bar | declared in part 2 |

Side boxes are run only if |Re s| >= 1e-5 at a bracketing star (an edge within about 1e-6 of a zero fails on resolution, #366, #502).

### Planted truth, first

P4 as in #505 (written there before its run): D times (s - p4(alpha)), p4 = 5e-4 - 0.02 (1.30 - alpha) + 0.11 i for alpha >= 1.28 and 1e-4 - 0.30 (1.28 - alpha) + 0.11 i below, started 2.8e-4 off p4(1.30).
Expected: accepted 1.30, 1.29, 1.28, 1.275, 1.27, 1.26, 1.25; the step 1.28 -> 1.27 rejected (ratio) and halved; bracket (1.275, 1.28); p recovered to 1e-9. It runs first, on this task's code
(my stars 1.30 ... 1.25), before any real reading; P4 also with `--predict`.

P9 and P10 (new, for the range below 1.10; expected sequences from `sim`, the simulator of #505's rules applied to p alone, written before the planted runs):

- P9: p = (1.4e-4 - 1e-3 (1.10 - a)) + i (0.14 + 0.3 (1.10 - a)) for a >= 1.03, slope 3.3 per unit alpha below. Run `--start-alpha=1.10 --end=1.0095759485 --ref0=2e-3 --predict`.
  `sim`: accepted 1.10, 1.09, 1.08, 1.07, 1.06, 1.05, 1.04, 1.03, 1.025, 1.02, 1.01, 1.0095759485; one rejection (1.03, 1.02, ratio); no bracket (Re p > 0 throughout).
  It tests the step rejection and halving below 1.10, the midpoint star 1.025 (built by `ensure_star`) and the exact end.
- P10: as P9 with Re p = 1.4e-4 - 4.2e-3 (1.10 - a), which crosses 0 at 1.06667. Run `--start-alpha=1.10 --end=1.0095759485 --ref0=2e-3 --refine`.
  `sim`: accepted 1.10, 1.09, 1.08, 1.07, 1.06, 1.05, 1.04, 1.03, then refinement 1.065, 1.0675; bracket (1.065, 1.0675), growing side hi. It tests the bracket and its bisection with the new target rule.

### Pilot (declared before it runs)

`track --start-alpha=1.10 --end=1.09 --predict --variants none` from #505's 1.10 and 1.11 roots (`down2_s1.json`): a cost reading and a root at one star, read for T1' (the 1.10 root re-solved on my star),
the step cost of the star and the move to 1.09. Its root is not interpreted otherwise and not used in the acceptance table; the real track repeats 1.09 with the 8 variants.
It runs after the planted P4, P4p, P9b, P10 runs and before part 2 is written; the plan with an ETA is posted after it.

### Process rules kept

At most 2 processes at nice 10; nothing is killed over memory; a star without a root after 2 h is given up and recorded; logs are never overwritten; no subagents; no personal data in issue posts.

## Declaration, part 2 (written after the development runs of the track, the build, the needle polish and the dilute check, before any real track, box or needle reading)

Development runs are in `dev/` and `logs/` (`devG_*`, `needle_*`, `fake_dil_*`); none is of record. `scripts/dev_effects.sh` prints, for each log, the number of PASS and FAIL lines and the ids of the failing checks;
the effects tables below are read from it. No real track, box or needle reading has been made. The only real reading so far is the pilot at 1.09 (cost, T1', the root; `pilot/`).

### Amendments to part 1 (all before any real reading)

1. **B3.** Part 1 says "planted difference 1". winding2 prints the expected number of planted zeros inside: 2 in the symmetric box `n1_l2` (the planted pair s0, conj s0) and 1 in the upper box `n3_l2`
   (`--y0=0.01`), as #5's output prints ("+2.0000 of 2", "+1.0000 of 1"). B3 uses those, bar 0.05. The misplant run must exit 1 with planted difference 0 and the same count (same cache).
2. **B4.** Stated exactly: a box that holds the tracked s1 at the dilute star counts at least 1. For a box that does not, nothing is forced (another zero may lie in it); its count is reported.
   A count of 0 in a box that holds s1 fails B4 and is reported as a disagreement with #5.
3. **B6 (new).** The two unchanged #5 commands (`dil5_*`) print #5's counts (0 and 0, `i5_boxes_output.txt`). Mutation `n5_off` expects #5's count + 1.
4. **F6 and `mid_shift`.** The first `mid_shift` run (`devG_m_mid_shift`) did not fire F6 (8 of 8 pass): the 1.025 snapshot built by `devG_P9b` already existed, so `ensure_star` returned before building.
   The mutation is rerun on a private star tree (`dev/mstree`, symlinks to every snapshot except 1.0250; jobs `mk_mstree`, `devG_m_mid_shift2`). Both logs are kept. F6 fires in the second.
5. **NP-fit (new).** `fit_sign` was inert against NP-scan in both needle controls (`needle_P_m_fit_sign`, `needle_cone_m_fit_sign`: 4 of 4 pass): the secant corrects a scan estimate that is wrong by up to
   1.5e-9 (planted real D) and 2e-10 (cone), under NP-scan's bar 1e-8, because the finest grid spacing is 1.6e-9. NP-fit tests the fit itself: in every round whose grid point s_k is at least 1e-11 from the secant
   root s, |zhat - s| <= 0.5 |s_k - s|, and at least one round qualifies. Ratios |zhat - s|/|s_k - s| in the controls before the check existed (read from `dev/needle_P.json`, `dev/needle_cone.json`
   and the two `fit_sign` json files): unmutated planted D 0.22, 0.062, 0.006, 0.038 (rounds 1-4), cone 0.031, 0.005, 0.000 (rounds 1-3); `fit_sign` 1.97 to 2.22 in every round of both.
   The bar 0.5 lies between the largest unmutated ratio (0.22) and the smallest mutated one (1.97). It is set from the controls only. Reruns with the check: `needle_cone2`, `needle_cone2_m_fit_sign`,
   `needle_P2`, `needle_P2_m_fit_sign`; the first logs are kept.
6. **`scan_off` observed.** `scan_off` (start 1e-5 off) was declared against NP-scan and L3-root. On the planted real D it fires NP-scan, L3-root, L3-plant and L3-box (the scan stops on the grid's edge and
   the secant stalls on the plateau); on the cone control it fires NP-scan only. Both are kept as observed.

### Failed controls and design errors in development (kept, not hidden)

1. P9 failed by design: its imaginary part (0.2283 at 1.0096) lay above the window 0.2109 (0.88 (1 - w)); F1 and F4 fired in `devG_P9_report`. Replaced by P9b (Im p = 0.14 + 0.3 (1.10 - a), Re p as in part 1,
   a break of slope at 1.03); P9b passes 10 of 10. The expected sequence comes from the `sim` subcommand.
2. P10 without `--predict` failed F1 (7 of 8, `devG_P10_report`). Rerun as P10p with `--predict --refine`: 9 of 9.
3. A Moebius (pole-zero) fit of the l = 3 needle failed (relative error about 1 on the diagnostic's samples) and was dropped; D is not holomorphic there (below).
4. S3 raised for w < 0.447 (the shooting start of `solve_star` does not build there); S3g added for 1.09 and 1.08 (declared in part 1). `short_R` was inert until the re-solve was made at R = 40 (part 1 says so).

### Development effects of each mutation (declared in part 1; observed)

Track (planted P4 / P4p / P9b / P10p, `--mutate=` as part 1):

| mutation | declared | observed | note |
|---|---|---|---|
| `star_shift` | F6 | F6 (`devG_m_star_shift_report`) | `stars`: S1 on all 28 rows |
| `no_window` | F1, F3 | F1, F2, F3 | F2 in addition |
| `timeout` | F5 | F1, F4, F5 | the starved star is not recovered |
| `secant_cap` | F4 | F1, F4 | |
| `sign_flip` | F2 | F2 | |
| `bracket_shift` | F2 | F2 | |
| `wim_const` | F8 | F8 | |
| `predict_sign` | P8 | P8 | |
| `round_end` | F6, F10 | F6, F10 | |
| `start_offset` | T1' | T1' | |
| `variant_noop` | F7 | F7 | |
| `mid_shift` | F6 | F6 (second run only) | first run inert, amendment 4 |

Build (`buildB`; S1-S4, R):

| mutation | declared | observed |
|---|---|---|
| `star_off` | S2 | S2 x 3 |
| `omega_shift` | S3 | S3 x 9, S3g |
| `short_R` | R | R x 10 |
| `end_shift` | S4 | S4 |

Needle (`needle`, planted real D and cone D):

| mutation | declared | observed, planted real D | observed, cone |
|---|---|---|---|
| `scan_off` | NP-scan, L3-root | NP-scan, L3-root, L3-plant, L3-box | NP-scan |
| `fit_sign` | NP-fit | NP-fit | NP-fit |
| `plant_shift` | L3-plant | L3-plant | L3-plant |
| `box_out` | L3-box | L3-box | not run |

Dilute checker (synthetic winding2 logs, `scripts/mk_fake_dilute.sh`; A all counts 0; B = A with the misplant of `dils_n1_l2` exiting 0; C = A with both `n1_l2` counts 1; D = A, run with a track whose s1 lies in `n1_l2`):

| control | expected | observed |
|---|---|---|
| A | 6 of 6 pass | 6 of 6 pass |
| A with `n5_off` | B6 fires (x 2) | B6 x 2 |
| B | B3 fires once | B3 |
| C | B6 fires (the `dil5_n1_l2` count differs from #5's) | B6 |
| C with `s1_in` | B6, B4 on the boxes forced to need a root | B6, B4 x 2 |
| D | B4 fires on the two `n1_l2` boxes | B4 x 2 |

Unmutated runs: P4 8 of 8, P4p 9 of 9, P9b 10 of 10, P10p 9 of 9, `start110` 6 of 6 (the 1.10 root re-solved on my star equals #505's to 6.3e-13), needle planted real D 5 of 5 (`needle_P2`), cone 5 of 5 (`needle_cone2`).

### Needle polish of the l = 3 upper zero (alpha_0 = 1.30)

Diagnostic first (`diag/l3_needle.py`, `diag/l3_needle.json`; a reading of D around #505's unpolished point z0 = 1.2033e-06 + 0.258708853i, no check): far from the zero (r >= 1e-5)
|D| is 7.8e-3 and its phase is theta + pi/2 (theta the angle about z0), D ~ i K delta/|delta|, not holomorphic. The winding of D is 0 on r = 1e-6 and +1 on r = 3e-6 about z0, so a zero lies
between 1e-6 and 3e-6 from z0. A saturating-cone fit K g/sqrt(|g|^2 + nu^2) puts it at z0 + (1.5e-7 + 2.45e-6 i), nu about 1e-6, relative residual 0.30. |D'| is about 3.8e3 near the zero,
so |D| <= 1e-8 needs |delta| <= 2.6e-12. The secant of #505 (second point s0 (1 + 1e-6), 2.6e-7 away) starts inside that structure and stalls on the plateau.

Method (`needle`): rounds of a (2m+1)^2 grid of spacing h about c (h0 = 4e-7, m = 3 in round 1, m = 2 later); the grid point of least |D| (if on the edge, recentre there, same h, up to 6 times);
a least-squares complex-linear model D = d0 + d1 (s - s_k) on the 3 x 3 block about it; c = s_k - d0/d1; h = h/4; 5 rounds. Then #366's secant (`secant_fine`, tol 1e-14) from c, then the 8 variants.

| id | check | bar | `--mutate=` |
|---|---|---|---|
| NP-scan | the secant moves the scan's estimate by at most BAR_SCAN, and the scan does not stop on the grid's edge | 1e-8 | `scan_off` |
| NP-fit | each round's model zero lands nearer the secant root than its grid point (amendment 5) | ratio 0.5 | `fit_sign` |
| L3-root | status converged, abs D <= 1e-8, last step <= 1e-10 | as #505 | `scan_off` |
| L3-plant | planted: the root equals the planted zero | 1e-9 | `plant_shift` (factor zero moved 1e-6, expectation not) |
| L3-box | planted: the root is within 1e-5 of the planted zero; real: Re in (-1e-3, 1e-3), Im in (0.005, 0.3) | | `box_out` (box moved 1e-3) |
| L3-variants | real run only: 8 variants, each meets the root bars, spread <= 1e-8, each changed its parameter | 1e-8 | `variant_noop` |

Planted controls, before the real run: (a) `needle --plant=1.2033e-06,0.258738853195`: D times (s - p)/(s - q), q = p + (-6e-7 + 8e-7 i), a zero beside a pole 1e-6 away, start p - (2e-7 + 2.2e-6 i);
holomorphic, so it tests the code path and the geometry (start 2.2e-6 away, pole 1e-6 from the zero), not the saturation. (b) `needle --cone --plant=...`: D replaced by the synthetic
i K g/sqrt(|g|^2 + nu^2), K = 7.8e-3, nu = 1e-6, no solver; non-holomorphic and saturating like the diagnostic. Real run:
`needle --start=1.203265971e-06,0.258708853195` (#505's last secant point). F7's bar for it: the 8 variants agree to 1e-8 and each meets the root bars; otherwise the failure is reported.
NP-fit on the real run can fail where the controls pass (the real D is only approximately a saturating cone); a failure is reported, the bar is not changed.

### Dilute-star boxes (B3, B4, B6)

`lists/real2.txt`: #5's `n1_l2` and `n3_l2` unchanged (`dil5_*`, `solve_star(0.7603)` as in #5) and on this task's star (`dils_*`, `--star=a1.0096`), each with its `--mutate=misplant` run on the same cache.
`dilute` reads the logs. B3 per box: rc 0, count within 0.05 of an integer, planted difference equal to the expected number (2 and 1); the misplant run rc 1, difference 0, the same count.
B6: the `dil5_*` counts equal #5's (0 and 0). B4 with `--track=runs/down_s1.json`: the s1 at the dilute star, from the accepted star with alpha_0 = 1.0095759485 (not a refinement star).
A count differing from #5's, or a count below 1 in a box holding s1, is reported as a disagreement, not fixed.

### Order of the real runs

1. Freeze the script in a new commit (no amend), push `wip/i512-dilute`; run from that tree only.
2. Lane 1: `real1.txt` (`down_s1` with its report). Lane 2: `real2.txt` (the eight dilute-box jobs, then `needle_l3`). A star with no root after 2 h is given up and recorded.
3. CB boxes at the accepted stars of the track (and SB boxes at a bracket if |Re s| >= 1e-5), then `boxcheck`, then `dilute --track`.

**Frozen:** the real runs below use `compact_polar_dilute512.py` at `c5d6ad1` on `wip/i512-dilute` (the worktree has no uncommitted change; the track code is unchanged since the dev runs at 0c7644a, only `needle`, `--cone` and `dilute` were added). Started 2026-12-01T15:12:41-08:00.

## Declaration, part 3 (written after the real track, the dilute boxes and the needle polish were read, before any continuity-box (CB) or loss-box log was read)

Real readings made before this part: `runs/down_s1.json` (s1 followed 1.10 -> 1.0575, lost at 1.055), the four dilute boxes of `lists/real2.txt` (all count 0), `runs/needle_l3.json`.
Not yet read: any `on_s1_*_CB` log, any `lb_*` log. This part is the only addition; nothing above is changed.

### Amendment 7: B1 has no failing mutation in the code; its control is synthetic logs

`box_swap` swaps only the SBR/SBL expectations (#505's `cmd_boxcheck`), so it cannot fire B1 on a track with no bracket, and none of the 15 CB boxes of this track is an SB box.
B1 is checked instead against synthetic winding2 logs, `scripts/mk_fake_cb.sh` (names from `lists/real3.txt`; the numbers are written in the script), run through the real `boxcheck`:

| root | content | expected | observed (`dev/fake_cb_<X>.out`) |
|---|---|---|---|
| `fake_cb_A` | all 15 count +1, difference +1, rc 0 | 15 of 15 pass | 15 of 15 pass |
| `fake_cb_B` | A, but 1.0925 counts 0, 1.0850 has difference 0, 1.0775 exits rc 1, 1.0700 has no log | 4 fail, 11 of 15 pass | 4 fail (winding, difference, rc, NOT RUN), 11 of 15 pass |
| `fake_cb_C` | all 15 count 0 (an empty continuity box), difference +1, rc 0 | 15 fail | 0 of 15 pass |

The real CB reading is `boxcheck --tracks=runs/down_s1.json` against `$R512`. Bars as in #505: count within 0.05 of 1, planted difference within 0.05 of 1, rc 0.

### Loss boxes (LB1, LB2, READING)

The track was lost at 1.055 (NONCONV at h = 0.0025; the secant ended at 6.0e-3 + 0.0926i). A secant failure does not say whether the zero is still there. The loss boxes count the zeros of D in one
wide upper box, the same box on three stars: the anchor 1.0575 (last accepted), the lost star 1.0550 and one further, 1.0525. Box: Re in [-5e-4, 1.5e-3], Im in [0.065, 0.125] (`--y0=0.065`);
planted zero at -1e-6 + 0.100i (inside, 0.01 above the extrapolated s1, which is about 1.7e-4 + 0.090i at 1.055: Im s1 steps 0.002965, 0.003214 at the last two steps, Re 1.8e-6).
Jobs: `python compact_polar_dilute512.py lbjobs --out=lists/real3b.txt`; each box has its `--mutate=misplant` run on the same cache. The box lies inside the window (Im <= 0.88 (1 - w) = 0.47).

| id | check | bar | `--mutate=` |
|---|---|---|---|
| LB1 | per box: rc 0, count within 0.05 of an integer, planted difference 1; the misplant run rc 1, difference 0, same count | 0.05 | none in the code; control `fake_lb_B` (the misplant of 1.0550 exits 0) |
| LB2 | the anchor box counts at least 1 (the tracked s1 at 1.0575 lies inside: Re 1.656e-4, Im 0.08622) | 1 | `anchor_off` (expects at least 2) |
| READING | counts at 1.0550 and 1.0525 against the anchor's: equal, fallen or risen. Not a pass/fail check | | |

Reading rules, before the counts are seen:
1. A count is the winding of D on the box edge (non-holomorphic D: it counts zeros with their signs, as in every box of this task). The anchor count N_A may exceed 1 if a second zero (s2 of #502) lies in the wider box; it is then reported, not a failure.
2. N(1.0550) = N_A: a zero count unchanged in the box. It does not locate s1 and does not show that the 1.055 loss is the secant's; it is consistent with it. N(1.0550) < N_A: a zero left the box or ended between 1.0575 and 1.055.
   N(1.0550) > N_A: a zero entered. A fall or a rise does not say through which edge.
3. No sub-box bisection is run in this task (cost); localizing a zero that remains is a recommended task.
4. A failed LB1 or LB2 is reported as it stands; the box is not moved or resized after the counts are seen.

Controls (`scripts/mk_fake_lb.sh`, run through the real `lossbox`):

| root | content | expected | observed (`dev/fake_lb_<X>*.out`) |
|---|---|---|---|
| `fake_lb_A` | counts 1, 1, 1; differences +1; misplants rc 1, difference 0 | 4 of 4 pass, READING equal x 2 | 4 of 4 pass, equal x 2 |
| `fake_lb_B` | counts 1, 0, 2; the misplant of 1.0550 exits 0 | LB1 fires once, READING 1.0525 risen | LB1 fires (1.0550), 3 of 4 pass, 1.0525 risen by 1 |
| `fake_lb_C` | counts 0, 0, 0 | LB2 fires | LB2 fires, 3 of 4 pass |
| `fake_lb_A` with `--mutate=anchor_off` | as A | LB2 fires | LB2 fires, 3 of 4 pass |

### Order of the remaining runs

Frozen: `3b289f9` on `wip/i512-dilute` adds `lbjobs` and `lossbox` to `c5d6ad1`; nothing else changes (`git diff c5d6ad1 3b289f9`). Lists: `real3.txt` (15 CB jobs) and `real3b.txt` (6 loss-box jobs) are run as two lanes, `real3_L1.txt` (loss boxes 1.0575 and 1.0525, then the CB jobs at 1.0975, 1.0925, 1.0900, 1.0850, 1.0825)
and `real3_L2.txt` (loss box 1.0550, then the other 10 CB jobs), one worker each (a plain job and its misplant run never run at once), nice 10. Then `boxcheck`, `lossbox`, `dilute --track=runs/down_s1.json` (B4 will report that the track does not reach the dilute star), and the output file.

### Amendment 8: two localization boxes on the lost star (supersedes rule 3 above)

Written 2026-12-01 after the logs `lb_a1.0575` and `lb_a1.0550` were read (both: count +1, planted difference +1; misplant rc 1, difference 0, count +1) and before `lb_a1.0525`, any CB log or any `ln*` log was read.
Rule 3 above ("no sub-box bisection in this task") is superseded for two nested boxes on 1.0550 only. Reason: a wide box that counts +1 at both stars does not say whether the zero is near the extrapolated s1, and a narrow box costs minutes.
Boxes (chosen from the extrapolation of the track, 1.7e-4 + 0.090i at 1.055, not from any count; ln2 inside ln1 inside the wide box; `--y0` upper boxes as the wide one):

| box | Re range | Im range | planted zero |
|---|---|---|---|
| `ln1_a1.0550` | [-3e-4, 7e-4] | [0.085, 0.095] | -1e-6 + 0.087i |
| `ln2_a1.0550` | [-1e-4, 5e-4] | [0.0885, 0.091] | -1e-6 + 0.089i |

Jobs: `python compact_polar_dilute512.py lbjobs --only=ln --out=lists/real3c.txt` (4 lines, each box with its misplant run). The code change (`LN_BOXES`, `lb_boxes`, `--only`, `--wide-only`) is committed before the jobs run; `lbjobs --only=lb_` reproduces `real3b.txt` exactly.
Checks: LB1 for each box, bars as above; no LB2. Reading rules, before the counts:
1. `ln1` = +1: the net +1 of the wide box lies in `ln1`. This is consistent with the zero being the continued s1; a winding count does not exclude a cancelling pair. `ln1` = 0: the net +1 lies in the wide box outside `ln1`, so s1 continued is not where the extrapolation puts it, or it left; reported.
2. Given `ln1` = +1: `ln2` = +1 localizes the zero to `ln2` (Re width 6e-4, Im width 2.5e-3); `ln2` = 0 puts it in `ln1` minus `ln2`.
3. No secant restart from a box is run in this task; that is a recommended task. The boxes are not moved after the counts are seen. A non-integer count or a failed planted difference is reported as it stands.

Controls: `scripts/mk_fake_lb.sh` now also writes `fake_lb_D` and `fake_lb_E`; `fake_lb_A`, `B`, `C` are rerun with `--wide-only` and must reproduce their earlier `.out` (regression of the edited code).

| root | content | expected |
|---|---|---|
| `fake_lb_D` | A plus `ln1` and `ln2` counts 1, 1, all misplants rc 1 | 6 of 6 pass, READING equal x 2 |
| `fake_lb_E` | A plus `ln1` count 1 whose misplant exits 0, `ln2` count 0 | LB1 fires once (`ln1_a1.0550`), 5 of 6 pass |
| `fake_lb_A`, `B`, `C` with `--wide-only` | as before | identical to `dev/fake_lb_{A,B,C}.out` apart from nothing |

Order: the ln jobs run as a third lane (`real3c.txt`) after lane L1 finishes, so at most two processes run at once.

Observed (`dev/fake_lb_D.out`, `dev/fake_lb_E.out`, `dev/fake_lb_{A,B,C}.regr.out`, `dev/fake_lb_A_anchor_off.regr.out`):
`fake_lb_D` 6 of 6 pass, READING equal x 2. `fake_lb_E` LB1 fires once, on `ln1_a1.0550` (its misplant exits 0), 5 of 6 pass. The third row of the table above was worded too strongly: the edited code prints the check names
as `lb_a<star>` and prints each box's ranges, so the text of `fake_lb_{A,B,C}.out` is not reproduced byte for byte. After removing those two changes (`sed`, in the command history of this session) the output is identical for A, B, C and A with `--mutate=anchor_off`:
same PASS and FAIL lines, same counts, same "4 of 4", "3 of 4", "3 of 4". The `.regr.out` files hold the normalized new output.

## Closing (2026-12-01)

Code: `compact_polar_dilute512.py` at `beded91` on `wip/i512-dilute` ran the loss boxes (`lb_*`), the localization boxes (`ln*_*`) and the CB boxes at the stars still queued; `c5d6ad1`
ran everything before. A later commit on the same branch adds only the graph script, the note, the output of record and the SVG; the script is unchanged by it.
All jobs of every list have a `done/<name>.rc` and a non-empty log; no log was overwritten (the two logs that changed after the previous raw push, `lb_a1.0525.log` and
`on_s1_a1.0800_CB.log`, gained their PLANTED line). Output of record: `phase2/nonradial/compact_polar_dilute512_output.txt`, from `scripts/make_output512.sh`.
Result: s1 growing at all 15 accepted stars 1.0975 ... 1.0575, lost at 1.055 (F4 fails); boxes +1 at 1.0575, 1.0550 and 1.0525 and in `ln1`, `ln2` at 1.0550; the dilute star's two boxes count 0
(B4 not evaluated); the l = 3 upper zero at 1.30 polished, 5 of 5.
