# I505-rpi5: where the compact star's growing l = 2 zero s1 begins (alpha_0 below 1.25 and above 1.30), and the l = 3 near-axis count at alpha_0 = 1.30

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores, 8 GB, shared with choptuik-large-d; at most 2 processes of mine, nice 10, one thread each).
Issue: https://github.com/nmoinvaz/negative-mass/issues/505 (follows #502, merged at main 63451e2).
Code: `phase2/nonradial/compact_polar_onset505.py` on branch `wip/i505-onset` (imports `compact_polar_track502_fine.py`, `compact_polar_track502.py`,
`compact_polar.py`, `compact_polar_zero366.py` unchanged). Read-only inputs: `I6-mac` (follow rows), `I502-rpi5/runs/fine_s1.json` (the 1.25 and 1.30 roots and their 8-variant
records). Everything below is **numerical evidence** from #6's `polar_solver` (the determinant D is shared with #6, #366 and #502; nothing here is independent of it except the winding2 counts, which
use the same D but not the secant).

Layout: `scripts/launch_I505.sh LIST` (flock'd queue worker, `lists/*.txt` job lines `name|command`), `logs/`, `done/*.rc`, `runs/` (track json of record), `dev/` (development runs, not of record),
`cache/` (winding2 caches), `stars505/` (own stars: `snap/`, `follow.jsonl`, `mid/` midpoint builds), `pilot/`, `diag/`.

## Declaration, part 1 (written before any run of this task; only reading of #502's files and the code has happened)

### The task, as I read it

1. Continue s1 with #502's fine continuation (window rule, boxes) from 1.25 down to 1.10 and from 1.30 upward as far as the family reaches, with F3-F7 at every star.
2. A bracket of Re s = 0 with winding2 counts on both sides if |Re s| >= 1e-5 at the bracketing stars, or the stated absence of a bracket over the range.
3. The l = 3 near-axis box at alpha_0 = 1.30 with a passing plant and a firing `misplant`.

### What is reused unchanged and what is new

Reused: #366's secant (start s_prev and s_prev(1 + 1e-6), at most 40 evaluations, tolerance 1e-14), the bars BAR_D 1e-8 (|D| at the root), BAR_STEP 1e-10 (last step), BAR_JUMP 0.05, BAR_SPREAD 1e-8
(max |s_variant - s_base| over the 8 variants), BAR_PLANT 1e-9, BAR_W 1e-6 (star w against follow row) with alpha_c to 1e-9; the 8 variants (#6's five plus the Zerilli start moved 2, 4, 8 times
farther out); the class (growing / decaying / undetermined from the sign of Re s under all 8); the window rule (a step whose root moves more than RATIO = 10 times the previous accepted move, or
FIRST_REF .. REF_FLOOR as in #502, is halved down to HMIN = 0.0025; at HMIN it is accepted); the star limit 7200 s (a star without a root is given up and recorded); nominal step 0.01, halving, doubling
back after an accepted step up to the nominal step.

New in `compact_polar_onset505.py` (each has a check below):

| new | what |
|---|---|
| direction | the track runs down (to 1.10) or up (from 1.30), the target is a multiple of 0.01 or a halved step from the previous star |
| first reference move | the last accepted move of #502's track at the start star (down: 8.7e-4 from 1.26 to 1.25; up: 6.85e-4 from 1.29 to 1.30), recorded in the json as `ref0`; the planted P4 run uses #502's FIRST_REF 2e-3 |
| window guard per star | |Re s| > 0.2 or |Im s| > WIN_IM(w) aborts the secant, with WIN_IM(w) = min(0.5, 0.88 (1 - w)), because the branch points of k = sqrt(1 + (s -+ i w)^2) lie at Im s = +-(1 - w) (0.567 at 1.30, 0.415 at 2.1, 0.2 at 3.1) |
| bracket | taken on the accepted stars sorted by alpha_0: the adjacent pair whose class changes growing <-> decaying; reported as (alpha_lo, alpha_hi) with the growing side named |
| bracket refinement | a bracket of width 0.01 is bisected (stars built on demand) until the width is <= 0.0025, each bisection star with the 8 variants |
| start | the 1.25 root and the 1.30 root of #502's `runs/fine_s1.json`, re-solved on my own stars and compared with #502's (check T1') |

### Checks, bars, mutations

Each check can fail; the mutation named is kept runnable (`--mutate=`) and must fire exactly the checks named (effects in the dev runs, part 2 below, written before any real track is read).

| id | check | bar | `--mutate=` |
|---|---|---|---|
| S1 | own stars reproduce #6's `follow.jsonl` rows at 1.10, 1.15, 1.20, 1.25, 1.30, and `phase2/radial/phantom_family.txt` at 1.4, 1.5 ... (each node that has a row) | w to 1e-6, alpha_c to 1e-9 | `star_shift` (compare with the neighbouring row) |
| T1' | the start root re-solved on my star equals #502's accepted root (1.25 and 1.30) | 1e-11 | `star_shift` (the neighbouring star solves it), `start_offset` |
| F1 | P4 planted zero through the new code: accepted alphas [1.30, 1.29, 1.28, 1.275, 1.27, 1.26, 1.25], one rejected step (1.28, 1.27, ratio), p recovered at every accepted star | 1e-9 | `no_window` |
| F2 | P4 bracket (1.275, 1.28) with the crossing 1.279667 inside, growing side 1.28 | exact | `sign_flip`, `bracket_shift` |
| F3 | window rule recomputed from the json at every accepted step of every track (with `ref0`) | exact | `no_window` |
| F4 | the track reaches its end (a loss is a result, not a failure to hide) | | `secant_cap` |
| F5 | no star given up at the limit | | `timeout` (limit 1 s) |
| F6 | star identity at every star (alpha_c to 1e-9, w to 1e-6 against that star's own follow row) | | `star_shift` |
| F7 | 8 variants at every accepted star: spread, each variant's root bars, liveness of each variant | spread 1e-8 | `variant_noop` |
| F8 | the window guard used at each star equals min(0.5, 0.88 (1 - w)) recomputed from that star's w | 1e-12 | `wim_const` |
| F9 | a plant that sits outside the per-star window is not accepted (P7: p = 0.02 + 0.45 i at alpha_0 = 2.00, where WIN_IM = 0.378, the old 0.5 would accept it) | | `wim_const` |
| B1 | continuity boxes (CB) pass: winding +1 and planted difference +1 (0.05) at the stars boxed | 0.05 | `box_swap` |
| B2 | side boxes SBR/SBL at the two bracket stars if |Re s| >= 1e-5: 1 in R iff growing, 1 in L iff decaying | 0.05 | `box_swap` |
| L3 | the l = 3 near-axis box at alpha_0 = 1.30: winding2 rc 0 (planted difference 1 +- 0.05); `--mutate=misplant` on the same cache must give rc 1; N is read only if both hold | 0.05 | winding2 `misplant` |

Side boxes are run only if |Re s| >= 1e-5 at a bracketing star (a box edge within about 1e-6 of a zero fails on resolution, #366, #502). If |Re s| < 1e-5 there, the bracket stands on the
roots and their 8 variants and the report says that no count could decide it.

### Planted truth, first

P4 as in #502: D times (s - p4(alpha)), p4 = 5e-4 - 0.02 (1.30 - alpha) + 0.11 i for alpha >= 1.28 and 1e-4 - 0.30 (1.28 - alpha) + 0.11 i below, started 2.8e-4 off p4(1.30). Expected (as #502,
written there before its run): accepted 1.30, 1.29, 1.28, 1.275, 1.27, 1.26, 1.25; the step 1.28 -> 1.27 is rejected (15 times the previous move 2e-4) and halved; bracket (1.275, 1.28); p
recovered to 1e-9. It runs first, on this task's code, before any real reading. More planted cases for the wider range (P5 down, P6 up, with a simulated expected sequence) and the production
step policy are declared in part 2, after the pilot at 1.24 (a cost reading and a root at one star, read for T1' only) and before any real track.

### Process rules kept

At most 2 processes at nice 10; nothing is killed over memory; a star without a root after 2 h is given up and recorded; logs are never overwritten; no subagents.

## Declaration, part 2a (written after the development runs of `dev/`, before the l = 3 polish and before any real track)

### What the development runs did (all in `dev/`, not of record; every log is kept)

| run | result | what it changed |
|---|---|---|
| `devG_P4` (+ 8 mutation runs `devG_m_*`) | P4 passes 8 of 8; each mutation fires the checks of the table below and no other | the F1 "simulator equals the declared sequence" line is written only for the full P4 run (`--end=1.25`, no `--refine`), because the shortened mutation runs end earlier and fired it spuriously |
| `devG_P5` | FAILED F1, F2, F4: the first P5 moved the plant 0.04 and then 0.08 per step, the secant lost it at 1.1775 (nonconv) | a plant design error, not a code error; P5 redesigned (`p5` in the script, Re p slopes -0.01, -0.05, -0.8 per unit) and the first log kept |
| `devG_P5b` | passes 7 of 7: accepted 1.25 ... 1.18, rejection (1.18, 1.17, ratio), 1.175, 1.17, refinement stars 1.195, 1.1975; bracket (1.1975, 1.2) growing side hi | declared sequence = `sim --plant=P5 --start-alpha=1.25 --end=1.10 --ref0=3e-4 --refine` |
| `devG_P6` | passes 7 of 7: accepted 1.30 ... 1.40, rejection (1.40, 1.41, ratio), 1.405, 1.41, 1.42, 1.43, refinement 1.4025; bracket (1.4, 1.4025) growing side lo | declared sequence = `sim --plant=P6 --start-alpha=1.30 --dir=up --end=2.00 --ref0=7e-4 --refine` |
| `devG_P7`, `devG_P7_wim_const` | FAILED F9 twice by timeout: at alpha_0 = 2.00 one D evaluation takes more than 150 s (`diag_timeD_c`), so the control was vacuous | P7 moved to alpha_0 = 1.50 |
| `devG_P7b`, `devG_P7b_m_wim_const` | FAILED F9 twice: from the start 0.02 + 0.30i the secant does not converge in 40 evaluations (|D| 1.6e-4, last step 4.5e-3), so it never reaches p either way | start moved to 0.02 + 0.47i |
| `devG_P7c`, `devG_P7c_m_wim_const` | P7 passes: status window at the second evaluation (Im s = 0.47324 > WIN_IM 0.4705); with `wim_const` (0.5) the secant converges to p (error 0, 18 evaluations) and F9 fails | the P7 numbers of part 1 (alpha_0 2.00, WIN_IM 0.378, p = 0.45i) are replaced by alpha_0 = 1.50 (w 0.465340, branch point Im s = 0.5347, WIN_IM 0.4705), p = 0.02 + 0.49i, start 0.02 + 0.47i; F9 passes iff status window and WIN_IM < Im p < 0.5. The control separates 0.4705 from 0.5 and from every window above 0.4732; it says nothing finer |
| `devG_start125` | T1' at 1.25: 1.7e-14 from #502's root, 6 of 6 | |
| `devG_m_variant_noop` | F7 fires (all four liveness lines) | |
| `l3p_plant`, `l3p_plant_m_plant_shift` | l = 3 plant 5e-4 + 0.1i recovered exactly (7 evaluations, 23 s); with `plant_shift` (the factor's zero moved 1e-6) the recovery check fires (1.0e-6 > 1e-9) | |

Cost reading (`logs/diag_timeD_a.log`, `diag_timeD_c.log`): one D evaluation takes 4.1 s at alpha_0 = 1.30, 5.5 s at 1.50, and more than 150 s at every s tried at 1.80 and 2.00.
The reach of the upward track is therefore set by cost (part 2b).

### The l = 3 box at alpha_0 = 1.30, as read before this part

`l3_a1.30_N`: N = 2 zeros in Re s in [-1e-3, 1e-3], Im s in [0.005, 0.3] (plant 5e-4 + 0.1i, difference 1.0000, rc 0); `l3_a1.30_N_misplant` (same cache) rc 1. The L3 acceptance of part 1 is met by these two.
The box's cached evaluations (`cache/`) show where the phase of D winds on the two vertical edges (diagnostic read after the count, `diag/l3_edge_phase.py`, log `diag/l3_edge_phase.log`): on Re s = -1e-3 and
on Re s = +1e-3 the unwrapped phase is steepest, about 1.0e3 rad per unit Im s with opposite signs on the two edges, at Im s 0.0396 .. 0.0400 and at Im s 0.2585 .. 0.2590. A phase slope of 1/d at the
nearest approach puts both zeros within a few 1e-5 of the line Re s = 0 (d = 1.00e-3 from each edge), so the halves below may fail on resolution; the polish comes first.

### l = 3 polish and halves, declared before they run

1. Polish (`l3` subcommand): the secant of part 1 on the l = 3 determinant of the 1.30 star from `0, 0.0398` and from `0, 0.2587` (the steepest phase intervals above), bars |D| <= 1e-8 and last step <= 1e-10,
   then the 8 variants (spread <= 1e-8, every variant root within the bars, every variant changed its parameter).
   Checks: L3-root (bars), L3-box (the root lies in the counted box), L3-variants. Controls: `l3 --plant=5e-4,0.1` must recover the plant to 1e-9 (passes, above); `--mutate=plant_shift` must fire it (does);
   `--mutate=box_out` (the box halved to Re s in [0, 1e-3], Im s in [0.005, 0.1]) must fire L3-box on the real root of the upper zero and on the lower zero if its Re s <= 0; `--mutate=variant_noop` must fire L3-variants.
   A root outside the counted box is a result and is reported; the count N = 2 stands on its own plant.
2. Halves: the two half boxes R = [0, 1e-3] x [0.005, 0.3] with plant +5e-4 + 0.1i and L = [-1e-3, 0] x [0.005, 0.3] with plant -5e-4 + 0.1i, each with its `misplant` run. They are run only if both polished roots have |Re s| >= 1e-5
   (as the side boxes of part 1: an edge within about 1e-6 of a zero fails on resolution). Expected: R + L = 2, and the half that holds a root is the half of its polished Re s.
   A half that fails its plant, or R + L != 2, is reported and not repeated with other settings.

### Part 2c: the polish of the l = 3 zeros, read, and the two half boxes below Im s = 0.1 (declared before they run)

Read from `runs/l3_lo.json` and `runs/l3_hi.json` (the polish of 2a): the lower zero converges, s = +4.1804429e-05 + 0.039693444i, 8 variants agree to 1.9e-10, class growing, bars met (L3-root, L3-box, L3-variants pass).
The upper zero does not: from `0, 0.2587` the secant stops at 40 evaluations at +1.2e-06 + 0.258709i with |D| 7.6e-03 and last step 6.4e-05, L3-root FAILS. D near it is a plateau of
about 7e-3 (the box minimum on the contour is 7.4e-3) with a zero too narrow for the secant, the picture of #502's s2. It is not repeated with other starts or settings, and no property of the upper zero is claimed beyond the count.
The rule of 2a (halves only if both polished roots have |Re s| >= 1e-5) therefore does not hold and the full-height halves are not run. The lower zero alone is decided by two half boxes of height 0.005 .. 0.1:
`l3_lo_R` = [0, 1e-3] x [0.005, 0.1], plant +5e-4 + 0.05i; `l3_lo_L` = [-1e-3, 0] x [0.005, 0.1], plant -5e-4 + 0.05i; each with its `--mutate=misplant` run on the same cache. Expected from the polished root (4.2e-5 from the line Re s = 0, far from the 1e-6 resolution limit):
R = 1 and L = 0. The upper zero lies outside both boxes (Im s = 0.2587 > 0.1). A different count, a failed plant or a failed misplant is reported.

## Declaration, part 2b (written after the pilot at 1.24 and the l = 3 half boxes, before any real track)

### Read so far (not of the real tracks)

| what | result | file |
|---|---|---|
| pilot at 1.24 (`--variants none`) | T1' at 1.25: 1.7e-14 from #502's root (bar 1e-11). The 1.24 root is +1.1101030e-04 + 0.023867337i, move 9.32e-04 = 1.1 x ref 8.7e-04, 15 evaluations, 47 s; read for the cost and T1' only | `logs/pilot_a1.24.log`, `pilot/pilot_a1.24.json` |
| l = 3 halves of the lower zero (Im s in [0.005, 0.1]) | R = +1.0000, L = +0.0000 (plant difference 1.0000 in both); both `misplant` runs rc 1. The zero (4.18e-5 + 0.03969i, polished in 2c) is at Re s > 0, growing, as expected | `logs/l3_lo_R*.log`, `logs/l3_lo_L*.log` |
| cost of one D evaluation, s = 1e-4 + 0.0191i | 1.30: 4.1 s; 1.50: 5.1 s; 1.51: 5.2 s; **1.52: 324 s**; 1.55: 173 s; 1.58: 145 s; 1.60: 151 s; 1.70: 264 s. Other s at 1.60: 0.02 + 0.1i 194 s, 0.02 + 0.3i 811 s. r_m is smooth over this range (1.51: 66.9, 1.52: 67.6, 1.55: 69.6), so the step is not r_m. 1.52 is repeated in `diag_timeD_g` | `logs/diag_timeD_{a,c,d,e,f}.log` |

### Erratum to part 2a

2a says each mutation of the dev runs "fires the checks of the table below and no other". The dev reports (`dev/devG_m_*.report`) show three that fire more than the table names. The extra firings follow from the
same break and are kept as read, the table of part 1 is not changed:

| `--mutate=` | named in part 1 | fired in dev | extra |
|---|---|---|---|
| `no_window` | F1, F3 | F1, F2, F3 | F2 (no rejection, so the bracket is the pair (1.27, 1.28) instead of (1.275, 1.28)) |
| `secant_cap` | F4 | F1, F4 | F1 (the track ends early, so the sequence differs) |
| `timeout` | F5 | F1, F4, F5 | F1, F4 (no star is accepted) |
| `sign_flip` | F2 | F2 | |
| `bracket_shift` | F2 | F2 | |
| `star_shift` | F6 (T1', S1) | F6 in the track; S1 fails 33 of 33 in `devG_stars_star_shift.log` | |
| `start_offset` | T1' | T1' | |
| `variant_noop` | F7 | F7 (all four liveness lines) | |
| `wim_const` | F8 (F9) | F8 on P4; F9 on P7c (the secant converges to p with the window at 0.5) | |

A check passes on the real tracks only if it passes unmutated; the extra firings do not change what a real run must satisfy.

### Production: the down track, declared

`track --dir=down --start-json=$R502/runs/fine_s1.json --start-alpha=1.25 --end=1.10 --variants v8 --refine --out=$R505/runs/down_s1.json`, nominal step 0.01, window rule RATIO 10, HMIN 0.0025, per-star limit 7200 s (given up and recorded),
bars of part 1, tail 3 after the first class change, bracket bisected to width <= 0.0025 if one occurs. Expected cost from the pilot: 15 stars x (47 s + the 8 variants, about 200 s at 1.25-1.30) = about 1 h.
Boxes: `boxes --tracks=runs/down_s1.json --prefix=on_` lists CB at every accepted star after 1.25 and SBR/SBL at the two bracket stars if |Re s| >= 1e-5; they run in a second queue after the track, then `boxcheck` (B1/B2).
The planted P4 (devG_P4, 8 of 8, passed in dev) and the stars S1 (devG_stars.log, 34 of 34) are records of the dev runs; the S1 run of record is a `stars` run from the queue.
No check, bar or step rule above is changed after the track is read. A star that fails is a result.

### Records of the planted controls and stars, read (run of record, before the real down track)

| run | result |
|---|---|
| `P4_record` + `report` (`runs/P4_record.json`, `runs/P4_record.report`) | 8 of 8 checks pass: sequence 1.30, 1.29, 1.28, 1.275, 1.27, 1.26, 1.25 with one rejection (1.28, 1.27, ratio), bracket (1.275, 1.28) growing side hi, p recovered to 0.0e+00 |
| `P7_record` (`logs/P7_record.log`) | F9 passes: P7 at alpha_0 = 1.50 is not accepted (status window at the second evaluation, Im s = 0.4732 > WIN_IM 0.4705) |
| `S1_stars` (`logs/S1_stars.log`) | 34 of 34 S1 checks pass (21 against I6-mac rows, 13 against phantom_family.txt) |

### Production: the up track, declared (after the cost probe `diag_timeD_f`, `diag_timeD_g`, before any up-track star is read)

One D evaluation at s near s1 costs 5 s up to alpha_0 = 1.51 and 145-340 s from 1.52 on (the step is between 1.51 and 1.52; the 1.52 value repeats: 324 s and 339 s). A star at 1.52 or above needs
8-15 evaluations for the secant and about 25 for the 8 variants, i.e. 1.5-3.5 h, and a box needs about 100 evaluations (4-9 h). The reach of the up track is therefore set by cost, in two stages:

1. **U1**: `track --dir=up --start-json=$R502/runs/fine_s1.json --start-alpha=1.30 --end=1.51 --variants v8 --refine --out=$R505/runs/up1_s1.json`, nominal step 0.01, everything of part 1 unchanged.
   CB boxes at every accepted star (about 11 min each), SBR/SBL at the two bracket stars if a bracket occurs and |Re s| >= 1e-5 there.
2. **U2**, started from the last accepted star of U1 (`--start-json=$R505/runs/up1_s1.json --start-alpha=<that star>`), nominal step `--hmax 0.05` up to 2.00; same bars, same window rule, same per-star limit of 7200 s
   (separately for the secant and for the variants), same F3-F7. U2 ends at the first star lost or given up, at 2.00, after the tail past a bracket, or when 12 h of wall time have passed since U2 was launched (no new star is
   started after that; the json written so far stands). Boxes of U2: CB are NOT run (B1 lists them as not run; `boxcheck` is run on `down_s1.json` and `up1_s1.json`); if U2 finds a bracket with |Re s| >= 1e-5 at both
   bracket stars, the SBR/SBL boxes of those stars are run (at most four boxes, two processes), and a bracket with |Re s| < 1e-5 stands on the roots and their 8 variants with the statement that no count could decide it.

A reach shorter than 2.00 is a result of the cost, not of the family; the report says which star ended each stage and why. The 12 h and the step 0.05 are cost policy declared here, not a criterion; no bar of part 1 changes.
- `diag_timeD_g` was stopped by me (systemctl stop) after its first evaluation (1.52: 339 s) to free a process slot; its 1.53 and second 1.52 evaluations were not made. No rc file.

## Result and ruling: the down track (read 2026-12-01 02:00; `logs/down_s1.log`, `runs/down_s1.json`, `runs/down_s1.report`)

`down_s1` ended with rc 0 after 2 h 51 min. **It did not reach 1.10: it reached 1.165 and was lost at 1.1625** (window rule: at the smallest step 0.0025 the secant iterate left the window, last
s = -2.566e-01 - 1.754e-02i, |D| 1.3e-02, 34 evaluations; the 0.005 step to 1.16 had also left it). Check F4 FAILS ("reached 1.165; lost at 1.1625: window"); `report` gives 27 of 28 checks passing
(F3, F5, F6, F8, T1', F7 at 21 stars all pass), rc 1. F4 stays failed and no bar, step or HMIN is changed: the loss is a result of the declared tracker.
All 21 accepted stars (1.24 ... 1.165) are class growing at all 8 variants (spreads 2.99e-10 ... 3.85e-10); Re s rises from 1.1297e-4 (1.23) to 1.2635e-4 (1.165), Im s from 0.0249 to 0.0339.
No bracket: Re s is positive at every star in [1.165, 1.30], and the track's own finish (`refine`) had nothing to bisect.
Of the 41 attempts in `down_s1.json` (the start, 21 accepted stars, 19 rejected: 11 nonconv, 8 window), the rejected ones had step h = 0.0100 (7: 1.22, 1.21, 1.20, 1.19, 1.18, 1.17, 1.16), h = 0.0050 (11, from 1.19 down)
and h = 0.0025 (1: the last, at 1.1625). More rejections as alpha_0 falls are consistent with a shrinking secant basin of s1 (s2 is a needle zero, #506); this is a reading, not shown; whether the zero still exists at 1.1625 is what the probe below asks.

### Probe L1 at the lost star, declared before it runs (a diagnostic, not a check of the acceptance table)

One continuity box at alpha_0 = 1.1625, built by #502's `boxes` rule (`T.boxes`) on a synthetic record: it encloses the last accepted root (1.165) and the linear extrapolation of the last two accepted
roots to 1.1625 (s = +1.2691e-4 + 0.0343089i); box Re s in [-1.2746e-4, 3.8072e-4], Im s in [0.032851, 0.035309]; `lists/lost_probe.txt`, made by `diag/lost_probe_list.py` (the first version of this
script took the two stars in the wrong order and its output, which gave a different box, was not run). The box tool is `winding2.py` with its planted-zero check (difference 1 +- 0.05 or the box fails),
and its `--mutate=misplant` gives rc 1 (run in dev, part 2a). The control for the construction is `on_s1_a1.1650_CB`, the same box at the last accepted star (expected 1).
Readings, fixed now: count 1 with a passing plant = a zero of D lies in the box, so the loss at 1.1625 is a failure of the secant, not the end of the branch inside the box; count 0 with a passing plant =
no zero in the box (the branch left it, or ended); anything else, or a failed plant or resolution, = undecided. No other reading is made of this box, and a count of 1 does not turn F4 into a pass.

## Result and ruling: the up track U1 (read 2026-12-01 02:42; `logs/up1_s1.log`, `runs/up1_s1.json`, `runs/up1_s1.report`)

`up1_s1` ended with rc 0 after 3 h 33 min: **reached 1.51, no rejected step (22 attempts = the start and 21 accepted stars, 1.31 ... 1.51), no bracket.** `report`: 28 of 28 checks pass
(F3, F4, F5, F6, F8, T1' = 1.33e-14, F7 at all 22 stars). Every star is class growing at all 8 variants (spreads 1.34e-10 ... 2.48e-10). Re s falls from 9.9268e-5 (1.30) to 5.4149e-5 (1.51) and
Im s from 0.019068 to 0.009791; Re s is positive at every star in [1.165, 1.51], so over the reached range there is no sign change of Re s, with the one exception that nothing is known below 1.165 or above 1.51.
Boxes of the two tracks: `lists/down_s1_boxes.txt` (21 CB, queue worker `nm-i505-down_s1-boxes`, started by `scripts/chain_boxes.sh` when `down_s1` ended) and `lists/up1_s1_boxes.txt` (21 CB, started by
`scripts/chain_boxes_after.sh` when the first worker ends, so that two processes are never exceeded). No SBR/SBL box is made, because neither track has a bracket.

U2 launched 2026-12-01 02:42 from the accepted star 1.51 (`lists/up2.txt`, worker `nm-i505-up2`): `track --dir=up --start-json=$R505/runs/up1_s1.json --start-alpha=1.51 --hmax=0.05 --end=2.00 --variants v8 --refine`,
exactly the declaration above (12 h cap by wall time since launch: if it is still running at 2026-12-01 14:42 I stop it with `systemctl --user stop nm-i505-up2` and the json written so far stands). The probe L1
(`diag_lost_s1_a1.1625_CB`) runs first in the same worker, so U2 starts about 11 min later.

## Declaration, part 3: probe L1 read, and a second down run with a predictor start (written 2026-12-01 02:52, before any run with the new option)

**Probe L1 read** (`logs/diag_lost_s1_a1.1625_CB.log`, rc 0): box Re s in [-1.2746e-4, 3.8072e-4], Im s in [0.032851, 0.035309] at alpha_0 = 1.1625: winding +1.0000 (max phase step 0.34 rad, min|D| 7.65e-2),
plant check PASS (with the factor +2.0000, without +1.0000, difference +1.0000). By the reading declared above, **a zero of D lies in the box at 1.1625: the loss of `down_s1` there is a failure of the
secant, not the end of the branch inside the box.** The secant of `down_s1` started at the last accepted root, 4.6e-4 from the new root (1.0 x ref); from 1.20 on the secant needed the halved steps. That the
zero in the box is the continuation of s1 is not shown by the box alone (it is the only zero inside a box that holds the extrapolation).

**A second down run, `down2_s1`, with one change: the start of the secant.** New option `track --predict`: the secant starts at the linear extrapolation
`s_guess = s_prev + (s_prev - s_pp) |alpha - alpha_prev| / |alpha_prev - alpha_pp|` (s_pp = the accepted root before s_prev; at the first step the accepted neighbor of the start star in the start json)
instead of at `s_prev`. Nothing else changes: #366's secant, the root bars, the window guard, `move` and `ratio` are still |root - s_prev|, RATIO, HMIN, the 8 variants, the boxes. A predictor is a
start point, so a wrong root can only come in through the ratio and jump rules and the boxes, which are unchanged. Each record carries `guess` and `start_err = |root - s_guess|`.
- **New check P8** (tracks run with `--predict`): at every accepted star after the start, `start_err < move` (the predictor starts nearer to the root than `s_prev` does).
- **New mutation `--mutate=predict_sign`**: `s_guess = s_prev - (extrapolation step)`, so start_err is about 2 move. Predicted: P8 FAILS and the planted P4 run still recovers its zero (a large basin), so
  F1-F8 pass and only P8 fires. The prediction is checked in the dev run; a different outcome is recorded, not repaired.
- **Dev runs first** (not of record, `dev/devG_P4p*`): `devG_P4p` = the P4 run of the record (down 1.30 -> 1.25, `--ref0=2e-3`) with `--predict`: expected 8 of 8 checks of `P4_record.report` plus P8. `devG_P4p_m_predict_sign` =
  the same to 1.275 with the mutation: expected P8 FAIL, rc 1. The planted zeros have a large basin, so these runs show that the predictor does not change the recovered sequence, bracket or planted error
  (<= 1e-9) and that P8 can fail; they do not show that the predictor rescues the small basin of the real s1. That is shown only by the real run and its boxes.
- **Real run**: `down2_s1`: `track --dir=down --start-json=$R505/runs/down_s1.json --start-alpha=1.165 --end=1.10 --predict --variants v8 --refine --out=$R505/runs/down2_s1.json` (the start star 1.165 and its
  neighbor 1.175 are accepted stars of `down_s1`). All bars, rules, variants and checks as for `down_s1`; boxes: `boxes --tracks=runs/down2_s1.json`, CB at every accepted star (and SBR/SBL at a bracket
  if |Re s| >= 1e-5 there). **A star of `down2_s1` counts only with F6, F7 and its CB box (winding 1, plant passing); if one of them fails at a star, that star failed.** The F4 failure of `down_s1` at 1.1625
  stays reported as it is and is not replaced by `down2_s1`; if `down2_s1` is lost, it is reported the same way, and the follow-up is a recommended task.
- Order in the queue (amended 02:53, nothing of this part had run): `nm-i505-down_s1-boxes` finishes, then the U1 boxes (21 CB, needed for the acceptance table) start as already chained, then the two dev runs and
  `down2_s1` (list `lists/down2.txt`, chained after the U1 boxes unit); U2 keeps its slot. If U2 ends first, `down2.txt` starts in its slot. At the first step the predictor uses the accepted neighbor of
  the start star; in the planted runs it uses the planted root at the node before the start (no start offset).

## Result and ruling: the down track boxes (2026-12-01 04:05)

`boxcheck --tracks=runs/down_s1.json` (`runs/down_s1.boxcheck`, rc 0): **21 of 21** CB boxes (1.24 ... 1.165) have winding +1.0000 and a plant difference +1.0000 (B1/B2 pass; each box runs
5-6 min). Every accepted star of the down track is therefore the only zero in a box that holds it and the previous root. F4 of `down_s1` (lost at 1.1625) stays failed. The up track's 21 boxes run next
(queue chained), then `lists/down2.txt` (two dev runs of `--predict`, then `down2_s1`).

## Session resumed 2026-12-01 11:45 (new session, the first one reached its account limit): what had finished, and the remaining declared work

Read from `queue.log` and `done/`, before any new run:
- `down_s1` rc 0 (lost at 1.1625; 21 of 21 CB boxes pass, `runs/down_s1.boxcheck`). `up1_s1` rc 0 (to 1.51, 28 of 28 checks), its 21 CB boxes 1.31 ... 1.51 all rc 0 (not yet read by `boxcheck`).
- `up2_s1` rc 0 at 05:04: **given up at 1.56** (nominal step 0.05 from 1.51; the star passed the 7200 s limit with a secant at |D| 3.5e-3, 28 evaluations, a D evaluation costs 340 s above 1.51).
  F5 FAILS for U2. U2 stays at the accepted star 1.51; nothing above 1.51 is reached. No smaller-step rerun was made (the brief asks to finish); it is a recommended task.
- `devG_P4p` rc 0 and `devG_P4p_m_predict_sign` rc 0 (06:52-06:57), then `down2_s1` rc 0 (06:57-08:00): reached 1.10, F3-F8 and T1' pass, 19 of 19 (`runs/down2_s1.report`).
  Dev runs (`dev/devG_P4p.report`, `dev/devG_P4p_m_predict_sign.report`): P4 with `--predict` 9 of 9 (the 8 of 8 of the record plus P8); `predict_sign` fires P8 only (7 of 8, rc 1), as predicted.
- No process of this session ran after 08:00; nothing is running at 11:45.

Remaining declared work, in order (no check below is changed after seeing data):
1. CB boxes at the 11 accepted stars of `down2_s1` after the start (lists `down2_boxesA.txt`, `down2_boxesB.txt`, prefix `on_`, two workers). A star of `down2_s1` counts only with its CB box (winding +1, plant difference +1, rc 0).
2. B2's mutation `box_swap` needs SBR/SBL logs, and no real track has a bracket. Dev run: `boxes --sb-all --prefix=dev_` on the pilot track at 1.24 (`dev_s1_a1.2400_CB/SBR/SBL`, the class of that star is growing,
   no variants, Re s = +1.1e-4 so |Re s| >= 1e-5). Predicted: `boxcheck --prefix=dev_ --sb-all` on `pilot/pilot_a1.24.json` passes 3 of 3 (SBR 1, SBL 0, plant difference 1) and with `--mutate=box_swap`
   the two SB lines FAIL (rc 1) and the CB line still passes. A different outcome is recorded, not repaired.
3. `boxcheck` on `up1_s1.json` (21 boxes) and on `down2_s1.json`; the Re s table of the whole range; the extrapolation to Re s = 0 is printed by the graph script as an extrapolation, not a result.
4. Output of record, note with proposed text (not applied), graph, commits, closing comment.

## Results and rulings: the boxes and checks of the resumed session (read 2026-12-01 12:29, after the six declarations above; nothing below changed a check, a bar or a step)

Workers `nm-i505-down2_boxesA` and `nm-i505-down2_boxesB` ran 11:46-12:28 (two processes, nice 10), all 14 jobs rc 0.

| what | file | result |
|---|---|---|
| `boxcheck` on `down2_s1.json` | `runs/down2_s1.boxcheck` | **11 of 11** CB boxes (1.16 ... 1.10) have winding +1.0000 and plant difference +1.0000, rc 0. Every star of `down2_s1` therefore counts (F6, F7 and its box pass) |
| `boxcheck` on `up1_s1.json` | `runs/up1_s1.boxcheck` | **21 of 21** CB boxes (1.31 ... 1.51) pass; run again at 12:28, byte-identical to the 11:46 file (the copy is in Trash) |
| dev run of B2 on the pilot's 1.24 star | `dev/dev_SB.boxcheck` | **3 of 3**: CB +1, SBR +1 (expected 1, growing), SBL -0.0000 (expected 0), plant difference +1.0000 in all three. As predicted in the part above |
| the same with `--mutate=box_swap` | `dev/dev_SB_m_box_swap.boxcheck` | rc 1, **1 of 3**: SBR FAIL (+1 expected 0), SBL FAIL (-0 expected 1), CB still passes. As predicted. B2's mutation fires on the two SB lines only, and no real track had a bracket, so B2 is exercised by the dev star only |
| `report` on `down2_s1.json` | `runs/down2_s1.report` | 19 of 19 (F3, F4 reached 1.10, P8 worst start_err/move 0.114 at 1.14, F5, F6, F8, T1' 5.3e-14, F7 at 12 stars) |
| `report` on `up2_s1.json` | output of record | 5 of 7: F4 FAIL (reached 1.51 of 2.00), F5 FAIL (given up at 1.56). T1' 8.85e-12 (bar 1e-11) passes, within a factor 1.13 of the bar |

### The range statement (the acceptance item "a bracket, or its stated absence")

Re s > 0 and class growing at all 8 variants at **every accepted star of s1 in [1.10, 1.51]** (59 stars: 11 of `down2_s1`, 22 of `down_s1` with its start 1.25, #502's 1.26 ... 1.29, 22 of `up1_s1` with
its start 1.30), each with its own box (CB winding +1, plant passing) for the stars of the three runs of this task (53 boxes: 21 + 11 + 21). **There is no bracket of Re s = 0 on [1.10, 1.51].** The statement holds
on [1.10, 1.51] and nowhere else: the up track is cost-limited above 1.51 (one D evaluation 145-340 s, U2 given up at 1.56 after 7200 s), and the family continues above. Re s falls monotonically as alpha_0 rises
(1.4415e-4 at 1.10, 1.0906e-4 at 1.25, 9.93e-5 at 1.30, 5.415e-5 at 1.51), its slope is -3.5e-4 per unit near 1.10, -2.0e-4 near 1.25 and -2.3e-4 near 1.50; Im s falls from 0.0528 to 0.00979.
The extrapolation of the graph script (a line or a quadratic through the top stars) puts Re s = 0 at alpha_0 = 1.73 ... 1.75 (spread over four fit choices, the only error bar) and a zero of Im s at 1.79 ... 1.81 (or none, for the quadratics).
It is an extrapolation of a slope that is not constant over the range; it is not a result and no search or claim rests on it.

### The reading of the loss of `down_s1` at 1.1625 (probe L1 and `down2_s1`)

Probe L1 (box at 1.1625: winding +1, plant passing) and `down2_s1` (predictor start, which passes 1.1625's neighborhood, 1.16 accepted and its box passing) together show that the zero exists at 1.1625 and below
and that the loss was a failure of the secant's start, not the end of the branch. `down2_s1` still has 4 rejected steps of kind nonconv (at 1.13, 1.12, 1.11, 1.10, each at step 0.01, accepted after one
halving to 0.005): the predictor widens the basin without removing the halving. Reading, not shown: the basin of s1 shrinks toward lower alpha_0.

### Failures and corrections kept (all in this README above, listed here for the closing comment)

`down_s1` F4 FAIL (27 of 28, lost at 1.1625); `up2_s1` F4 and F5 FAIL (5 of 7, given up at 1.56); first P5 design failed F1, F2, F4; P7 designs 1 and 2 failed F9 by timeout and by non-convergence;
`diag_timeD_b` rc 127 (a `cd` in the nice command; the only rc 127 in `queue.log`), `diag_timeD_g` stopped by me after one evaluation; `l3_hi` L3-root FAILS (upper l = 3 zero not polished);
part 2a's statement of what each mutation fires was wrong for `no_window`, `secant_cap`, `timeout` (erratum above); `lost_probe_list.py` first version had the stars in the wrong order (never run).
