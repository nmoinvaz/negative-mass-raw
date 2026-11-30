# I481-dh610: G's trapped mass at h = 0.005 on X = 60, below the X = 30 square's reach (#481)

Machine: dh610-fedora (Fedora, i7-12700, 20 threads shared with choptuik-large-d, 62 GB). Issue: https://github.com/nmoinvaz/negative-mass/issues/481
Code: branch `wip/i481-x60-h005` of nmoinvaz/negative-mass, `notes/wormhole_evolution/settled_mass_prompt_x60h005.py` (2702994). It imports #394's
`settled_mass_prompt_x60.py` and #396's `settled_mass_prompt_gap.py` unchanged (and through them #382's `settled_mass_prompt_fate.py` and #381's
`settled_mass_prompt_late.py`), worktree `~/Source/negative-mass-i481` (from main bdbc02d), venv `~/Source/negative-mass-venv314`. Written before any X = 60 record at
h = 0.005 was read. Development (h = 0.02, B = 0.2) and planted records are read; they carry no result.

## Question

#470 (I470-win): at h = 0.005 the X = 30 square stops #396's series at d = 6.9e-13 (B = 0.175) and 2.2e-11 (B = 0.2), because below that the last trapped stretch
does not end at dead cells (`end` exclusions), as at h = 0.01, where #394 needed X = 60. #481: read h = 0.005 on X = 60 to d = 1e-13 at B = 0.175 and 0.2, apply
#396's test with its bars, and compare with #396's X = 60 series at h = 0.01 (G5) over a common window. Status word: *numerical evidence*.

## What runs (commands from `notes/wormhole_evolution`, `PROMPT_GAP_EXTRA=I481-dh610,I470-win`, `NUMBA_NUM_THREADS=1`, `nice 10`, transient units `nm-i481-*`)

All through `settled_mass_prompt_x60h005.py x60|gap ...`, which installs the memory guard and then runs #394's or #396's `main` unchanged.

| order | step | command (per B) |
|---|---|---|
| 0 | pilot | `gap read --raw=I481-dh610/pilot --B=0.2 --h=0.005 --X=60 --As=0.06761884399369564` under `/usr/bin/time -v`, `RuntimeMaxSec` 3 h |
| 1 | X = 30 input | `root --out=I481-dh610/x30root --B= --h=0.005 --pts=I382-mac/points/B<B>_h0.005.jsonl,I470-win/points/X30_B<B>_h0.005.jsonl --bracket=I470-win/bisect/X30_B<B>_h0.005_fine.json` |
| 2 | X = 60 edge | `x60 bisect --raw=I481-dh610 --B= --h=0.005 --i382=I481-dh610/x30root --tol=1e-10 --fine=1e-14` (tier-1 re-reads, declared bracket, fine bracket) |
| 3 | ladder | `x60 ladder ...` (29 points, d = 10^(-15.5 + k/8) below the X = 60 fine edge) |
| 4 | tier-2 re-reads | `x60 reads ... --tier=all` (every stored X = 30 row on X = 60) |
| 5 | series | `gap read --raw=I481-dh610 --B= --h=0.005 --X=60`, then `gap read ... --fill` |
| 6 | analysis | `analyze --raw=I481-dh610 --i382=I481-dh610/x30root --out=I481-dh610/analysis` |

- Stored X = 30 inputs (read only): `I382-mac` (h = 0.005 points; the edge to 6e-11) and `I470-win` (the fine X = 30 brackets, 7.3e-15 and 9.9e-15, and their 13 points each). The
  `--i382` root merges the two point files (one row per A) and carries I470-win's fine bracket as the X = 30 edge.
