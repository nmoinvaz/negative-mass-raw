# I394-mac-review: the coordinator's review of #394 (rerun and an independent check on X = 60)

Machine: the coordinator's Mac. Issue: https://github.com/nmoinvaz/negative-mass/issues/394. Runs read: `I394-mac` (fb3d0d9c).

## The check (declared before it is run)

- `rerun_analyze.txt`, `rerun_report.txt`: `settled_mass_prompt_x60.py analyze` and `report` (wip/i394-edge-x60 aca0d13) from `I394-mac`.
- `ind394.py` is `I382-mac-review/ind382.py` on X = 60 (dn's **numpy** kernel, the own crossing reader, stretch counter and labels;
  rules in `I382-mac-review/README.md`; ET needs the curve to reach x⁻ or x⁺ ≥ X − 1 = 59) at four of #394's X = 60 records at B = 0.2,
  h = 0.01, picked by A:
  - gated: the declared bracket's ends, A = 0.06763193316262996 (ET) and 0.06763193308124113 (RC), 8.1e-11 apart;
  - reported only: A = 0.0676319331457026 (ET) and 0.06763193314570543 (RC, second stretch from x⁺ = 31.18), 2.8e-15 apart, where
    #394 reports the labels interleaving at roundoff scale; dn's two kernels differ by about 1e-11 in r₋ (I381-mac-review), so these
    may differ.
- Criteria IND1 (label equal) and IND2 (stretch ends and last x⁺ within 0.03) at the two gated points. One process at a time (about
  7 GB each).
