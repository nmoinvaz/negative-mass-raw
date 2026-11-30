# I493-win: G at D = 6, the departure-slope pairs with p*_h bisected on this machine, and B = 0.2 to t = 75 (#493)

Machine: surface-laptop-4 (Windows, 4 cores). Issue: https://github.com/nmoinvaz/negative-mass/issues/493. Code: main bdbc02d or later,
unchanged (#326's `drift_b6_long.py bisect`, #324's `departure_lifetime.py pair --B --bis`), worktree `C:\Users\nathan\Source\negative-mass-i451`.
The analysis is the coordinator's: `python3 departure_slope_b.py --folder=I493-win --tcap=0.2:75` from `notes/wormhole_evolution` (main 4847837 or later).

## Why

#451's pairs used p*_h bisected on dh610 (#228, #326). At the finest h several did not separate on the laptop (fates (−1, −1) and (+1, +1)), and
B = 0.2's had no event by t = 28. `cross_machine_fate.py` (main 4847837) reran on the Mac #228's last points and p*_h ± 1e-11 at B = 0.04,
h = 0.00125: the Mac keeps dh610's fates and the triangle (X = 27, 28) does not change T, while the laptop's p*_h + 1e-11 collapsed. So the
offset is the machine's. Here each threshold whose pairs run on the laptop is bisected on the laptop.

## What runs

| lane | steps |
|---|---|
| 0 | bisect B = 0.04 hk 1, its pairs; bisect B = 0.04 hk 2, its pairs |
| 1 | bisect B = 0.07 hk 2, its pairs; bisect B = 0.2 hk 1, its pairs (t ≤ 75) |
| 2 | pairs B = 0.2 hk 2 (t ≤ 75) from #451's bisection on this machine (`I451-win/runs/bisect_B0.2_hk2`) |

- Bisection: `drift_b6_long.py bisect --B=B --hk=K --out=runs\bisect --resume=resume\D6_B<B>_h<h>.jsonl --tol=1e-12`, with `--capm=0,0` at
  B = 0.04 and 0.07, so each run's triangle is the job's own (14 + ln(1/(hi − lo))/W, as #228 ran them); B = 0.2 keeps #326's cap model.
- `resume\*.jsonl`: the points of #228's and #326's bisections farther than 1e-9 from their p*_h (`python3 make_resume493.py`, run on the Mac;
  22 to 27 points kept per bisection, nearest 1.1e-9 to 2.0e-9). The offsets seen are 1e-12 to 1e-11, so these fates cannot depend on the
  machine; every run within 1e-9 of p*_h is made here.
- Pairs: `departure_lifetime.py pair --D=6 --hk=K --delta=δ --tcap=X --B=B --bis=DIR --out=runs\pairs`, δ = 1e-11 and 1e-12, X = 28
  (B = 0.04, 0.07) and 75 (B = 0.2; #451's bisection ran to T = 66.35 at 4.2e-13 from p*_h).
- B = 0.07 at hk 1 is not rerun: #451's pairs there separated at both δ on #228's p*_h.
- Estimate: lane 0 about 1 h, lane 1 about 2 h, lane 2 about 1.5 h (from #451's step times). Cap 4 h per step.

## Criteria (declared by the coordinator before the runs, 2026-11-30)

- RUNS: every step rc 0; each bisection here reaches hi − lo ≤ 1e-12, not stopped, with its final lo and hi run on this machine (not taken
  from `resume`); every pair has fates (−1, +1) with both events inside its t ≤ X.
- XS (one machine is self-consistent): every #451 run (`I451-win/runs/pairs`) at a (B, h) bisected here has the fate the new bracket gives it,
  −1 at or below lo and +1 at or above hi (runs without an event are not compared). It predicts the laptop's p*_h at B = 0.04 hk 1 below
  #228's − 1e-12, at B = 0.04 hk 2 above #228's + 1e-11, and at B = 0.07 hk 2 between #228's + 1e-12 and + 1e-11.
- SLOPE (#451's): in each window of two decades of each (B, h), |slope / model − 1| ≤ 0.02 for r_th/(W − ṙ) (REL) and r_th/W (ABS), read with
  #324's reader unchanged.
- XM (reported): each p*_h here minus #228's or #326's.
Controls: `--mutate=memo_ends` fails RUNS for each bisection, `--mutate=xs_flip` fails XS, `--mutate=w_scale` fails SLOPE and #324's PLR
(each tested on the Mac on stored folders before the runs). The runner reports numbers only.

## Run history

Launched 2026-11-30 00:26:45 (local time, surface-laptop-4) through WMI, one `conhost.exe --headless powershell.exe -File run_lane.ps1 -Lane L`
per lane; below-normal priority, one thread per step.

| lane | conhost pid | lane powershell pid | keepawake pid |
|---|---|---|---|
| 0 | 21368 | 23176 | 9796 |
| 1 | 24604 | 8456 | 14924 |
| 2 | 23632 | 19812 | 22640 |

`memsample.ps1` pid 23256. The machine had no other python load at launch (19.5 GiB free). The numbers by step are in `tables.md`
(`table493.py`, run after the last lane ended).
