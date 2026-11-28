# I343-mac: refit of the settled-mass form P4 over all 24 members and leave-one-route-out predictions (stored runs only)

Machine: the coordinator's Mac (Apple M5, macOS, shared), at most 2 processes, `NUMBA_NUM_THREADS=1 nice -n 10`.
Issue: https://github.com/nmoinvaz/negative-mass/issues/343 (from #323's recommended task 1; related #305, #313, #314, #317, #318, #323).
Code: negative-mass branch `wip/i343-refit-24`, `notes/wormhole_evolution/settled_mass_refit24.py` (imports `settled_mass_eps_scan.py` (#323), through it `settled_mass_speed.py` (#314)
and `settled_mass_eps.py` (#296), unchanged). Nothing is evolved; every number is read from the stored runs of #266, #267, #283, #295, #305, #313.

## Stage 1: the controls and the planted cases (before any refit over a set that holds X)

`dev/controls_record.1.log` (`settled_mass_refit24.py controls --part=record`, exit 0, 14 s): the fifteen's refit at eps = 1e-3 reproduces #323's printed table (REF, WJ, REF-V3, WJ-V3):
the coefficients, the in-sample and leave-one-out maxima (20 numbers, CTRL323) and the residuals at N1 to N3, X1 to X3, Y1 to Y3 (36 numbers, CTRL323R), each to half a unit of the last
printed digit. #314's PPRED planted data (15 members following P4 exactly, an X-like row, a point displaced by 1e-4) pass through this code with #314's criterion unchanged. 24 planted
members (P4's form with planted coefficients) return those coefficients to 6.6e-15 and zero residuals (5.6e-17) in all 18 fits; with planted offsets (X +9.0e-5, +2.13e-4, +1.98e-4 and
e12 +1.5e-4) all 18 fits equal an independent implementation (normal equations, hat matrix) to 2.7e-14, and the fits that leave out X and e12 return the offsets. The planted minimax
(linear program against an exhaustive search) agrees to 1e-9 (7.687241e-05 against a least-squares in-sample maximum of 9.914727e-05).
No refit over a set that holds X, and no leave-one-route-out prediction, had been read by any code of this issue when these logs were written.
