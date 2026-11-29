# I433-rpi5: #347's typed O table extended to K = 13, the run of record, its logs and the development runs

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores, 8 GB). Issue: https://github.com/nmoinvaz/negative-mass/issues/433
Branch: `wip/i433-closure-k13` of nmoinvaz/negative-mass, script `notes/warp/conical_closure_ind_k13.py`, commit 50fc0db
(sha256 8c35c4bd514a47491e0623a04fd858f93405344a7625fed32d01922214a73f46). Imports `notes/warp/conical_closure_ind.py` (#347),
`conical_actual_ind.py` (#372) and through them `conical_limit.py` (#159), all read-only and unmodified (check `deps`). Python 3.14
(`~/Source/negative-mass-venv314`), mpmath, sympy.

Question (from #372's recommended task 1): add #159's n = 10 and n = 12 terms to #347's typed table, so that its O series is known
through nu^13 (O+) and nu^15 (O-) in place of nu^8 and nu^10. Acceptance: `actual_k8` of `conical_actual_ind.py` passes, and
`--mutate=start-coef` still fires. Nothing in the repository is edited: the new module extends `ci.SERIES159` in its own process and
patches `ca.series_table` and `ca.o_series` there.

## Written before the record run

This file was written after the development runs (`dev/`) and before the record run (`logs/`). The development runs were used to
settle the mutation targets and one criterion (direct13), stated below. The headline numbers (actual_k8 worst 6.06e-11, the 16 cells
of #372's table) were seen in a development run before this file was written; the checks below are therefore a regression of
those values and of the exact checks, not a blind prediction. What was predicted before the first development run, and confirmed in
it: the precisions 14 / 16 / 18 (O+ known through nu^13, O- through nu^15, product through nu^17), the sensitivity order nu^(n+6) of
det R_3 to a_{n,j} + 1 (so nu^16 for n = 10 and nu^18 for n = 12, nu^15, nu^17, nu^19 for odd n = 9, 11, 13), and that odd-order
coefficients vanish in #159's solver output.

### Checks (a failed check is a result; no tolerance is changed after the record run)

Status words in brackets (AGENTS.md).

| name | what it asserts | tolerance / criterion |
|---|---|---|
| planted_k8 | #347's own five checks (series_resid, series_pair, obstruction, compare172, truncation), unchanged, run on the table after the extension to n = 12; they use K <= 8, so the new entries are not read [checked symbolically] | all five pass, #347's own criteria |
| transcription | the 21 typed entries (n = 2..12) equal #159's formal solver run in this process: same key set, difference simplifies to 0 [checked symbolically] | exact (sympy), no entry only typed or only in the solver |
| resid13 | det R_3 of the typed K = 13 series (#347's own Ricci block) and N of `conical_limit.md` on it have no nonzero coefficient below nu^20; a_{n,j} + 1 first shows in det R_3 at nu^(n+6) for the 11 new entries and for odd n = 9, 11, 13; at nu^(n+6) the perturbation polynomials are linearly independent (rank 5 of 5 at n = 10, 6 of 6 at n = 12) at (F, C) = (3/2, -5/7) [checked symbolically] | exact rationals; known orders predicted above |
| series_pair13 | Delta = 16 F^4 nu^6 + ... is a perfect square with root 4 F^2 nu^3 + ...; k_x/k_rho ~ nu^-1 (k+), nu^1 (k-); R_ab - (k+_a k-_b + k-_a k+_b)/4 has no known nonzero coefficient on all six entries, each known to order >= 14 (tt 14, tx 14, t rho 15, xx 16, x rho 15, rho rho 16) [checked symbolically] | exact |
| obstruction13 | rho^3 O+ = -64 F^3 nu^4 + ..., rho^3 O- = 64 F nu^4 + ..., product -4096 F^4 nu^8 + ..., no C in the leading terms; O+ known through nu^13, O- through nu^15, product through nu^17; the nu^4, nu^6, nu^8 coefficients equal #172's table [checked symbolically] | exact; the three precisions as predicted |
| trunc13 | O+- of the inputs truncated at K = 4, 6, 8, 10, 12 equal those of K = 13 wherever both are known [checked symbolically] | exact |
| direct13 | the explicit K = 13 function built from the typed input (sympy, full (x, rho) differentiation, 900 digits, F = 3/2, C = -5/7) against the series at nu = 1e-10, 1e-20, 1e-40: the remainder r = nu^p P(T), q = |r|/nu^p with p = known order + 1 grows at most like T^D, D = 3 + (largest log power j of the input = 5) = 8: q(nu_2)/q(nu_1) <= (T_2/T_1)^D = 256 for both consecutive pairs; with 1e-3 nu^(p-1) planted in the series the last ratio must exceed 256 [numerical evidence] | ratios <= 256; planted ratio > 256 |
| pair_planted13 | `ca.pair_planted` (exact jets of the typed K = 13 series by dual numbers, 60 digits, through #372's own code) against the typed O series | worst relative difference <= 1e-9 at eta = 100 and 200, 1e-15 at 1000, 1e-22 at 10000 [numerical evidence] |
| explains_372 | |O(K = 13) - O(K = 8)| / |O(K = 8)| from the two typed series reproduces #372's integrated "vs K = 8 series" column (its section 2 table, parsed from `conical_actual_ind.md`) at eta = 200, 100 for four pairs, O+ and O-: 16 cells [numerical evidence] | within half a unit of the last printed digit (three digits) plus the cell's own "vs K = 13 series" value |
| actual_k8 | `ca.actual_k8`, unmodified, with the reference O series read from the typed K = 13 table; acceptance of #433 [numerical evidence] | worst relative difference < 1e-8 (`ca.ACC`) |
| matches_372 | the 16 numbers of `ca.actual_rows(8, 13)` against #372's printed "vs K = 13 series" column [numerical evidence] | three printed digits, half a unit of the last |
| deps | the three imported scripts have no diff against HEAD; the committed `conical_actual_ind.py --only=actual_k8` still exits 1 with worst > 1e-8 (K = 8 reference); the committed `--mutate=start-coef --only=start_series,actual` still exits 1 with failed set exactly {actual, start_series} | as stated; skipped under any mutation but `deps-expect` |

What is shared and what is not. The table source is shared: the typed strings are transcribed from #159's solver, and `transcription`
compares them to a fresh solver run of the record (the cache `logs/ser13.txt` is written by that run). The Ser machinery, the Ricci
block and the null pair are #347's and are shared by `resid13`, `series_pair13`, `obstruction13`, `trunc13`, `pair_planted13` and
`explains_372`. `resid13` tests the coefficients independently of the solver: det R_3 = 0 comes from #347's Ricci tensor and N from
`conical_limit.md`, and the rank test shows each a_{n,j} is fixed by it. `transcription` checks only the typing against the solver.
`direct13` and `pair_planted13` compare a series computed from the input with a function computed from the same input, so they are
blind to a wrong a_{n,j} by construction (direct13 passed under every table mutation in the dev runs) and test the Taylor and
pencil-root machinery. `explains_372`, `actual_k8` and `matches_372` tie the numbers to #372's integrator and its printed table,
which share nothing with the series route except the start data.

Error bars. Exact rationals for the symbolic checks. `direct13`'s bound is a criterion derived from the structure of the remainder
(an estimator range, not a rigorous enclosure). The integrator comparisons are float with the stated tolerances; the digit
comparisons are to the three digits #372 printed.

### Controls (`--mutate=NAME`; each runs as a subprocess of the record run; FIRED needs exactly the declared checks to fail)

Declared targets are the checks that failed in the development run of the script (`dev/d12_*`, `d13`, `d14`).

| mutation | what it does | declared target checks |
|---|---|---|
| a10-typo | the typed (10,3) with 287 F in place of 286 F | actual_k8, explains_372, matches_372, resid13, series_pair13, transcription |
| a10-lead | the typed (10,0) with 8640001 C^4 in place of 8640000 C^4 | matches_372, resid13, series_pair13, transcription |
| a12-tail | the typed (12,4) with 399 F in place of 398 F | matches_372, resid13, series_pair13, transcription |
| a12-sign | the typed (12,5) with the opposite sign | actual_k8, explains_372, matches_372, resid13, series_pair13, transcription |
| a12-drop | the n = 12 entries left out of the table | actual_k8, explains_372, matches_372, resid13, series_pair13, transcription |
| odd-11 | a typed a_{11,0} = F (odd n vanish in #159) | matches_372, resid13, series_pair13, transcription |
| ser-a2 | #347's own: a_{2,0} = -F in the series input | actual_k8, explains_372, matches_372, obstruction13, pair_planted13, planted_k8, resid13, series_pair13 |
| pair-vieta | #347's own: the small pencil root as a product in place of a quotient | actual_k8, direct13, explains_372, matches_372, obstruction13, pair_planted13, planted_k8, series_pair13 |
| frob-rho | #347's own: the factor eta dropped in d_rho of the Frobenius coefficient | actual_k8, direct13, explains_372, matches_372, obstruction13, pair_planted13, planted_k8 |
| start-coef | #372's own: a_{4,1} = F (F^2 + 8) in the integrator's start series (the acceptance control) | actual_k8, matches_372, pair_planted13 |
| f3-sign | #372's own: the sign of the F' N_F term of F''' flipped | actual_k8, matches_372 |
| rank-dup | resid13's rank test with one perturbation polynomial of n = 12 repeated | resid13 |
| trunc-skew | the K = 10 and 12 truncations built from a table with 287 F in place of 286 F in (10,3), K = 13 not | trunc13 |
| dir-wrong | direct13 judges the series with 1e-3 nu^(p-1) planted in it | direct13 |
| ref-k8 | the reference series of actual_k8 left at the K = 8 truncation (the table not used) | actual_k8 |
| digit-1pct | my numbers scaled by 1.01 before the digit comparison with #372's table | explains_372, matches_372 |
| deps-expect | `deps` expects the committed actual_k8 to pass | deps |

Reading the table. Three table mutations stay under the 1e-8 acceptance of actual_k8, so that check alone does not see them:
a10-lead and odd-11 leave its worst at 6.06e-11 (the change is below the worst cell), a12-tail moves it to 2.58e-10 (dev logs
`d12_mut_*`). The exact checks (transcription, resid13, series_pair13) and matches_372 catch them: matches_372 compares at the level
of #372's printed 1e-14 to 1e-11 cells, e.g. (1, 0) at eta = 200 gives 3.06e-13 against the printed 2.27e-14 under a12-tail. The other
three table mutations push actual_k8 over 1e-8 (4.86e-8, 4.75e-7, 8.55e-8). pair-vieta and frob-rho act on #347's series side
(`pair_ser`, `frob_rho1`) only; the explicit function of direct13 is built without them, so direct13 fires. `ref-k8` reproduces
#372's failure (worst 1.26e-6) by construction and fires actual_k8 alone.

### Development runs and what changed in them (stated, not hidden)

- `dev/d03` to `d08`: `direct13`. The first criterion was copied from #347's K = 6 formula (a bound on the remainder without log
  growth). At K = 13 it failed (1045 s run, `d06`): the series was not wrong, the criterion ignored the log powers. It was replaced
  by the remainder structure r = nu^p P(T) with D from the largest log power of the typed input. The second version used an absolute
  1e-3 nu^(p-1) planted error at nu = 1e-10 and 1e-20 and did not detect it (invisible against q ~ 1e17); the final version uses
  nu = 1e-20 and 1e-40, where the planted ratio is 1e18 against 256. The evaluation took 17 minutes with plain `lambdify`;
  `cse=True` in a local `direct_functions_cse` brings it to about 8 s. This criterion was changed after dev runs and before this file.
- `dev/d10`: baseline 12 of 12 in 59 s. `dev/d12_mut_*`: 15 mutations, each once. `d13` (trunc-skew) and `d14` (rank-dup) were added
  after d12 because no check in d12 had the truncation and rank tests as its sole target; both fire only their target. `d15`: the
  final script's baseline (12 of 12, 74 s). `d16`: the one-line change of the `actual_k8` message below, run alone.
- `actual_k8` message. `ca.actual_k8` prints "K = 8 reference series" whatever the table. Under this module's patch the reference
  is the K = 13 typed series, so the wrapper replaces that phrase with "reference series typed to K = 13 (ca's text says K = 8)".
  The numbers are unchanged. `d15` predates this one edit; the script of record is commit 50fc0db.
- `dev/d14_table.txt`: the O+- coefficient table written by `--table`, a development copy.
- `dev/ser13_from_I372.txt`: a copy of #372's solver cache (header sha 725d90dfa0e2c775); all dev runs read it. The run of record
  uses a fresh cache so that `transcription` compares against a solver run of the record.

## Layout

```
I433-rpi5/
  README.md        this file
  dev/             development runs d01-d16, one log per mutation (d12_mut_*, d13, d14), run_dev_mut.sh, the dev cache
  logs/            the run of record: record.log, ctl_<mutation>.log/.rc, ser13.txt, table.txt, time.txt
```

## Record (appended after the run; nothing above was changed except the "Reading the table" paragraph, corrected before the run)

Unit `nm-i433-record` (`logs/run_record.sh`), one process at `nice 10`, started 2026-11-29 from the committed script (commit 50fc0db,
sha256 above, worktree clean). Exit 0. Wall 16:33.92, user 990.5 s, maximum resident set 93028 kB (`logs/time.txt`).
Baseline 12 of 12 pass in 149 s (the solver ran fresh, 76 s, and wrote `logs/ser13.txt`; that cache is byte-identical to
`dev/ser13_from_I372.txt`, header sha 725d90dfa0e2c775). 17 of 17 controls FIRED on their declared sets (`logs/record.log`, one
`logs/ctl_<name>.log` and `.rc` each, 45 to 73 s each). `logs/table.txt` is the O+- coefficient table written by `--table`.
Result: actual_k8 worst relative difference 6.06e-11 (limit 1e-8); matches_372 and explains_372 16 of 16 cells; `deps`: committed
actual_k8 still fails at 1.26e-6, committed `--mutate=start-coef` still fires on {actual, start_series}.
sha256 of `logs/record.log`: f8bbf90569cad2ebd58f99fecd5420be0a5be33cf85ab63a2c86c56d95ce8881.
The record reproduced every number of the development run of the final script (`dev/d15`); the dev table of `dev/d14_table.txt`
equals `logs/table.txt`.
Repository copies: `notes/warp/conical_closure_ind_k13_output.txt` (= `logs/record.log`), `conical_closure_ind_k13_table.txt`
(= `logs/table.txt`), `conical_closure_ind_k13.md`, commit 3e69ee7.
