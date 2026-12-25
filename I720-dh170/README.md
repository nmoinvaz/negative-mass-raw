# I720-dh170: the floor A per BLAS kernel at (5, 1000) and (6, 1000), base, on OpenBLAS Haswell and Nehalem (floor-run, one thread each)

Machine: dh170-fedora (Intel Core i7-7700, 4 cores / 8 threads, AVX2, no AVX-512), Fedora, python 3.14.10, numpy 2.5.4, scipy 1.18.1. Issue: https://github.com/nmoinvaz/negative-mass/issues/720.
Code: branch wip/i720-floor-blas, commit 4545d8ea (design 4545d8ea, section "#720: the floor A per BLAS" of phase2/nonradial/taylor_drift.md), `taylor_drift.py floor-cplanes` and `floor-run --record-blas`.
Crate binary taylor_polar sha256 6addb81abba53a4f86c4c137f99953da5b1ea048f58049a5cb7b8db390e481ed. Inputs: I271-negative-mass-sprite2/{crate_star_steps.jsonl,crate_jtable_l5.jsonl,crate_jtable_l6.jsonl}.

Folders:
- repro/: (5, 1000, base, e = 0) with OPENBLAS_CORETYPE unset (the default kernel here, Haswell), against #686's stored record (I686-negative-mass-sprite1/repro). Run first.
- hsw_l5/, hsw_l6/: e = 0 .. 23, OPENBLAS_CORETYPE=Haswell. nhm_l5/, nhm_l6/: e = 0 .. 23, OPENBLAS_CORETYPE=Nehalem.
  Each holds cplanes_l{l}_g1000_base.json (one `floor-cplanes` per l, copied into the other folders of that l), floor_l{l}_g1000_base_e{e}.jsonl and its sidecar floor_..._e{e}.blas.json.
- logs/: the per-job logs, `run_*.sh` the launchers (systemd-run --user, units nm-i720-*), numpy_show_runtime_*.txt the runtime report under each kernel.
Stored-#114 run, graph and its script are added here at the end.
