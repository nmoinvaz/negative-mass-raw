# I14-rpi5: conformal weight bound (Stage 1) and harmonic-spinor obstruction (Stage 2), outputs

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores, 8 GB, shared; 2 processes max, nice 10, OMP_NUM_THREADS=1).
Issue: https://github.com/nmoinvaz/negative-mass/issues/14
Checkout: ~/Source/negative-mass-i14, branch wip/i14-sharper-weight (base 9b7d7bc).

Pass criteria for every check are in phase4/weight14.md section 6 of that branch, committed before the first run.
Scripts: phase4/weight14_alg.py, weight14_sph.py, weight14_axi.py (outputs: phase4/weight14_*_output.txt).
Files here are the raw logs of those runs, one per script and part, named <script>_<part>[_mutate-<name>].log.
cache/: star profiles (rA, a, rho, M) of witten_bound.py's star_profile for weight14_sph.py --cache (canonical w=0.750, phantom w=0.7603, 0.9050).

Axisymmetric run (2026-12-17): weight14_axi_selftest.log is the output of record (base exit 0, 14 mutation/part pairs (the first version of this line said 13; the count was wrong) each exit 1 with a FAIL line,
no crash), the same file as phase4/weight14_axi_output.txt at the branch commit 018c93b.
Earlier logs, kept because their failures are part of the record in phase4/weight14.md sections 6 and 8:
- *_partial_before_C0_fix.log: first full selftest, `robin` crashed the control part (brentq) and the real part (a missing lambda_c was formatted).
- *_real_run1/run2/run3.log: the three real-data runs that led to the lambda_psi rule and the 7 s/9 s flux radii.
- *_crash_before_fix.err: the two tracebacks.

Stage 2 (2026-12-17): weight14_berger_selftest.log is the output of record of `phase4/weight14_berger.py --selftest` (B0-B7 pass, base exit 0, 8 of 8
mutations exit 1, 29 s on one core), the same file as phase4/weight14_berger_output.txt at the branch commit 63cffdd. Criteria: phase4/weight14.md
section 9.3, written before the script existed; the three changes made after that are listed at the start of section 9.4.
