# I568-rpi5: box_n4 beside box_coarse, and the three silent energy mutations made able to fail

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores, 8 GB, shared with choptuik-large-d). Issue:
https://github.com/nmoinvaz/negative-mass/issues/568. Code: `phase2/nonradial/` on branch `wip/i568-mutations` (worktree
`~/Source/negative-mass-i568`, from main `f6bcfdd`). Scope: mutation sets and exit codes only. No new physics, no new star, no change to a
nominal output.

This file is written before any run of record. The pre-edit nominal outputs (`nominal/before/`, run 2026-12-16 10:5x, code at `f6bcfdd` plus the
new file `mut568_nominal_box.py`) exist before it. Amendments go at the end, each dated and written before the run it governs. A failed check is
a result. No bar is changed after data. Every log is kept. `dev/nominal_before_try1_missing_keys/` is a staging crash (the E star job needs
`runs/keys_c03.json` and `runs/star_c03_1.1281.json`); the fix was to copy both in, the code did not change.

## The two problems

1. `box_coarse` loosens only the refinement bound (`max_dphi` 3.0). `K.box_winding` starts from n0 = 8 nodes per side, whose steps are already
   at most pi/4 < pi/3 when the box is tiny, so nothing is coarsened and R4's step bound (max step <= pi/3) never fires. At the anchor 1.1344
   #565 found it silent (declared to fire, A3).
2. #557's `drop_H0F`, `Ecut3` and `noBW` exited 0 in #558, #559 and #565. `noBW` is caught only by E1, which only the summaries compute.

## What is edited (nothing else)

