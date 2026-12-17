Done on branch `wip/i28-wormhole-general` (6 commits on main 9e77777, fast-forward, all under `notes/wormhole_largeD/`): `general/RESULTS.md` ties every number to a committed log, and `check_results.py` fails if one does not match. Both named controls fire (`fit_largeD.py --mutate=slope`, `charged_merge.py --mutate=nocontrol|plant`, each exit 1) and pass on the real data. Two things are open: GGS09c's ν* = 0.55 against our ν = 0.4362 at D = 4, and the stopping rule of `modes_complex.py` at D = 8.

| Acceptance | Result |
|---|---|
| Each number in the note is reproduced by a committed script and log | Met. `check_results.py` (114 quoted log lines, 231 numbers; `--mutate=digit` and `--mutate=number` both exit 1) passes on RESULTS.md. Numbers from the left-out blobs carry a "(raw:" mark, derived ones a "(derived" mark. 63 rerun outputs are in the raw folder (section 6); 3 of them have no committed log to diff |
| `fit_largeD.py` wrong-slope control and `charged_merge.py` planted limit rerun and still fire | Met. `mutations.log`: 14 of 14 rows "ok" (second run; the first run's one NOT OK was my own rewrap breaking `check_results.py`, fixed in the text, kept as `mutations_first_run.log`) |
| Merges onto main without the noise logs; coordinator merges | Ready. Fast-forward from main; no `largeD2_g1_1_D{8,10,12,16,20}` file; `paper/` untouched. Not merged by me |
| Paper III edit reconciled with one_mode.md | Superseded, not applied (below) |

**Inventory.** be0c147 holds 68 files under `general/`. 66 imported by path (f372516). Left out: `largeD2_g1_1_D8.log` and `_D10.log` (old form; Ŵ 1.7e-8 and 5.9e-5 off the amplitude-form roots) and, from `wip/wormhole-mac`, `largeD2_g1_1_D{12,16,20}.log` (noise), `largeD2_g1_1_D16_detscan.log`, `det_scan.py` and six `charged_mac*` files. Blob ids are in the raw folder `leftout/`. Added in the 5 later commits: 42 logs and csv files and 7 scripts and notes (`RESULTS.md`, `check_results.py`, `compare_logs.py`, `rerun_compare.sh`, `rerun_times.py`, `mutations.sh`, `mc_noise.py`). Four imported scripts changed: `--mutate=` flags in `fit_largeD.py`, `charged_merge.py` and `modes_general.py`, and `--slow` in `modes_complex.py`.

**Results** (section 3 of RESULTS.md has the commands):

| Result | Number | Log |
|---|---|---|
| D = 4, γ₁ = 0: Ŵ, T (GGS09a Table I 0.846) | 1.1819697264835938, 0.8460453576717563 | `ggs_table_I_check.log` |
| D = 4, γ₁ = 0.5: T (0.758) | 0.7583571500568943 | `ggs_g1_05.log` |
| D = 4, γ₁ = 1: Ŵ, T (0.675) | 1.4820803161190685, 0.6747272662108962 | `ggs_g1_1.log` |
| D = 4, γ₁ = 3: T (0.602) | 0.6024704767704091 | `ggs_g1_3.log` |
| Large D, γ₁ = 1: free slope against √ω | 1.0293215865 against 1.0293216299 (−4.3e-08) | `fit_largeD.log` |
| Large D, γ₁ = 1: roots D = 8, 10, 12, 16, 20 | 5.621141664044, 7.678238762588, 9.735602011056, 13.851132306224, 17.967319493483 | `amp_check_D{8,10,12,16,20}.log` |
| Charged pair merge ε₂*, D = 4, 6, 8, 10, 14, 20 | 0.190299, 0.050191, 0.023609, 0.013772, 0.006375, 0.002916 | `charged_merge.log` |
| ε₂*(D−2)² limit | 1.0025 | `charged_merge.log` |
| D = 4, ε₂ = 0.3025: complex Ŵ | 0.5198220653 + 0.4417752420i | `charged_complex_D4_far_regen.log` |
| D = 4, ε₂ = 0.05: real root | 1.0870538237 | `charged_scan_D4_e0.05.log` |

Status words are in the note. The large-D expansion and the merge law are numerical evidence (double precision, no enclosure); nothing is proved.

**Reruns.** Every rerun matches its committed log to 1e-10 relative or better except the rows below. The fast path (9c3ea40) cuts the charged scans by −94.5% to −96.2%, the D = 4 cloud by −97.7% and the root tables by −97.0% and −97.2% in time.

| Rerun | Difference |
|---|---|
| `ggs_g1_{1,05,3}`, `verify`, `largeD_roots_{a,b}`, `fit_largeD` | at most 1.6e-11 relative (`verify` and `fit_largeD` identical) |
| `charged_scan` (12 logs), clouds | 0 and 7.7e-11 (D6, ε₂ = 0.05), 9.2e-11 |
| `amp_check` roots D = 8 to 20 | 7.2e-13 at worst |
| `amp_check` D8, D10 y-shooting control | differs in sign and size between runs; the control is non-smooth by design; both runs print PASS |
| `charged_merge` from regenerated csv files | ε₂* to six digits; limit 1.0025; the Im-doubled control column differs in the 4th digit |
| `modes_complex.py 8 1.0 0.0 5.62`, fast path | does not converge: |f| < 1e-12 is below the noise 1.8e-12. No threshold changed |

Not compared: `bg_derive`, `derive_general master`, `master_general coeffs` (ran, exit 0, no committed log); the logs with no counterpart at be0c147 are new (`leading_*`, `nearzone`, `conv_g1`, `largeD_check*`, `scan_general_D4`, `derive_check`).

Checks that still lack a control that can fail (listed in section 5): `master_general verify`, `derive_general check`, `charged_scan`, `scan_general`, `largeD_roots`, `modes_complex`, the held-out residuals of `fit_largeD`, `leading`, `largeD_check`, `largeD_check2`, `conv_g1`, `nearzone`.

**Discrepancies** (10 in section 10; the main ones):
1. The task says the committed `ggs_g1_1.log` is the wrong 1.5014979916777107. At be0c147 it holds 1.4820803161190685; 9df51d5 held the wrong value, ac24d54 rewrote it. Only the message of 3714824 still calls it wrong.
2. `charged_complex_D*.csv` and the γ₁ = 0.5 and 3 `largeD_roots` csv files are missing from the branch. Regenerated as `_regen`.
3. GGS09c (arXiv 0906.0420 v2) gives ν* = 0.55 (Cauchy evolution, Fig. 1); our D = 4 merge gives ν = 0.4362 (ε₂ = ν² is my identification). No agreement claimed; cause open.
4. The γ₁ = 3 slope is confirmed to about 5e-6 only (−5.4e-06 committed, +2.9e-08 regenerated).
5. The committed cloud and scan windows are unrecorded; `charged_cloud_D10.log` is all nan; the D = 4, ε₂ = 0.05 partner root lies below the 0.1 window.
6. Old-branch commit messages carry attribution and session-link trailers, which AGENTS.md rules out; nothing was merged from it, and these commits carry none.

**Paper III.** 9df51d5 edits `paper/3-wormhole-largeD/main.tex`: 7 lines differ (3 removed, 4 added) in the abstract and the critical-solution sentence ("a theorem in four dimensions and a numerical finding in higher ones"). Main's wording from #24 (eb1451c) supersedes both. Not applied.

**README.** Only the "Limits" bullet changed (line 208): a dated 2026-12-17 note pointing to `general/RESULTS.md`.

**Recommended tasks**
- Match the stopping rule of `modes_complex.root_c` to the noise (about 2e-12 at rtol 1e-11).
- Extract GGS09c's Fig. 1 data to settle ν* = 0.55 against 0.4362.
- Store the γ₁ = 0.5 and 3 `largeD_roots` csv files and the `charged_complex_D*.csv` files from a recorded run.
- Add `--mutate=` flags for the checks without a failing control (list above).
- Link `nearzone.py` and `leading.py` by a script check.
- Add the ν* passage and GGS09a Table I to `notes/literature.md`.
- Scan ε₂ below 0.1 at D = 4 to find the partner root.
- Compute the other 28 entries of GGS09a Table I.
