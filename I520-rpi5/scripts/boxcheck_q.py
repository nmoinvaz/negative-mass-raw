#!/usr/bin/env python3
"""#520 part 6: `boxcheck` of the q_ boxes that were declared and run (part 5 and 6): the CB boxes of 1.0128, 1.0125, 1.0122, 1.0119 of runs/refine_track.json.  The wrapper only selects
jobs (the others q_ jobs that `boxes` lists were not declared to run: q_ 1.0118 is p_ 1.0118, the W and wrongpair jobs); the B1 check, its expected count and the mutation cb_off are the
frozen script's.  Run from $NR with env520.sh sourced:
  $PY $R520/scripts/boxcheck_q.py boxcheck --tracks=$R520/runs/refine_track.json --prefix=q_ [--mutate=cb_off]"""
import os
import sys

sys.path.insert(0, os.environ["NR"])
import compact_polar_branch520_proj as P                    # noqa: E402,F401  (patches the box commands; the history is not used)
import compact_polar_branch520 as B                         # noqa: E402

KEEP = {f"q_s1_a{a}_CB" for a in ("1.0128", "1.0125", "1.0122", "1.0119")}
_box_jobs = B.box_jobs
B.box_jobs = lambda tr, prefix="b_": [j for j in _box_jobs(tr, prefix) if j[0] in KEEP]
B.mut_jobs = lambda tr, prefix="b_": []
sys.exit(B.main())
