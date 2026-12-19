# I46-rpi5: outcome map of regular-centre normal plus ghost data in 1+1 spherical collapse (#46)

Machine: rpi5-ubuntu (Raspberry Pi 5, aarch64, 4 cores, shared with choptuik-large-d), at most 3 processes while
choptuik-large-d is idle and 1 otherwise, nice 10, `OMP_NUM_THREADS=1`.
Issue: https://github.com/nmoinvaz/negative-mass/issues/46
Python: `~/Source/negative-mass-venv314/bin/python`. Code and design: `notes/ghost_admixture/` of branch
`wip/i46-outcome-map` of this project's repository (design `outcome_map.md`, driver and classifier `omap.py`, solver
`admix.py` unchanged from #45, checks `check_omap.py`).

Written 2026-12-18, before the first run of record. The design is pushed first (its commit hash is in the issue).

## Layout

```
I46-rpi5/
  README.md        this file
  dev/             coarse-dx scans that fixed the grid (none is a run of record), launcher scripts, logs
    B*_dx2e-3.*    scan at dx = 2e-3, B = 0 ... 2, classifier of commit e995482 (readable-snapshot rule)
    v1_nofiller/   first scan at B = 0 ... 1.0 with the classifier before the readable-snapshot rule; superseded
    cfl_probe/     12 points at dx = 2e-3 at CFL 0.15, 0.3, 0.45 (cflprobe.py, cfl_probe_dx2e-3.txt)
    controls_dev/  K1-K5 and their mutations at dx = 2e-3 (K3 at 2e-4), run while the controls were being fixed
      k1v2/        K1 as fixed in commit fa4cd34 (k1.log passes; k1_ghostsign_ham.log fails)
      v1_stale/    K1 as first written (compared bisection pairs): fails on plain data at B = 0.5, B = 2
      v2_stale/    K1 with T++ bound 1e-8 at every point: fails at B = 1 (1.76e-8, 2.7e-5 from the edge)
      k2*.log k3*.log k5*.log   K2, K3 (plain, ham_coeff, lapse_coeff), K5 (plain and ghostsign_ham)
  pilot/           the pilot of outcome_map.md section 8: B = 2.0 at p = 0.48125, 0.6125, 0.61875, dx = 1e-4, one process each
    launch_pilot.sh, pilot.log (start and end times), B2_p*_dx1e-4.jsonl, .out, .rc
    result: elapsed 203 s (p = 0.48125, F5, status 0, t_end), 188 s (0.6125, D), 130 s (0.61875, H, status 2); rc 0 for all
    three; slowest 203 s is under the 300 s stop, so the pair of record is (dx_c, dx_f) = (2e-4, 1e-4)
  map/             the map of record at dx = 2e-4 and 1e-4 (launched 2026-12-18 23:54, last job ended 2026-12-19 07:00)
    launch_map_gated.sh, jobs.txt, list_all.txt, queue.log, done/*.rc (24 jobs, all rc 0), no STOP_W
    B<B>_dx<dx>.jsonl one per job (the evaluations of record, 1594 lines with the headers), .log per job
    post/          checks and reports run after the map: k3map_*.log (K3 a), hc_map.log (K5 on the 24 files, 22 pass, 2 fail),
                   hccond_*.txt (K5's post hoc reading), map_report.txt (omap_map.py map), selftest_plain.txt (rc 0),
                   selftest_shift.txt and selftest_tol_x100.txt (rc 1, as the mutations must), cfl_shiftB.txt (the CFL
                   comparison with --mutate=shiftB: rc 1, 4 F points move, 33 differ)
    cfl/           the CFL reruns (omap_map.py cflplan): jobs.txt, list_cfl.txt, launch_cfl_gated.sh, queue.log, worker*.out,
                   done/*.rc (48 jobs, all rc 0, no STOP_W), B<B>_dx<dx>_cfl<c>.jsonl and .log per job (274 evaluations),
                   run 2026-12-19 07:04 to 08:39
  controls/        K1-K5 of record and their mutations, tree 163a0b2 plus the report scripts (code of the checks unchanged since fa4cd34)
    launch_controls.sh, launcher.out; <name>.log and <name>.rc per control; k1_dx2e-3/, k1_dx2e-4/, k2_dx2e-4/, k2_dx1e-4/ hold the evolutions
    plain rc 0: k1_dx2e-3, k1_dx2e-4, k2_dx2e-4, k2_dx1e-4, k3, k4, k5
    mutated rc 1 (each fires): k1_dx2e-3_ghostsign_ham, k1_dx2e-4_ghostsign_ham, k2_dx2e-4_ghostsign_ham, k3_ham_coeff,
      k3_lapse_coeff, k4_cls_sign (4 of 16 planted classes missed), k4_cls_status2 (1), k4_cls_filler (2), k5_ghostsign_ham
```

Results (2026-12-19): no W in 1546 evolutions of the map (H 815, D 315, F 361, U 55); 224 of 228 grid points have the same
class at both dx; no F grid point moves with CFL (75 of 75). K5 fails on 2 of 24 map files (B = 2.0). The reading is in
`notes/ghost_admixture/outcome_map.md` section 9 of branch `wip/i46-outcome-map`.
Each jsonl line is one evolution (`cfg`, then `eval` lines). A restart replays finished lines. Memory use is only
reported, nothing is stopped because of it.