| file | change |
|---|---|
| `compact_polar_upper552.py` (#552, inherited by `chain559.py`, `thresh565.py`) | `box_n4` in `STAR_MUT`, `TARGET` (R4), `SYNTH_TARGET` (S2), the `bmut` tuple of `cmd_synth`, and `box_part` (`n0=4, max_dphi=3.0`, box edges and width unchanged); header line |
| `compact_polar_touch551_cls.py` (#551, inherited by `gzero558_cls.py`) | `box_n4` in `STAR_MUT`, `TARGET` (R4) and `box_part` (`n0=4, max_dphi=3.0`); header line |
| `energy557_real.py` | opt-in `--e1=BAR` and `--settled=BAR` (module defaults `E1_BAR = SETTLED_BAR = None`): one extra output line and the exit status only when a flag is given. `measure()` and the JSON are untouched |
| `mut568_energy.py` (new) | the star E job with the bars: `chain559_energy`'s flow with `--e1` (default 0.05, #558's `GOLDEN_BAR`) and `--settled` (default 0.10, #557's A1) applied; prints the 0.01 reading beside it; refuses `drop_H0F` (exit 3) with the reason below |
| `mut568_nominal_box.py` (new) | `box_part` of #551 and #552 on fixed analytic D, one JSON line per (module, zero, mutation); the byte check of the box code |
| `mut568.md` (new) | the note |

`thresh565_boxn4.py` (#565's wrapper, same code path) is not edited and stays as the record of #565; after this task `thresh565.py --mutate=box_n4` is the same run.

## A0: the nominal outputs do not change (before any run of record)

`nominal.sh before` ran once before any edit, `nominal.sh after` runs once after the last edit; `compare_nominal.py nominal/before nominal/after`
must exit 0. It compares every `<name>.out` and `<name>.rc` as bytes, every `.json` after dropping the wall-clock key `sec` (the only timing key
in them), every `.npz` array by array. The list (21 runs): `compact_polar_upper552.py selftest | synth`, `chain559.py synth`, `thresh565.py synth`,
`compact_polar_touch551_cls.py synth`, `gzero558_cls.py synth`, `mut568_nominal_box.py --only-old=1` (54 lines: the box code of both modules for
None, box_shift, box_conj, box_coarse, box_w_fixed at six zeros), `chain559_energy.py --key=c03_1.1281` nominal and its eight mutations
(swapab c2 noH0p noi csign drop_H0F Ecut3 noBW), and `energy557_real.py` at 130l3n1 (nominal, noBW, Ecut3) and 130l2n1 (nominal, drop_H0F).
`compare_nominal.py --selftest` changes one number and one byte and must report both (it did, before this file). A difference is reported, not
repaired by editing the comparison.

## Checks, bars and `--mutate=`

### BN: `box_n4` (D side). Fires = the record's R4 FAILS and the command exits 1.

| id | command (from `phase2/nonradial`, env `scripts/env568.sh`) | bar | prediction |
|---|---|---|---|
| BN1 | `thresh565.py parts --track=$R568/hist/c03_down_559.json --alpha=1.1344 --box=yes --record-in=$R568/inputs/star_c03_1.1344.json --mutate=box_n4 --out=$R568/runs/star_c03_1.1344__m_box_n4.json` | R4 FAILS (exit 1) | fires; max step 1.107 as #565's `thresh565_boxn4.py` record; box counts and max steps equal #565's record (BX) |
| BN2 | `compact_polar_touch551_cls.py star --alpha=1.2000 --record-in=$R568/inputs/star_1.2000.json --parts=box --tols=1e-10 --mutate=box_n4 --out=$R568/runs/star_1.2000_box_n4.json` | R4 FAILS (exit 1) | fires, max step above pi/3 = 1.047 (no number predicted) |
| BN3 | `gzero558_cls.py star --key=U0 --record-in=$R568/inputs/star_1.0771.json --parts=box --mutate=box_n4 --out=$R568/runs/star_1.0771__m_box_n4.json` | R4 FAILS (exit 1) | fires, max step above pi/3 (no number predicted) |
| BS | `compact_polar_upper552.py synth --mutate=box_n4`; the same with `chain559.py` and `thresh565.py` | S2 FAILS (exit 1) | fires in all three (S2: the planted sign at |Re p| >= 1e-11) |
| BX | the BN1 record against `inputs/star_c03_1.1344__m_box_n4.json` (#565) | `count`, `n`, `max_step`, `passes`, `dmin`, `W` equal | equal (the same code path); the two runs share all code, so this checks the move of the code, not the mutation |

BN1 to BN3 are run on the stored root of the star (`--record-in`), as #565, #558 and #551 ran `box_coarse`; no root, variants or ring is recomputed
(`--parts=box`; BN1's `parts` with `--box=yes` recomputes only the box part under `--mutate`). The nominal R4 passes at all three anchors (stored
records). A mutation that fires only where the nominal also fails would not count; the nominal R4 of each stored record is read and printed with
each result. If any of BN1 to BN3 or BS does not fire, that is the result: no `n0` is then changed to make it fire.

### EM: the energy mutations at the star E job. Fires = the named check FAILS and the job exits 1.

`mut568_energy.py --key=KEY [--mutate=M] [--e1=BAR|off] [--settled=BAR]` runs `chain559_energy`'s flow (`gzero558_energy` of #557's
`energy557_real` at the star) with two more checks in the exit status:

* **E1** (the golden rule, #558's README E1 and `GOLDEN_BAR`, 0.05): E < 0 and |ratio - 1| <= 0.05, ratio = Re s predicted / Re s of the S pole,
  predicted = -4 L_out / (2 E). Applies at a star whose C-S is resolved (every c03 star); `--e1=off` at one where it is not (G0), as #558 reads it.
* **SETTLED** (#557's A1, now in the exit status): `E_spread_rel` <= 0.10, the peak-to-peak of E(<R) at R_E + (-3, 0, 3, 6) over |E|. The job also prints
  the reading against 0.01 (report only). See D3.

| id | mutation | named check | prediction at c03 1.1281 |
|---|---|---|---|
| EM1 | `noBW` (L_e = L_out, the golden rule's factor 4 dropped) | E1 | ratio 0.2500, E1 FAILS, exit 1 |
| EM2 | `Ecut3` (E read at r_edge + 3, not r_edge + max(12, ln(1e3)/(2 kappa))) | SETTLED | spread 0.1096 (stored), FAILS the bar 0.10, exit 1 (margin 10 %); E1 passes (ratio 1.0295) |
| EM3 | `drop_H0F` (the H0-F cross term of the energy dropped) | retired from the star list | `mut568_energy.py --mutate=drop_H0F` exits 3 with the reason; see D4 |
| EM4 | `drop_H0F` at the low-sigma real modes of #557 | E1 (`energy557_real.py --e1=0.05`) | 130l2n1: ratio 2.0952, exit 1; 130l3n1: 1.1273, exit 1; 110l2n1: 1.0622, exit 1. Nominal at the same three: 1.0023, 1.0070, 1.0079, exit 0 |
| EM5 | `swapab c2 noH0p noi csign` (already fire) | E0 (`ok_checks`: R0, R1, R2, RM) | exit 1 each, unchanged |
| EM0 | nominal | all | exit 0 at 1.1281 (E1 ratio 1.0000, spread 9.1e-4) |

Prediction numbers come from the stored records of I565 (`runs/E_c03_1.1281*.json`, `ENERGY.md`) and I557 (`real/*`), read before this file. At
1.1344 the stored Ecut3 spread is 0.0994 and at #558's U1 0.1533. Not run again for the bar of record; one run at 1.1344 for Ecut3 (EM6, below) shows
what each bar does there.

### EG: exit codes at 1.1281 (the rerun the issue asks for)

`mut568_energy.py --key=c03_1.1281` nominal and each of the eight mutations (the nine rows of EM above), exit codes printed in a table by
`scripts/exit_table.py` from `done/*.rc`: expected 0 / 1 (swapab) / 1 (c2) / 1 (noH0p) / 1 (noi) / 1 (csign) / 3 (drop_H0F, refused) / 1 (Ecut3) / 1 (noBW).
Reference exit codes with `chain559_energy.py` (no bars, the E job of #565): nominal 0, swapab 1, c2 1, noH0p 1, noi 1, csign 1, drop_H0F 0, Ecut3 0, noBW 0.

EM6 (reported, not an acceptance): `mut568_energy.py --key=c03_1.1344` nominal, `--mutate=Ecut3` and `--mutate=noBW`. Stored: spread 0.0994 (Ecut3), 2.9e-5 (nominal);
ratio 0.2500 (noBW). Predicted: nominal exit 0; Ecut3 exit 0 (SETTLED passes at 0.10, silent; reads FAIL against 0.01 in the report line); noBW exit 1 (E1).

## Decisions (made before any run of record; the data they use were seen in #565's records)

* **D1** `box_n4` uses n0 = 4 and `max_dphi` 3.0, nothing else. n0 = 4 halves the base grid (#565's A3: base steps pi/2 > pi/3 in a tiny box), the case R4's step bound is meant to see.
  It was found and run in #565 (A3, `thresh565_boxn4.py`); this task moves it into the standard set and runs it at two more anchors.
* **D2** E1 enters the E job through `mut568_energy.py` and `--e1`, off by default in `energy557_real.py`, so no past nominal output or exit code changes
  (A0). The E job of #567 is `mut568_energy.py`.
* **D3** the settled bar of record is #557's A1, 0.10, unchanged. The job prints the reading against 0.01 beside it, report only. Stored spreads: nominal at most
  9.1e-4 over the 13 nominal star records of I558, I559 and I565 (c03 1.1281 to 1.1500, c04 1.2469, 1.3000, 1.3031, G0, U0, U1, U2); Ecut3 0.1096 (c03 1.1281),
  0.0994 (c03 1.1344), 0.1533 (U1). 0.10 fires at 1.1281 and U1 but is silent at 1.1344 (margin 0.6 %), so Ecut3 is only conditionally able to fail at
  a star; 0.01 would fire at all three with a factor 10 either side. That bar would be chosen after seeing those numbers and is not an independent test,
  so it is a proposal (for #567, `--settled=0.01`), not a bar of record. If a nominal star later fails 0.01 the star is examined, not the bar changed.
* **D4** `drop_H0F` is retired from the star E list. At a star (sigma0 >= 0.4) the cross term is 5e-4 of E and the ratio moves 3e-4 (1.0003 at c03 1.1281,
  1.1344, U1), inside every E-job check, so no E-job bar can fail without also failing nominal; it is a sensitivity run, as #557's README says
  ("no criterion"). Its checks: **G1** (`energy557_gate.py --mutate=drop_H0F`, bar 1e-4: max relative residual 0.107 (130l3n1), 0.527 (130l2n1), 1.002 (130l3n3), exit 1;
  nominal 7.8e-8, 9.4e-8, 2.7e-5, exit 0; stored records of I557, not rerun here) and **E1 at the low-sigma modes** (EM4, run here). A mutation that no check of the job can see
  is retired with that written, not kept as an exit-0 run.
* **D5** The summaries (`chain559_summary.py`, `gzero558_summary.py`) are not edited: their "fired by" columns read E0 and E1 from the JSON and stay as the record of
  #558 to #565. The exit codes of `mut568_energy.py` are what #567 reads.

## Acceptance (each can fail)

| id | claim | fails when |
|---|---|---|
| A0 | the 21 nominal outputs after the edit equal those before | `compare_nominal.py` exits 1 |
| A1 | `box_n4` fires (R4, exit 1) at c03 1.1344, 1.2000 and U0 (BN1 to BN3) | any of the three exits 0 |
| A2 | `box_n4` fires in S2 in `upper552`, `chain559` and `thresh565` (BS) | any exits 0 |
| A3 | BN1 equals #565's `box_n4` record (BX) | any field differs |
| A4 | noBW fires E1 and Ecut3 fires SETTLED at 1.1281, each with the other mutation's check passing (EM1, EM2) | the named check passes, or exit 0 |
| A5 | `mut568_energy.py` nominal at 1.1281 exits 0 and prints the same first line as `chain559_energy.py` (EM0) | exit 1, or the line differs |
| A6 | drop_H0F is refused by `mut568_energy.py` (exit 3) and fires E1 at the three low-sigma modes while the nominal passes there (EM3, EM4) | any differs |
| A7 | the five older E mutations still exit 1 (EM5) | any exits 0 |

Not claimed: that the bars catch other mutations, that 0.01 is the right settled bar for a star not yet run, or anything about the physics of the stars.

## Jobs and budget

`lists/A.txt` (BN1 to BN3: the three `box_n4` star runs, about 11 + 4 + 12 min) and `lists/B.txt` (BS: the three synth runs; EG: the nine `mut568_energy.py` runs at c03_1.1281;
EM6: three runs at c03_1.1344; EM4: `energy557_real.py --e1=0.05` nominal and `--mutate=drop_H0F` at 130l2n1, 130l3n1, 110l2n1). `scripts/launch_I568.sh LIST` is
I565's queue worker (name|command lines, `done/<name>.rc`, a log is never overwritten, a job starts only while the 1-minute load is below 4, nice 10, one BLAS thread,
`systemd-run --user --unit=nm-i568-<list>`); two workers (one per list) at most. The 3 h cap counts job time in `queue.log` (`scripts/compute_used.py`) and the
worker starts no job at 3.0 h or more. Nothing is stopped on memory. No replicate reruns beyond A0 (before and after). `scripts/exit_table.py` prints the exit codes of
`done/E_*.rc` and `done/R_*.rc` against the predictions above and exits 1 on any mismatch.

## Amendments

1. 2026-12-16 10:58, before any run of record, after `nominal.sh after` (all code edits done except the note `mut568.md`). The first `compare_nominal.py` pass
   reported one difference: `E_real_130l3n1_Ecut3.out` differs in the final wall-clock field of the line (`0s` against `1s`). The nominal output of #557's `energy557_real.py`
   ends with `%.0fs`, so no two runs are byte-equal on that field. A0 is amended: in `.out` files the wall-clock field `  <n>s` at the end of a line is masked
   (`TIMING` in `compare_nominal.py`); every other byte is compared. The raw diff is kept in `nominal/diff_raw_before_after.txt`. The mask does not touch any number
   or the exit status; `box_dump.out` has no timing field and is `cmp`-identical. With the mask: 75 files compared, 0 differ; `--selftest` still reports both planted changes.
2. 2026-12-16 11:09, after BN1 (fired, R4 FAILS, equal to #565's record) and the E jobs, before BN2b. BN2 exited 2 in under a second: `compact_polar_touch551_cls.py` requires
   `CP_SNAP` = `<folder>/stars551/snap` and the launcher exports `stars559/snap` (a staging error of this folder; no code ran). `logs/BN2_1.2000.log` and `done/BN2_1.2000.rc`
   stay. The same command is run as `BN2b_1.2000` (list `C.txt`) with `env CP_SNAP=$R568/stars551/snap`. The bar and the prediction of BN2 are unchanged. BN3 sets its own `CP_SNAP`
   (`gzero558_lib`) and is not affected.
3. 2026-12-16 11:25, after the last run. The results are in REPORT.md. No bar, prediction or `--mutate=` was changed after data; the only amendments are 1 and 2 above.
