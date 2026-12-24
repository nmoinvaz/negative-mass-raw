# I233-dh610/mac_review: the coordinator's rerun of the gated 3.5 scan and the gate_dsign control

Machine: the coordinator's Mac (aarch64, default build of the crate at 163a383, one thread). Issue:
https://github.com/nmoinvaz/negative-mass/issues/233. Commands and results: `phase2/radial/taylor_radial.md` §11.11.

- `s1_3.5.jsonl`, `.err`: queue 11's `s1` at alpha_c 3.5 from `../ckpt/ckpt_3.4.txt`; equal to `../run_11_s1.jsonl` at 3.5.
- `c4_gate_dsign_3.5.jsonl`, `.err`: the same with `mutate=gate_dsign` (no `grid_lo`, `alt`); the gate refuses, no scan.
