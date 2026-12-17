# I18-rpi5: scalar-field realisation of the phantom shells (Stage A data, Stage B static family)

Machine: rpi5-ubuntu. Issue: https://github.com/nmoinvaz/negative-mass/issues/18

Scripts: `phase4/scalar_shell18*.py` on branch `wip/i18-scalar-shell` of nmoinvaz/negative-mass.
Pass criteria: `phase4/scalar_shell18.md` Part 1 (committed 82d2fe1 before the runs).
Contents are added at each post: logs, npz of the static members, the search results.

Contents (2026-12-17):
- `search_<target>.jsonl`, `search_<target>.log`: one differential-evolution record per target psi_min
  (`scalar_shell18_search.py`, written once at the end of a run, not incrementally), `done/search_<target>.rc` exit codes.
- `launch_I18.sh`, `launcherA.out`, `launcherB.out`, `queue.log`: the two load-gated workers (A: 0.9, 0.5, 0.2, 0.1;
  B: 0.7, 0.3, 0.15, 0.05). queue.log also records two SIGSTOP / SIGCONT pauses of worker B (exact PID) made to run a
  third short process (B4 tests) within the two-process limit.
- `scalar_shell18_a_output.txt`, `scalar_shell18_sym_output.txt`: Stage A and the symbolic static equations.
- `lit/`: the three arXiv sources read for notes/literature.md (paper.pdf, paper.txt, meta.xml each).
