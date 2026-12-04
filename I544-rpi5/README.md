# I544-rpi5: #501's independent solver on #512's two l = 3 zeros at alpha_0 = 1.30 (the real zeros of #532's part 3)

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores, 8 GB, shared with choptuik-large-d). Issue:
https://github.com/nmoinvaz/negative-mass/issues/544 (continues #541, #532, #528, #531). Code: branch `wip/i544-ell3` of
nmoinvaz/negative-mass: `phase2/nonradial/indep_ell3_544.py` (driver), `indep_ell3_544_record.py` (checks and tables),
`indep_ell3_544_graph.py`, the note `indep_ell3_544.md`. `indep_polar501.py`, `indep_polar501_bg.py` and
`indep_moment532_quad.py` are used unchanged. Copies of the scripts run are in `scripts/`. Every run is a log in
`logs/<stage>/<tag>.log` or `dev/<tag>.log` (first line: UTC time, commit, command; last line: `exit N`); no log is
overwritten. Prose wrapped at about 120 characters. Status words: *numerical evidence* throughout; nothing here is
proved or certified.

Written 2026-12-03, before any run of record. Development runs (`dev/`) came first and fix the mutation bars below.

## The question

#6's solver found two l = 3 zeros at alpha_0 = 1.30 (#512). #501's solver (own derivation, Chebyshev collocation,
bordered Newton in s) has never found a real l = 3 zero: on the mini boson star it stalled at L >= 62 (#528, #531, #532,
#541) because the mini star's exterior decays slowly (k = 0.17). The alpha_0 = 1.30 star's exterior decays faster
(k about 0.7 to 1), so a moderate box may serve, possibly in double. This task finds both zeros with #501's solver.

| name | s6 (reference, not a start) | source |
|---|---|---|
| lower zero | +4.180442908036e-05 + 3.96934436269914e-02 i | `I505-rpi5/logs/l3_lo.log`, polish of #505, 8 variants agree to 1.9e-10 |
| upper zero | +1.360884921062253e-06 + 0.2587111372965832 i | `I512-rpi5/runs/needle_l3.json`, `rec.spread` 7.63e-12 |

Starts for every Newton run, identical for all cells, rounded to the digits of the issue: `4.2e-5+0.0397j` and
`1.4e-6+0.2587j`. #6's polished values are used only as references. #6's solver and the #366 to #520 scripts are not
imported or opened.

## Development runs (`dev/`, before this README was written)

L = 40, N = 361, snapshot background, double, raw; two starts each. All converge near their start in 2 to 3 Newton steps
(14 to 17 s per start). Numbers from the logs.

| run | lower zero s | upper zero s |
|---|---|---|
| `dev_l3_L40_N361` (yukawa tail) | 4.181191983856e-05 + 3.969478856203e-02 i | 1.358285294904e-06 + 0.2587112969910 i |
| `dev_l3_L40_N361_true1` | 4.180340964270e-05 + 3.969319938117e-02 i | 1.357452578263e-06 + 0.2587111862406 i |
| `dev_l3_L40_N361_own` (#533's own star) | 4.181192415599e-05 + 3.969478952017e-02 i | 1.358285930801e-06 + 0.2587112974721 i |
| `dev_q_L40_N361` (binary128, `--nref 4`) | 4.181191983758e-05 + 3.969478856203e-02 i | 1.358285294946e-06 + 0.2587112969910 i |
| `dev_l3_L40_N361_mut_qsign` | -7.309e-4 + 0.07302 i (3.3e-2 from the zero, other zero) | -2.600e-4 + 0.25394 i (4.8e-3) |
| `dev_l3_L40_N361_mut_ell` | 2.460e-4 + 0.06245 i (2.3e-2) | 1.201e-6 + 0.30102 i (4.2e-2) |
| `dev_c2_L60_N541_mut_qsign` (l = 2) | 1.5117e-4 - 0.20927 i (0.228 from #501's zero) | |
| `dev_c2_L60_N541_mut_ell` (l = 2) | not converged in 30 steps | |

`dev_c2_L40_N361` (l = 2, L = 40) gives 9.931367e-5 + 1.9070413e-2 i, 2.3e-6 from #501's (60, 541) zero: the box
truncation at L = 40. The true tail moves the lower zero by 1.6e-6 at L = 40, toward #6's (distance 1.4e-6 to 2.4e-7).
The double and binary128 zeros agree to 1e-15 (lower) and 4e-14 (upper) at (40, 361).

## Definitions (fixed before any run of record)

- **Cell**: (ell, L, N, background, tail). Ladder: L in {30, 40, 50, 60, 70}, N in {9 L + 1, 12 L + 1} (271, 361; 361,
  481; 451, 601; 541, 721; 631, 841), background in {snapshot `I6-mac/stars/snap/star_a1.3000.npz` (R = 72.43, so no
  extrapolation at L <= 70), #533's own star `I533-rpi5/data/real/own130.npz`}, tail in {yukawa (#501's default), `true1`
  (#535; the row only, the stars end at R >= L)}. Raw (not equilibrated) double, `rfar = 2000`, drop 3,5,1.
- **Converged**: last |ds| < 1e-9 within 30 steps. **Near**: the zero within 5e-3 of its start (so it is the zero asked
  for). A cell counts for a zero only if both hold.
- **Fallback, in this order and only for a cell that failed**: (1) the same cell with `--equil` (double); (2) for a
  snapshot / yukawa cell, binary128 (`indep_moment532_quad.py --nref 4`, snapshot, `--bgext yukawa`; no binary128 path
  exists for the own star or the true tail, so those cells stay unconverged). Each result says which path produced it.
- **Replicate set of L** for a zero: the 8 cells (2 N) x (2 backgrounds) x (2 tails) at that L.
- **S(L)**: the largest pairwise distance in the complex s-plane over the 8 cells (information: S4, the same over the 4
  cells with the true tail).
- **L\***: for each zero the largest L of the ladder at which all 8 cells and all 8 cells of L - 10 count.
- **s\***: the zero of the base cell at L\*: N = 9 L\* + 1, snapshot, `true1`.
- **T**: the largest over the 8 cells of the distance between the zero at L\* and at L\* - 10, same (N rule, background,
  tail): the truncation trend. Read as an over-estimate of the remaining truncation only where offsets fall with L; the
  offset against #6 at every rung is tabulated next to it.
- **S for the checks** is S(L\*); the zeros' statement is s\* with S(L\*), T and the distance |s\* - s6|.

## Declared checks, bars and mutations

All bars were written before the logs of record. A mutation check run on the mutated data must exit 1; a check run on
the real data must exit 0. `indep_ell3_544_record.py` implements each; its tags are `a_`, `b_`, `c_`, `d_`.

| id | check | bar (pass) | mutation, expected effect (dev result) |
|---|---|---|---|
| C1 | l = 2 control, snapshot, yukawa, start `9.9e-5+0.01907j`, at (50, 451), (50, 601), (60, 541), (60, 721), (70, 631), (70, 841): |s - #501's s at the same cell| from `I501-rpi5/logs/t10/G_L<L>_N<N>.log` | <= 1e-8 at every cell | C1m below |
| C2 | l = 2, #533's own star, yukawa, (50, 451) and (60, 541) against `I533-rpi5/logs/stage2/z130_L<L>_N<N>.log` (9.926840118489e-05 + 1.906807428664e-02 i; 9.926840804536e-05 + 1.906807430485e-02 i) | <= 1e-8 | same mutations on this path are not run; the shared mutation is C1m |
| C3 | l = 2, #533's own star, `true1` in the row, (50, 451) and (60, 541) against #535's `tt` zeros (`I535-rpi5/logs/stage2/z130_L<L>_N<N>_tt.log`: 9.926840118150e-05 + 1.906807428647e-02 i; 9.926840804475e-05 + 1.906807430485e-02 i) | <= 1e-8 | not run on this path (at R >= L the tail moves l = 2 by 3.5e-13, so no mutation can fire; #535's A5 says the same) |
| C1m | `--mutate qsign` and `--mutate ell`, l = 2, snapshot, (60, 541), fed to the C1 test | each exits 1: not converged, or > 1e-8 from #501's zero | qsign: 0.228 away (dev); ell: not converged (dev) |
| M3 | `--mutate qsign` and `--mutate ell`, l = 3, snapshot, `true1`, (60, 541), both starts, against the unmutated base cell of the ladder at (60, 541) | each mutation fires for each zero: not converged, not near, or farther than max(1e-4, 10 S(L\*)) from the unmutated zero | dev at (40, 361): qsign 3.3e-2 and 4.8e-3, ell 2.3e-2 and 4.2e-2 (all above 4e-3) |
| Z | per zero: (a) at least two distinct (L, N) cells converge on the double path, snapshot, yukawa; (b) |s\* - s6| <= S(L\*) + T | both | an identity mutation (s6 shifted by 10 (S + T) + 1e-6) must exit 1; the `ell` zero of M3 fed in place of s\* must exit 1 |
| SIGN | per zero: Re s\* > 10 S(L\*), else the sign is "not resolved" | strict | s\* with Re negated (identity mutation) must read "not resolved"/exit 1 |
| Q | binary128 against double at (50, 451), snapshot, yukawa, both zeros: |s_q - s_d| | <= 1e-9 | `--mutate qsign` through the binary128 path: > 1e-9 from the double zero or not converged (exit 1) (dev at (40, 361): 1e-15 and 4e-14 agreement) |
| I | independence: the imports of the scripts run are `indep_polar501`, `indep_polar501_bg`, `indep_moment532_quad` and its own imports; none of `polar_solver.py`, `compact_polar*.py`, `winding2*.py`, the #366 to #520 scripts | listed | grep of the imports at the end |

Rules for reading (written now): a failed check is a result, not a defect to repair; no bar is changed after a log of
record is read; a cell that does not converge stays in the table as such and removes its L from L\*; no zero is
extrapolated in L. The dev effects above set the M3 bar (1e-4) and nothing else.

## Order of runs

1. Stage A: the l = 2 controls C1, C2, C3 and the mutations C1m. Information cells l = 2 at L = 30 and 40 (not gated).
2. Stage B: the l = 3 mutations M3 at (60, 541). Run before any l = 3 ladder cell is read.
3. Stage C: the ladder, 40 cells, both starts in one process per cell.
4. Stage D: the fallbacks for failed cells; Q and its mutation.
5. Record script, graph, note, then the posts.

Two worker processes at most, `nice -n 10`, one BLAS thread each; a Newton past 2 h (`TMO=7200`) is given up and recorded;
the whole task stops at 12 h of compute.

## Predictions (written before any run of record)

| quantity | prediction | range |
|---|---|---|
| C1 distance at each cell | 1e-11 | 1e-13 to 1e-8 (bar 1e-8) |
| double Newton converges, ladder cells | all 40 at L <= 50; about 70 % at L = 60; about 50 % at L = 70 | |
| lower zero |s - s6| at the base cell, true tail, L = 40 / 50 / 60 | 2.4e-7 (dev) / 3e-8 / 5e-9 | factor 10 |
| upper zero |s - s6| at the base cell, L = 40 / 60 | 4.9e-8 (dev, true tail; 1.6e-7 yukawa) / 1e-9 | factor 10 |
| S(L\*) | 1e-9 | 1e-11 to 1e-7 |
| Z | met for both zeros | 80 % |
| SIGN lower zero (Re s 4.18e-5) | resolved | 90 % |
| SIGN upper zero (Re s 1.36e-6) | resolved | 60 %; "not resolved" if S(L\*) > 1.4e-7 |
| M3 | both mutations fire for both zeros | 97 % |
| Q | agreement <= 1e-9 | 85 % |

## Layout

```
I544-rpi5/
├── README.md
├── scripts/   run_job.sh, run_stage.sh, jobs_*.txt, copies of the repository's scripts
├── dev/       development runs (logs only)
├── logs/      a/ (controls) b/ (mutations) c/ (ladder) d/ (fallbacks, Q); exits.txt
├── data/      the records parsed from the logs, the record script's output
└── graph/     the ladder graph
```

## Result (added 2026-12-04, after the runs; nothing above this line was changed)

Code: nmoinvaz/negative-mass branch `wip/i544-ell3` at 9d58c50 (note `phase2/nonradial/indep_ell3_544.md`, copy in
`data/`). `data/indep_ell3_544_output.txt` is the output of `indep_ell3_544_record.sh` (script commit beb35cd): every
declared check passes on the real logs, and each mutation and planted failure exits 1 as required. 70 jobs, 69 exit 0;
`d/q_snap_y_L30_N271` exits 1 (the binary128 lower start did not converge). `sha256.txt` lists the scripts run.

| zero | s* (L = 70, N = 631, snapshot, `true1`) | S(70) | T | \|s* - s6\| |
|---|---|---|---|---|
| lower | 4.180438895030e-05 + 3.969344329375e-02 i | 9.69e-10 | 3.19e-11 | 3.36e-10 |
| upper | 1.360890524638e-06 + 2.587111369165e-01 i | 4.85e-10 | 6.77e-12 | 3.80e-10 |

Not met or open, as the note records: L = 30 converges for neither zero by any path (16 cells; the binary128 fallback
ends on another point, 3.490668613e-04 + 0.2766282817 i); the offset to #6 is a floor of about 3e-10 that does not fall
with L from 50 to 70, and Z passes through the background spread; the predictions for C1, for the L = 50 and 60 offsets
and for the L = 30 convergence missed.

After the data were read, the record script gained information lines that are not checks and fix no bar: the L = 30
attempt table, the spread of S(L\*) by factor, the offsets of the base cells from s6, the range of Re s, the job exits and
per-start times, and the L = 30 tail difference. The graph is `graph/indep_ell3_544_ladder.svg`.