- **Pilot first**: one X = 60 point at h = 0.005 nearest the edge (B = 0.2, A = 0.06761884399369564, the RC end of I470-win's X = 30 fine bracket, 5e-15 below the X = 30 edge).
  Wall time and peak memory from `/usr/bin/time -v`. Stop condition 3 h. Two lanes (B = 0.175, 0.2) at once only if the pilot's peak is at most 24 GB (two points and
  choptuik-large-d's 10 to 13 GB fit in 62 GB); otherwise one lane at a time.
- **Memory** (Nathan, 2026-11-08 and the task): at most two X = 60 points at once; the memory guard (`install_guard`) makes a process wait before an evolution until MemAvailable >= 25
  GB (scaled by (N / 12000)^2); nothing is stopped or killed because of memory; `memlog.csv` (sampler unit `nm-i481-memlog`) only reports.
- Every log is kept under `logs/`, a rerun gets a new timestamp. Points, series and profiles are written incrementally; a step resumes where it stopped.

## Definitions (fixed here, all #394's and #396's unless stated)

- Member, labels, edge, distance d = edge - A, the series' inclusion rule (label RC or LTd, `end` = `dead`, d >= 2 bracket widths, d >= d_floor = 1e-13, d <= 1e-2, >= 5 columns),
  M = r_AH / 2, M_max the verdict quantity, S1, M_gap, LIMIT / POWER / LOG / NEITHER, coverage (six decades, two points in each), G1: #396's README (`I396-mac`). Unchanged.
- **Edge at X = 60, h = 0.005**: the midpoint of `bisect/X60_B<B>_h0.005_fine.json` (`edge_of` reads it first through `PROMPT_GAP_EXTRA`); bracket target 1e-14 (the width of #470's X = 30
  brackets). An error bar on the edge is a bracket width, not a rigorous enclosure (#394: the predicate is not monotone below about 1e-14).
- **Common window** (G5X): d >= max(d_lo of the h = 0.01 series, d_lo of the h = 0.005 series); each restricted series goes through #396's `series_test`.
- X = 60 at h = 0.005 is N = 12000 per side; about 22 GB per point (4 x #470's 5.55 GiB).

## Checks and bars (declared before the X = 60 records at h = 0.005; a failed check is a result, never a reason to change the check)

Gate checks make `analyze` exit 1. Supplementary checks print `(supplementary)`. #394's and #396's checks run unchanged and keep their bars (their READMEs).

| id | what | bar | gate | mutation |
|---|---|---|---|---|
| RUNS | every step rc 0; the X = 60 declared bracket <= 1e-10 (K8) and the fine bracket <= 1e-14 (K8f, supplementary; `TOL_FINE` set to 1e-14 in this script), ET on the high end, not ET on the low end | as stated | yes (K8) | `bracket_swap`, `edge_flip` (PX2a, PX2b) |
| K6 | for every re-read the stretches of the X = 60 crossings restricted to the X = 30 reader's range equal the stored X = 30 stretches (the control at h = 0.005; the 28 GB two-size run of #394's `control` is not run) | exact | yes | `filter_off`, `A_shift`, `ray_noise` |
| K7 | every X = 60 record carries X = 60 and N = 12000 | all | yes | `x_as_30` |
| K11, K13 | no X = 60 record is an error; tier 1 holds >= 3 ET, 3 RC, 1 LTd | as #394 | yes | |
| K9 | labels monotone in A (no ET below the first not-ET) | monotone | supp. (fails at roundoff scale at h = 0.01) | |
| SH0 | the X = 60 declared bracket overlaps or lies above the X = 30 one | shift >= -0.5 (w30 + w60) | supp. | `shift_sign` |
| PX2a-c, PX4, PX4b, PX5 | #394's logic checks, unchanged | as #394 | yes | `fate_swap` (PX5), `edge_flip`, `bracket_swap` (PX2a, PX2b), `shift_sign` (PX2a) |
| G0 | #396's planted checks (Schwarzschild r_h = 4, 1, synthetic table, series, rows) at h = 0.01 and 0.005 | as #396 | yes | #396's |
| G1.X60_B<B>_h0.005 | every rerun point has its stored label | all | yes | `lab_flip` (analysis), `rm_sign` (read) |
| G3.X60_B<B>_h0.005 | coverage: span >= 6 decades, >= 2 points in each of the six lowest decades | as #396 | yes | `drop_dec` |
| verdict | #396's test on M_max (S1 <= 0.05 and M_gap >= 0.05: LIMIT; else POWER; else LOG; else NEITHER) | #396's bars | reported | |
| D1.B<B> | the verdict series (included points) reaches d <= 2e-13 (the issue asks for 1e-13; the bar is #470's) | d_lo <= 2e-13 | yes | `depth_x10` |
| G5X.B<B> | h = 0.01 (#396's X = 60 series) and h = 0.005 on the common window: same outcome; M_gap within 0.05 of their mean (POWER: exponents within 0.02); both restricted series meet the coverage; their d_lo within a factor 3 | as stated | yes | `hx_shift` (M_max x 1.2 at the fine h), `h_shift` (#396's, at h = 0.005), `drop_dec`; planted: `win_min`, `no_mgap` |
| G5X396.B<B> | #396's G5 on the two series with their own windows (same outcome; for LIMIT M_gap to 0.05) | as #396 | supp. | `hx_shift` |
| G6H.B<B> | h = 0.005: X = 30 and X = 60 give the same x+ start and M_start (1e-12) of the last stretch at the common A where the X = 30 stretch ends before x+ = 29 | as #396's G6 | supp. | `x60_shift` |
| G7H.B<B> | h = 0.005: X = 30 (I470-win's series) and X = 60 give the same outcome on M_max | same | supp. | `x60_flip` |
| PX481a-d | the new code on planted PS8 series (M = 0.5 - 0.02 ln(d / 1e-9), noise 2e-3, six points per decade): aligned windows pass; windows 5e-13 vs 1e-13 pass after the common-window restriction; a fine series 20 % high fails; D1 passes at 1e-13 and fails at 5e-12 | as stated | yes | `win_min` (PX481b), `no_mgap` (PX481c), `depth_x10` (PX481d) |

G5X adds the M_gap bar to #396's G5 for the LOG case (#396's G5 asks only for the same outcome there); #396's own rule is G5X396, supplementary. Reported with no bar: the
by-decade table of M_max at the two h, the three-decade window slopes of both series, the `end` exclusions, secs and peak memory of every read. G6H and G7H are beyond the issue's
acceptance (they check the X = 60 reads against the X = 30 reads at the common A).

## Mutations: effects measured in development (h = 0.02, B = 0.2; before any X = 60 record at h = 0.005)

Development stand-in: the 26 A of `I394-mac/dev/real_h0.02` read again at X = 30 with the current code (`dev/points/B0.2_h0.02.jsonl`), the X = 30 edge to 5.8e-15 (`fine30`, ends ET | U), the whole
chain above on X = 60 (N = 3000; 71 records, 2 bisection runs, 29 ladder points, 36 + 6 series reads; 6 m 29 s), X = 30 series of 19 rows, and #396's X = 60 h = 0.01 series as the reference h.
`dev_chain.sh`, `dev_analyze.sh`, `dev_mut_reads.sh` (the commands), logs `logs/dev_*`. Unmutated: 28 checks pass, K9 (supplementary) fails as at h = 0.01 (ET at ladder point lad_05).

| `--mutate=` | where | fires (dev) |
|---|---|---|
| none | | nothing but K9 (supplementary) |
| `hx_shift` | `analyze` | G5X.B0.2 (M_gap 0.6717 x 1.2 against 0.6714: relative difference 0.18) |
| `depth_x10` | `analyze`, `planted` | D1.B0.2, PX481d |
| `win_min` | `analyze`, `planted` | PX481b |
| `no_mgap` | `analyze`, `planted` | PX481c |
| `lab_flip` | `analyze` | G1 on all three dev grids |
| `drop_dec` | `analyze` | G3 on all three, G5X.B0.2, G7H.B0.2 (supp.) |
| `x60_shift` | `analyze` | G6H.B0.2 (supp.) |
| `x60_flip` | `analyze` | G7H.B0.2 (supp.) |
| `h_shift` | `analyze` | nothing at h = 0.02 (it scales h = 0.005 rows only); measured on the real series |
| `fate_swap` | `analyze` | PX5 |
| `edge_flip`, `bracket_swap` | `analyze` | PX2a, PX2b |
| `shift_sign` | `analyze` | PX2a, SH0 (supp.) |
| `filter_off`, `A_shift`, `ray_noise` | `x60 reads` (tier 1) then `analyze --parts=x394` | K6 |
| `x_as_30` | same | K7 |
| `filter_i_only` | same | nothing (blind at tier 1, as in #394) |

The effects at h = 0.005 are not recomputed in development. After the real records, the analysis-side mutations are run on them and listed below.

## Development findings (none changes a bar)

- A first stand-in used `I394-mac/dev/real_h0.02`'s stored X = 30 rows as they are (`dev_stale1/`, log `logs/dev_analyze_none_20261129T214636.log`). K6 failed on one RC row (`bise_decl_021`: the restricted
  X = 60 stretch starts at 26.40, the stored X = 30 one at 26.46), and G1 on the X = 30 series read 16 of 17 stretch lists equal. The control on that A with the current code (K1 to K5 true, max |dG| 0.0)
  shows X = 60 equals X = 30 on this machine; the stored row (made on the Mac, 4.7e-13 from the edge) differs from this machine's X = 30 row. The cause is not established (an older reader or another
  machine's roundoff). The stand-in was rebuilt from the same A on this machine (`dev/`); K6 then passes. K6 fails on a row made elsewhere.
- The reader names a profile file `<source folder>_<tag>.npz`; a source folder with a slash fails. Development uses a symlink `I481dev -> I481-dh610/dev` as the `PROMPT_GAP_EXTRA` folder (not committed).

## Amendment 1: after the pilot, before any series record (2026-11-29)

The pilot (`pilot/`, `logs/pilot_B0.2_h0.005_20261129T215834.*`): B = 0.2, A = 0.06761884399369564, X = 60, h = 0.005, exit 0, wall 62.7 s (evolve 49 s), peak RSS 22 835 740 kB (21.8 GiB),
label ET (end `top`), M start / max / end 0.55587 / 0.55587 / 0.54163. I470-win stored this A as RC (`reaches`). Its two ends and B = 0.175's two were rerun on X = 30 on this machine (`pilot30/`):

| bracket end (I470-win) | stored | this machine, X = 30 | this machine, X = 60 |
|---|---|---|---|
| B = 0.2, A = 0.06761884399369564 | RC | ET (`reaches`), M_start 0.5558721558683613 | ET (`top`), M_start 0.5558721558683613 |
| B = 0.2, A = 0.06761884399370557 | ET | ET | not run |
| B = 0.175, A = 0.050123330051260684 | RC | RC | not run |
| B = 0.175, A = 0.05012333005126801 | ET | RC | not run |

X = 60 equals X = 30 on this machine to 16 digits where both were run; two of the four stored ends do not reproduce here, in opposite directions: the edge at 1e-14 is machine dependent (roundoff), as
#394's K9 found at one machine. Consequences, declared here before any series record:

- The X = 30 input is built on this machine: `fine30` from I382's bracket (`--fine=1e-14`), `x30` (#394's `standin`, the member at X = 30) at every A of I382's rows, `root` from those rows and this machine's
  fine bracket. K6 (gate, unchanged bar, exact) then compares X = 60 with X = 30 rows of the same machine. The first root (I382 and I470-win rows, the other machines') is kept as `x30root_i382_i470_other_machines/`.
  The stored rows are compared with this machine's by `xm` (report: label and stretch list at the same A, by distance to the edge; no bar, so no mutation).
- G6H and G7H (supplementary) compare this machine's X = 60 with I470-win's X = 30 series, made on another machine; a difference near the edge may be that.
- The pilot's peak is below 24 GB: two lanes (B = 0.175 and 0.2). Pilot wall 63 s for an ET point; the lanes' estimate is about 200 X = 60 evolutions per B.
- The lane script is `run_lane.sh` (fine30, x30, root, xm, bisect, ladder, reads, read60, fill60), the driver at 426aad6 adds `x30` and `xm` (2702994 is the commit named at the top).

## Run history (written after the records; nothing above was changed)

Two lanes, `run_lane.sh <B>` as transient units `nm-i481-lane0.175` and `nm-i481-lane0.2` (Nice 10, one process each, `NUMBA_NUM_THREADS=1`), started 2026-11-29 22:03:35 PST, every step rc 0
(`logs/lane_B<B>_status.txt`), done 2026-11-30 00:48:18 (B = 0.175) and 00:50:50 (B = 0.2), 2 h 44 m and 2 h 47 m:

| step | B = 0.175 | B = 0.2 |
|---|---|---|
| fine30 (X = 30 edge to 1e-14) | 3 m 09 s | 3 m 19 s |
| x30 (X = 30 re-read of I382's A) | 16 m 54 s | 17 m 17 s |
| root, xm | 0 s | 0 s |
| bisect (X = 60) | 6 m 46 s | 6 m 49 s |
| ladder (29 points) | 26 m 08 s | 26 m 27 s |
| reads (tier all) | 1 h 09 m 35 s | 1 h 11 m 00 s |
| read60 (series) | 41 m 25 s | 41 m 04 s |
| fill60 | 46 s | 1 m 19 s |

X = 60 records 118 and 120, series reads 58 and 60 (52 and 54 included, 6 and 6 cut by d_floor, none by `end`). Cost per X = 60 point: median 50 s per record, 34 s per series read, peak RSS
22.35 GB (21.82 GiB), unit cgroup peak 23.4 GB; the pilot's 62.7 s and 22.84 GB agree (`settled_mass_prompt_x60h005_detail_output.txt` in the code branch, command `detail`).

**Analysis of record**: `logs/analyze_real_20261130T005217.log` (exit 0; `analysis/analysis_real.json`, `analysis481_real.json`), code 426aad6 at the time, 91 pass, 4 FAIL, all four supplementary:

- K9 at both B (as at h = 0.01): the ET records below the first not-ET record are within 3.2 (B = 0.175: lad_06, lad_14, lad_15) and 1.0 (B = 0.2: lad_01, 02, 04, 05, 10, 12) bracket
  widths of the edge, at d = 1.8e-15 to 2.4e-14 and 4.2e-16 to 1.0e-14: roundoff scale, below d_floor, none in a series.
- G6H at both B: 17 of 40 and 21 of 39 common A equal to 1e-12. Every differing row has its X = 30 side stored by another machine (I382 on the Mac, I470-win); the relative difference of M_start
  falls with d: at most 2.3e-4 in the 1e-12 decade, 2.7e-8 in the 1e-8 decade, 9.9e-10 in the 1e-6 decade, 6.9e-11 in the 1e-5 decade and about 1e-12 from 1e-4 up. Amendment 1 declared this possibility; the same-machine control K6 passes (89 of 89 and 91 of 91 stretch lists exactly
  equal). That the other machine's roundoff is the cause of G6H is consistent with `xm` (this machine's X = 30 rows differ from the stored ones in label or stretch list at 9 of 84 and 10 of 90
  common A, out to d = 1.1e-9 and 3.3e-9) and with G1 (stored X = 30 rows: 0 of 9 and 0 of 8 crossings bit equal when rerun here); it was not tested by reading X = 30 here with the series reader.
- Edges: this machine's X = 30 bracket midpoint minus I470-win's: +6.599e-14 (B = 0.175, 9 bracket widths), -9.936e-15 (B = 0.2, 1 width). The X = 60 bracket equals this machine's X = 30
  bracket (SH0: shift 0.000, unresolved at the 7.3e-15 and 9.9e-15 widths).

**Mutations on the real data** (analysis side, `real_mutations.sh`, logs `logs/real_analyze_<mutation>_20261130T005443.log`, summary `logs/real_mutations_summary_20261130T005443.txt`; the
unmutated run's four supplementary failures are in every line and not listed):

| `--mutate=` | fires on the real data | differs from the table above |
|---|---|---|
| `hx_shift` | G5X.B0.175, G5X.B0.2 (M_gap 0.7208 against 0.6007 and 0.8067 against 0.6714: relative difference 0.18) | G5X396 does not fire (#396's G5 asks only the same outcome for LOG; it stays LOG) |
| `h_shift` | G5X.B0.175, G5X.B0.2, G5.B0.155 (#396's) | measured now (nothing at h = 0.02) |
| `depth_x10` | D1.B0.175, D1.B0.2, PX481d | as in development |
| `win_min` | PX481b | as in development (G5X itself does not fire: the two windows are equal) |
| `no_mgap` | PX481c | as in development |
| `lab_flip` | G1 on all ten grids | as in development (three) |
| `drop_dec` | G3 on all ten grids, G5.B0.2, G7.B0.2 (#396's), G5X.B0.175, G5X.B0.2 | G7H does not fire (it fired at h = 0.02) |
| `x60_shift` | G6.B0.175, G6.B0.2 (#396's, gate) | G6H cannot show it: it fails unmutated |
| `x60_flip` | G7.B0.175, G7.B0.2 (#396's), G7H.B0.175, G7H.B0.2 | as in development |
| `fate_swap` | PX5 | as in development |
| `edge_flip`, `bracket_swap` | PX2a, PX2b | as in development |
| `shift_sign` | PX2a | SH0 does not fire: the measured shift is 0 (nothing to flip); it fired at h = 0.02 |

Reading mutation `rm_sign` (#381's reader, the sign of r_- flipped) on real X = 60 points, B = 0.2 (`mut_rm_sign/`, logs `logs/real_rm_sign_20261130T005443.log`, `logs/real_rm_sign_ltd_20261130T010142.log`;
the real series and profiles untouched): the three deepest RC points (lad_20, 21, 22, d = 1.0e-13 to 1.8e-13) keep label RC and none of their stretch lists equals the stored one (0 of 3), so G1 as
gated (labels) does not fire on them; the two LTd points (A = 0.06760233484952194 and 0.06690415990909582, d = 1.65e-5 and 7.1e-4, stored LTd in the series) read U. G1 compares labels, so it fires on
LTd, as in #396 (17 LTd and 9 RC became U at X = 30). The `--As` path does not pair a row with its stored label (`same_label` is None for the two); the comparison is by A.

**Disagreements with the text above, reported and not fixed:**

- The checks table lists `hx_shift` as a mutation of G5X396; it does not fire it (row 1 above). The development table (declared before) lists G5X only.
- The first `rm_sign` call used `--raw=I481-dh610/mut_rm_sign`, a relative path, and wrote `notes/wormhole_evolution/I481-dh610/mut_rm_sign/` in the code worktree (untracked, never committed); it was
  moved here as `mut_rm_sign/`. The second call used an absolute path.
- M_max steps by 0.015 (0.5263 to 0.5415 at d = 4.47e-6, B = 0.175; 0.5404 to 0.5558 at 1.65e-5, B = 0.2) at the RC | LTd flip, at the same d at both h, as #396's caveat 1 states for X = 30 and X = 60 at
  h = 0.01; the by-decade table's -0.0152 at 1e-6 (B = 0.175) and `dM_vs_d_x60_h.svg`'s largest points are interpolation across it (`detail` prints the steps). Both flips lie above the six-decade window of
  every test.

**Memory** (`memsample.sh`, `memlog.csv`, 347 samples every 30 s, 21:58:34 to 00:51:45; a watcher only reports): minimum MemAvailable 4.99 GB at 00:20:43 (22 samples under 25 GB, one under 10 GB),
swap peak 4.3 GB at 00:22:13, this issue's processes at most 39.5 GB RSS together (23:00:38). At about 00:21 choptuik-large-d's `form_s.py` held 19.3 GB RSS (`ps`) beside the two lanes' 4.9 GB each, which were then growing toward their 22 GB peaks; the guard (25 GB
before an X = 60 point starts) checks MemAvailable only at the start, so it cannot see the growth of a point already running: two lanes and a 19 GB neighbor came within 5 GB of the limit.
No OOM event in the kernel log (`journalctl -k`), nothing stopped or killed. Claude Code ended my first background waiter at that time (low memory, its own rule); the lanes are separate units and were
not touched. A second waiter (a shell loop, `sleep 300`) was started on the coordinator's message.

**Files**: `points/` (X = 60 records, X = 30 re-reads), `bisect/`, `series/`, `prof/`, `runs/` (crossings and throat tables of every read, G1's stored tables), `x30root/`, `analysis/`, `logs/` (kept, none
overwritten), `memlog.csv`, `mut_rm_sign/`, the graphs `M_vs_d_x60_h.svg` and `dM_vs_d_x60_h.svg` (`graph_x60h005.py`, vendored `data_graphs.py`, table in `logs/graph_x60h005_*.log`; the newest log
is the figure's), the commands `run_lane.sh`, `real_mutations.sh`, `dev_*.sh`, `memsample.sh`.
