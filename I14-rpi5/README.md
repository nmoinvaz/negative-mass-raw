# I14-rpi5: conformal weight bound (Stage 1) and harmonic-spinor obstruction (Stage 2), outputs

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores, 8 GB, shared; 2 processes max, nice 10, OMP_NUM_THREADS=1).
Issue: https://github.com/nmoinvaz/negative-mass/issues/14
Checkout: ~/Source/negative-mass-i14, branch wip/i14-sharper-weight (base 9b7d7bc).

Pass criteria for every check are in phase4/weight14.md section 6 of that branch, committed before the first run.
Scripts: phase4/weight14_alg.py, weight14_sph.py, weight14_axi.py (outputs: phase4/weight14_*_output.txt).
Files here are the raw logs of those runs, one per script and part, named <script>_<part>[_mutate-<name>].log.
cache/: star profiles (rA, a, rho, M) of witten_bound.py's star_profile for weight14_sph.py --cache (canonical w=0.750, phantom w=0.7603, 0.9050).
