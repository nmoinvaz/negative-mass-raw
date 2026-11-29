# I432-win: the D = 5 small-B pairs at δ = 1e-10, to test #393's roundoff-offset reading (#432)

Machine: surface-laptop-4 (Windows), runner `negative-mass-win-i285`. Code: `notes/wormhole_evolution/throat_drift_h3.py` on `wip/i393-h3`
713cdf7 (the worktree `C:\Users\nathan\Source\negative-mass-i393` of #393, unchanged; #255's `throat_drift.py`). Issue:
https://github.com/nmoinvaz/negative-mass/issues/432.

## Method (coordinator, 2026-11-29, before the runs)

- `throat_drift_h3.py bisect_stall --D=5 --B=<B> --hk=2 --delta=1e-10`: #255's bisection at h = 0.00177 (hk = 2) with #273's and #392's
  brackets (B = 0: (0, 2e-3); B > 0: #255's rule), then the pair p*ₕ ∓ 1e-10. The bisection is the same code on the same machine as
  #273 and #392 (both ran on this laptop), so its p*ₕ should equal theirs bit for bit; only the pair's δ changes.
- Lanes (`run_lane.ps1 -Lane L -Set A`): 0 = B 0, 1 = B 0.01, 2 = B 0.014; one process each, below-normal priority. About 40 to 60 min
  per job (#393's hk = 3 took 2.6 h; hk = 2 is a quarter of the work). A failed step stops its lane (rc ≠ 0).

## Criteria (declared now; the analysis is the coordinator's)

- RUNS: hi − lo ≤ 1e-12, no stop, both pairs stored; p*ₕ equal to #273's (B = 0.01, 0.014) and #392's (B = 0) stored hk = 2 value.
- #432's acceptance, read with `throat_drift_h3_analyze.py`'s fit r = a + bτ + cτ² + α·odd on t = 8 to 14: |α| < 0.01 at B = 0.01
  (and reported at B = 0 and 0.014), against #393's α = −0.70 (B = 0.01, hk = 2, δ = 1e-12). The mode-removed subtracted speed at
  B = 0.01 within 1e-8 of #393's (4.29226e-5).
