# I275-negative-mass-sprite2: logs of mars_operator275.py (stability operator in the Kruskal chart against the lemma's gauge shift)

Machine: negative-mass-sprite2 (Fly sprite, 1 process at a time up to 4, nice -n 10). Issue: https://github.com/nmoinvaz/negative-mass/issues/275

Contents:

- logs/baseline.log: `python mars_operator275.py` from notes/black_universe, 19 checks, exit 0 (same text as mars_operator275_output.txt).
- logs/mut_<NAME>.log and logs/mut_<NAME>.exit: one run per `--mutate=NAME` (11 mutations), each exit 1, with the set of checks that fired.
- commands.log: the commands and their exit codes.

Criteria written before the runs: exact agreement of [Mars12] Eq. (11) with the direct first variation of theta_l under U -> U + eta and with the
lemma's -eta R'(rho_h) rho'(0), at c = -1, c = -3/2 and Schwarzschild; a sign mutation in theta_k fails. Python: venv with sympy and mpmath.
