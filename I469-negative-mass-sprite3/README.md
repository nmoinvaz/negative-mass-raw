# I469-negative-mass-sprite3: pointwise closure at #176's real lambda != 0 jets

Machine: sprite3 (Fly sprite, 8 cores, slow; at most 4 processes under nice -n 10, each run under about 20 min).
Issue: https://github.com/nmoinvaz/negative-mass/issues/469 (depends on https://github.com/nmoinvaz/negative-mass/issues/176).

Holds the output of `notes/warp/closure_jets469.py` (checks and controls):

- `jets.jsonl`: the 64 real jets at 15 angles (u0..u3, lam, ly, k0 at 60 digits, residual of the 12 equations, L_K M sizes, pattern).
- `ricci.jsonl`: per jet and slice (j = 0: t = const, j = 1: xi = const), the vectors A and B of Ric = A + B u4 on the components
  (xi xi, xi rho, rho rho, phi phi), the least-squares u4 and residual, the u4 at which each component vanishes.
- `run1.log`, `run2.log`: development runs of the checks (run1 stopped by me; run2 had the trivial `potential` check, see the note).
- `final_checks.txt`, `final_controls.txt`: the runs of record.

Declared before the final runs (controls: target check, change):
jet-shift (jets_exact, u3 + 1/1000); gb-drop (count12, two equations dropped); pole-bad (count12, pole cofactor times k0 - 1);
lie-dk (lie_independent, dK terms dropped); alg-eta (algebraic, Euclidean g); lam2-drop (lam_derivs, second derivatives 0);
fd-gamma (ricci_planted, GammaGamma sign); ric-flat-sub (wall_ricci, flat block); u4-nonlin (ric_affine, shifted u3 at u4 = 2);
klam-shift (potential, K^rho = 1/100); ms-drop (multistart, jet of smallest |k0| removed).

Dev record: ms-drop first removed the first jet of the list, which the multistart does not reach, and did not fire (exit 0); changed to the jet of
smallest |k0|, which it reaches, and fired. lam_derivs first failed its 1e-50 threshold at 3.1e-50 (truncation of the central difference, error
3.1e-56 at a step 1000 times smaller); the check now compares the two steps.
