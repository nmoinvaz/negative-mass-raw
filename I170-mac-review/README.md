# I170-mac-review: the coordinator's review of #170 (reruns on a second machine and a hand check of the sign)

Machine: the coordinator's Mac. Issue: https://github.com/nmoinvaz/negative-mass/issues/170. Runs read: `I170-rpi5` (82a781dd).

- `rerun_checks.txt`: `planar_equal_limits.py --no-controls` (wip/i170-planar-equal-limits 5e513a0), 25 of 25; `rerun_P7P8.txt`:
  `--no-controls --only=P7,P8`, 7 of 7. Every check line equals rpi5's run_02 and run_03 apart from rounding-level numbers
  (P1.value 3.642e-14 against 3.553e-14, P2.order 16.16 against 16.15); P7.spread 8.698e-12 and P8.band 3.681e-12 are identical.
- The sign correction of `planar_closure.md` §3, checked by hand at τ = 0: on S₀, p_s = −1/√2, q_s = +1/√2, ṗ = q̇ = 1/√2, σ = 0, so
  A = e^σ √(−2 p_s q_s) = 1 while p_s/ṗ = −1, hence A = −p_s/ṗ; and p_τ q_s − p_s q_τ = 1/2 + 1/2 = +1 = +A e^{−2σ}. Both signs are as
  #170 says.
