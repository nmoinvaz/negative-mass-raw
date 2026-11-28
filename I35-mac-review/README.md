# I35-mac-review: the coordinator's review of #35 (the 1/n expansion of the test field fixes no ghost-sector rate)

Machine: the coordinator's Mac, issue https://github.com/nmoinvaz/negative-mass/issues/35. Under review: branch
`wip/i35-parity-test-field` at ba0b615 (`notes/wormhole_next/parity_test_field.{py,sh,md,log}`), raw `I35-mac` at 25a4a20b, CLD
read only from `~/Source/negative-mass-i34-cld` at 82e991a0.

Criteria, written before any rerun:

| tag | what | passes when |
|---|---|---|
| B1 | `parity_test_field.sh` from the branch, into this folder: run_o2, run_o3, ctl_planted, ctl_dc, ctl_cubic34, ctl_mux, ctl_taunox | the script's own comparison of each run's failed set with the declared one passes (exit 0), and each run's log equals the stored `*_run01.log` of I35-mac after removing its timing fields (`[n.n s]`, `seconds`) |
| B2 | a reading of the note's induction (steps 1 and 2) against the equations it states | every parity claim follows; any gap is named |
| B3 | the CLD discrepancy (`expand_pert.py` lines 128–129 against `largeD_expand.py` line 92) read in the clone at 82e991a0 | the two lines differ in the sign of `rhs / x` as the note says |

B1's mutation is the runs themselves: five of the seven declare failed criteria, and `parity_test_field.sh` exits 1 if a failed set
differs from the declared one.
