# I13-rpi5: Lemma B for data that are not time-symmetric (issue #13)

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores, 8 GB). Issue: https://github.com/nmoinvaz/negative-mass/issues/13

The scripts live in the negative-mass repository, branch `wip/i13-lemma-b-k`, directory `phase4/`:

- `lemma_b_k13.py`: the algebra, the K-shifted refined Kato inequality, the optimisations, the chain test and the
  minimal split, each with `--mutate=` and `--selftest`.
- `lemma_b_k13_boost.py`: the boosted static phantom star (slice t = v x), its constraints, E, P, the bound.

Contents:

- `alg/lemma_b_k13_output.txt`: output of `python phase4/lemma_b_k13.py` (34 checks) and of its `--selftest` (base and 14
  mutations, each mutation exits 1).
- `boost/slice_run1.log`, `slice_run2.log`, `slice_run3.log`: the three runs of the star part before the final one. Run 1
  fails P2, P4 and Q1, run 2 fails P2 only. Each was fixed in the test with the thresholds unchanged. Run 3 passes.
- `boost/boost_all_output.txt`, `final_all.exit`: the final `--part=all` run (90 PASS, 0 FAIL, exit 0).
- `boost/boost_table.npz`: the integrals of the tilted-slice table (phantom and canonical, speeds 0 to 0.98).
- `boost/selftest.log`, `final_selftest.exit`: the final `--selftest` of the boost script (base and 11 mutations).
