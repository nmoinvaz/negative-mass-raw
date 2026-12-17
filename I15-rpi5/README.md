# I15-rpi5: logs of the news-factor checks (BS news against the linearized news, #15)

Machine: rpi5-ubuntu (Raspberry Pi 5, shared; one process at a time, nice 10, OMP_NUM_THREADS=1).
Issue: https://github.com/nmoinvaz/negative-mass/issues/15
Checkout: ~/Source/negative-mass-i15, branch wip/i15-news-factor, scripts at ec4238f.

Pass criteria are in phase4/radiation/news_factor15.md of that branch. The pass criteria table (V1-V4, X1, N1-N3, L1) was
committed at 9af885a before any script ran. The follow-up table (P1-P3) was committed after N0-N3 had run and before
news_factor15_linear.py ran.

This folder was created after the scripts had run once (the outputs of record are committed beside the scripts as
news_factor15_*_output.txt); the logs here are a second full run from the committed scripts, written by run_all.sh, plus
the log of each mutation. run_all.sh records every exit code in exit_codes.txt.

Scripts: news_factor15_vacuum.py, _extract.py, _direct.py, _linear.py, _source.py (library: news_factor15_lib.py).
Files: <script>.log for the base run, <script>_mutate-<name>.log for each mutation, exit_codes.txt, run_all.sh.

Note on the linear script: its declared checks P1 and P2 (retarded news of both branches = exact, ratio 1) are NOT MET
(ratio 2.0 to 1e-17 spread). The checks that decide the exit status (P1b, P2b, P3, P4, M1, D1, S1, T1) were written after
that result and are labeled post hoc in the script and in news_factor15.md.

The vacuum, extract, direct and source logs were run at 9920263 and are unchanged at ec4238f (only
news_factor15_linear.py changed, by the added check P5 and mutation repo_mirror, and the random-point check P6). The linear logs and its lines of
exit_codes.txt were rerun at ec4238f with `ONLY=news_factor15_linear.py bash run_all.sh`. Every base run exits 0 and every
mutation exits 1 (31 lines, last line `done`).
