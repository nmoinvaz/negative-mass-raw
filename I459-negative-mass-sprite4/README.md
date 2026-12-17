# I459-negative-mass-sprite4: logs of the independent review of #346's two by-hand existence arguments

Machine: sprite4 (Fly sprite, 8 cores, run under `nice -n 10`, at most 4 processes). Issue:
https://github.com/nmoinvaz/negative-mass/issues/459 (reviews #346, `notes/warp/conical_classes.md`).

Written before the runs. Criteria (from the issue, plus declared extras):
1. Class 1: the exact branch II in (phi, pi, rho = 1/T) has Jacobian eigenvalues (3/4, -1, -1) at (3/2, 3/4, 0).
2. Class 2: (u, eps) has Jacobian eigenvalues (1/2, 4/5) at (-2/5, 0).
3. Smoothness: the radicand of D is positive at both fixed points (and the implicit-function derivative is nonzero).
4. Shared with #346: only the polynomial B and the statement of the printed D. Not opened before the review result was
   written: conical_classes.py, conical_classes_output.txt.
5. Each check has a --mutate= that makes it exit 1 (one run each).
Extras declared before the runs: the stable-manifold dimension count and transversality to rho = 0; the slope of the
(ln T)/T tail (declared tolerance 2 % against my own backward integration; 0.1 against the printed F ratios of the note).

Contents: `logs/` holds the stdout of every run of review_conical_classes459.py and of the comparison run.

Result: all 17 checks pass, all 17 mutations fire (exit 1 on their own target); see ../../REPORT.md. `logs/exitcodes.txt` lists
every command and exit code; `*_SURVIVED.log` and `*_coupled_dev.log` are development runs kept on purpose.
