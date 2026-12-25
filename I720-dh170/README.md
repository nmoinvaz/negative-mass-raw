# I720-dh170: the floor A per BLAS kernel at (5, 1000) and (6, 1000), base, on OpenBLAS Haswell and Nehalem (floor-run, one thread each)

Machine: dh170-fedora (Intel Core i7-7700, 4 cores / 8 threads, AVX2, no AVX-512), Fedora, python 3.14.10, numpy 2.5.4, scipy 1.18.1. Issue: https://github.com/nmoinvaz/negative-mass/issues/720.
Code: branch wip/i720-floor-blas; the realizations ran at 4545d8ea (design, `floor-run --record-blas`), the results-stage `blas-check` and `floor-check` runs at 743489c7. The design is the section "#720: the floor A per BLAS" of phase2/nonradial/taylor_drift.md; the commands are `taylor_drift.py floor-cplanes`, `floor-run --record-blas`, `blas-check` and `floor-check`.
Crate binary taylor_polar sha256 6addb81abba53a4f86c4c137f99953da5b1ea048f58049a5cb7b8db390e481ed. Inputs: I271-negative-mass-sprite2/{crate_star_steps.jsonl,crate_jtable_l5.jsonl,crate_jtable_l6.jsonl}.

Folders:
- repro/: (5, 1000, base, e = 0) with OPENBLAS_CORETYPE unset (the default kernel here, Haswell), against #686's stored record (I686-negative-mass-sprite1/repro). Run first.
- hsw_l5/, hsw_l6/: e = 0 .. 23, OPENBLAS_CORETYPE=Haswell. nhm_l5/, nhm_l6/: e = 0 .. 23, OPENBLAS_CORETYPE=Nehalem.
  Each holds cplanes_l{l}_g1000_base.json (one `floor-cplanes` per l, copied into the other folders of that l), floor_l{l}_g1000_base_e{e}.jsonl and its sidecar floor_..._e{e}.blas.json.
- logs/: the per-job logs, `run_*.sh` the launchers (systemd-run --user, units nm-i720-*), numpy_show_runtime_*.txt the runtime report under each kernel.
- logs/blas_check_real.txt: `blas-check --raw --dir I720-dh170 --mac I720-mac --pin` on the six ensembles (14 checks, exit 0); logs/blas_check/mutate_*.txt: each mutation once on these folders; logs/run_blas_check_mutations.sh the loop that made them.
- logs/floor_check/stored_114.txt, stored_114_nstd10.txt: `floor-check --only=C_STORED,STORED` on I271-negative-mass-sprite2/jsonl (it reads #114's values from I114-win and the anchor from I196-mac under --raw), and its `--mutate=nstd10` control.
- scripts/graph_floor_blas.py (with data_graphs.py) writes floor_blas_A.svg and floor_blas_A.txt, from logs/blas_check_real.txt and the floor_*.jsonl of this folder and of I720-mac.
