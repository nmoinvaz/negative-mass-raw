# I515-win: phantom pulses narrower than the hole (#515)

Machine: surface-laptop-4 (Windows, 4 cores). Issue: https://github.com/nmoinvaz/negative-mass/issues/515. Code: main 8a1a7d7 or later,
`notes/wormhole_evolution/bh_phantom_endstate.py` (the coordinator's), worktree `C:\Users\nathan\Source\negative-mass-i515`. Thresholds
p*_h from `I40-dh610` (read only). Kit by the coordinator; the coordinator does the analysis
(`python3 bh_phantom_endstate.py analyze515 --raw=<this folder>`).

## Why

#513 found that no phantom pulse of width 0.4 up to C = 0.5 (E = −3.95 against a hole of mass 0.59) removes the horizon; a strong pulse is
mostly not absorbed, and the hole's least radius stays at 0.07 to 0.10. Hayward & Koyama 2004 open a wormhole with impulsive phantom null
dust of zero width. This kit narrows the pulse: w3 = 0.2, 0.1, 0.05, each at four phantom energies E = −0.3, −0.6, −1.2, −2.4 and one
normal control E = +0.6.

## What runs

| width w3 | phantom C (E = −0.3, −0.6, −1.2, −2.4) | normal C (E = +0.6) | h | rcut 0.01, 0.005 repeats |
|---|---|---|---|---|
| 0.2 | 0.101, 0.143, 0.202, 0.286 | 0.143 | 0.000625, 0.0003125 | C = 0.202, 0.286 at h = 0.0003125 |
| 0.1 | 0.072, 0.101, 0.143, 0.202 | 0.101 | 0.000625, 0.0003125 | C = 0.143, 0.202 at h = 0.0003125 |
| 0.05 | 0.051, 0.072, 0.101, 0.143 | 0.072 | 0.0003125, 0.00015625 | C = 0.101, 0.143 at h = 0.00015625 |

Plus C = 0 at each (w3, h), whose jump of M across the pulse window is subtracted to give each pulse's E. C was chosen from E ∝ C²/w3,
calibrated on the Mac (`energy`: E = −0.1469, −0.2930, −0.5855, −1.1709 at C = 0.1 for w3 = 0.4, 0.2, 0.1, 0.05; −0.1469 equals #508's).
Lane 0: `planted`, the w3 = 0.2 and 0.1 runs, the mutations `hm_coarse`, `row_off`, `cls_flip` (each expected to exit 1). Lanes 1 and 2:
the w3 = 0.05 runs. Laptop times from I513-win: about 0.5 min at h = 0.000625, 2.5 min at 0.0003125, 8 to 10 min at 0.00015625. Each lane
should end within about 70 min. Cap 2 h per step.

## Criteria (declared by the coordinator before the runs, 2026-12-01)

Each run's class at rcut 0.02 is #513's (H, E or U). The final class (`final_class`) adds the cut test where that class is not H, since a
horizon too small for the log slope (b < 0.02) reads like no horizon: **H** if H at rcut 0.02; **E** (no horizon: the escaping rays come
as close to r = 0 as the cut allows) if the escaping rays' least r sits at the cut each time (rcut ≤ r_min ≤ 1.5 rcut for rcut = 0.02,
0.01, 0.005); **S** (a small horizon) if r_min at rcut 0.01 and 0.005 agree within 5 % and r_min ≥ 0.01; **U** otherwise, including a run
without the rcut repeats.

- PL: `planted` exits 0 and each `mut_*` exits 1.
- CTL: C = 0 is H at every (w3, h) with r_min ≥ 0.9.
- NRM: each normal control is H with r_min ≥ r_min(C = 0) − 0.01.
- ENERGY: each pulse's measured E is within 10 % of its target.
- CONV: the class at rcut 0.02 is the same at the two h, and where H, r_min agrees within 2 %.
- RCUT-H: where rcut 0.02 reads H, rcut 0.01 and 0.005 read H with r_min within 2 %.
- RULE: `final_class` reads synthetic inputs as E, S, U and H (a check of the rule's code).
- Reported, not gated: per width, the final class against E; r_min, x+ at r_min, b; for non-H runs, r_min against rcut. If a width
  reads E at some energy, the coordinator files a bisection in E at that width; if every run is H or S, the result is that no pulse down
  to w3 = 0.05 removes the horizon at these energies.
- Analysis mutation: `analyze515 --mutate=rmin_scale` fails CONV.

Development run on the Mac (h = 0.000625, scratch only): w3 = 0.05, C = 0.143 (E = −2.40) reads E at rcut 0.02 (b_near 0.0014, crash
x+ flat at 5.51), but its least r is 0.0200, 0.0193, 0.0193 at rcut 0.02, 0.01, 0.005, so the final class is S: a horizon of least radius
about 0.019 survives. w3 = 0.1, C = 0.202 (E = −2.42) reads U at rcut 0.02 (b 0.008, least r 0.029).

Prior work: Hayward & Koyama 2004 (PRD 70, 101502), `notes/bh_to_wormhole.md`. The runner reports numbers only.

## Run history

(The runner fills this in.)
