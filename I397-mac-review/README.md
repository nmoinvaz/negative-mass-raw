# I397-mac-review: the coordinator's review of #411 and #397 (G's ET edge at h = 0.0025)

Machine: MacBook Air M5. Issues: https://github.com/nmoinvaz/negative-mass/issues/411 and /397. Branch `wip/i397-edge0025` at 5f8c926, raw
`I397-dh610` at aab42fc8.

## Independent check (criteria declared before it ran, 2026-11-30)

`notes/wormhole_evolution/settled_mass_prompt_edge0025_ind.py` (main), plain Python, none of #395's, #410's or #411's code. From the stored
records only: `I397-dh610/edge/B<B>_h0.0025.json` (a_et, a_non, ps, status), `I397-dh610/gains/*.jsonl` (T at p*_h -/+ 1e-6, 1e-8), and
#382's bisections `I382-mac/bisect/B<B>_h<h>_dn_et.json` (lo, hi and p*_h, as the issue's e(0.005), e(0.01)).
- REC: e = ((a_et + a_non)/2)/ps - 1 and w = |a_et - a_non|/ps equal the records' e and w_rel to 1e-12; status ok and w <= 2e-9 in all six cells.
- DET: the detached cells (e < -2w) among B = 0.155 ... 0.158 are exactly 0.157 and 0.158, so the edge leaves p*_h in (0.156, 0.157), #286's
  stall end at h = 0.0025.
- CLS: gains g- = T(-1e-8) - T(-1e-6), g+ = T(+1e-8) - T(+1e-6); class stall iff both >= 2; stall exactly where the edge is at p*_h.
- E3: |e(0.0025) - e(0.005)| < |e(0.005) - e(0.01)| at B = 0.175 and 0.2.
- Mutation `swap_det` (the 0.156 and 0.157 records exchanged): DET fails.
Shared with #411/#397: the stored records and the declared definitions, not the code.

## Result (2026-11-30)

- Rerun of `settled_mass_prompt_edge0025.py analyze` on the Mac: all 78 check lines equal to the record (its extra lines are the mutation runs
  of `run_output.sh`), exit 0.
- Independent check (`settled_mass_prompt_edge0025_ind_output.txt` on main): REC, DET, CLS and E3 pass; `swap_det` fails DET (and CLS).
