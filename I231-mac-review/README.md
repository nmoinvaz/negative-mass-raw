# I231-mac-review: the coordinator's rerun of #231

Machine: the coordinator's Mac. Issue: https://github.com/nmoinvaz/negative-mass/issues/231. Runs read: `I231-dh610` (c8bae164).

- `rerun_analyze.txt`: `ct_convergence.py analyze` (wip/i231-ct-convergence 5018a6a). Every line equals dh610's output except **ST2, which fails on
  the Mac**: the streamed row minimum g against dn.evolve's stored grid differs by 3.9e-12 to 2.7e-11 (bar 1e-12), where dh610 has 0.0. The
  first trapped cells (the event) are equal in every case. The two code paths of dn round differently on arm64 macOS than on x86-64
  Linux; the bar assumed bit-for-bit equality, which holds on dh610 only. CT4a fails on both, as declared.
