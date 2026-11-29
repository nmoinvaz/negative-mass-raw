# I298-dh610: G's settled mass against delta and its stall member at D = 5, 6

Machine: dh610-fedora (Fedora, 20 cores, 62 GB, shared with a choptuik-large-d run). Issue: https://github.com/nmoinvaz/negative-mass/issues/298
Code: negative-mass branch `wip/i298-settled-delta-d56` (worktree `~/Source/negative-mass-i298`), `notes/wormhole_evolution/settled_mass_delta_d56.py` at **0e2a8ae**. Python `~/Source/negative-mass-venv314/bin/python`.
#246's raw folder `I246-dh610` is read only. Status words as in AGENTS.md: every mass and member parameter is *numerical evidence*.

**Status: criteria declared (2026-11-28 16:06 local), before any run of record.** The code of every run of record is 0e2a8ae; the README, the bars, the planted cases and the mutations below were written after the development set (`dev/`) and before `runs/`.

## The brief, the coordinator's rulings

- Issue #298: (1) M_settled is one function of the member's radius at departure for six delta, or the failure is reported with the residuals; (2) the member at departure agrees at two h to 1e-4 relative; each check has a `--mutate=` whose effect is computed in a development run first; planted truth first (#246's planted Tangherlini through the same chain).
- delta = 1e-11, 1e-10, 1e-9, 1e-8, 1e-7, 1e-6 at both D (at least 10 times the roundoff floor of p*_h, #227: 2e-13 at D = 5, 1e-12 at D = 6). The coordinator's first list had 1e-4; **1e-4 is replaced by 1e-7 (ruling 2026-11-28): 1e-4 has no stall (t_dep sits at the reading's floor t = 6.0), so it is outside the relation's regime.** Pass 1's runs at 1e-4 are kept as a development record (`dev/pass1/*/e4`, `dev/analysis_pass1_1.log`): D = 5 M = 0.2116 and D = 6 M = 0.3625 at the finest h, member not defined.
- h: #246's finest two per D for the relation and the acceptance: D = 5: 0.0035355 (k = 1), 0.0017678 (k = 2); D = 6: 0.0025 (k = 1), 0.00125 (k = 2). **k = 0 (#246's coarsest h: 0.0070711 at D = 5, 0.005 at D = 6) is run for the observed order in h only; it is in no fit and no gating check except RUNS, SETT and REP.** p*_h from #246 (`runs/pstar/`; D = 5, k = 0 has hi - lo = 2.9e-12, 29 % of delta = 1e-11: the orders at e = 11, 10 at D = 5 are affected).
- D = 6, delta = 1e-11 runs with **dxp = 18** (#246's 14 ends the chain at 'columns exhausted' at e^{-f} = 3.4e8, 84 % of the limit). Control (ruling 2026-11-28): at D = 6, h = 0.0025, delta = 1e-8, where both chains reach the limit, dxp = 18 gives **all 15 arrays of series.npz bit for bit equal** to dxp = 14 (`dev/dxp18_ctl/ctl_dxp.log`, `scripts/ctl_dxp.py`); at delta = 1e-11 the dxp = 14 series is a bit-identical prefix of the dxp = 18 one at both h (`dev/dxp18_ctl/ctl_dxp_e11.log`). The dxp = 18 chains reach the limit (F_end 4.02e8).
- One D = 6, h = 0.00125 chain (9 to 15 GB) at a time (lock in `scripts/run1.sh`, `scripts/planted1.sh`). Nothing is stopped for memory; another project's process is never touched; an OOM kill is recorded on the issue with the journal line (one occurred, 14:13 on 2026-11-28, another project's rustc; `posts/02_oom.md`).

## What is run (the runs of record, `runs/`)

- 72 jobs: D = 5, 6; k = 0, 1, 2; e = 11, 10, 9, 8, 7, 6 (delta = 10^-e); a chain and a pair each. Lane queues `scripts/queue_rec_lane0-3.txt` through `scripts/lane.sh` and `scripts/run1.sh` (2 h `timeout` per job; a finished run is skipped; an earlier log is kept as `.run<i>`), four transient systemd user units (`nm-i298-rec-l<i>`), nice 10, NUMBA_NUM_THREADS=1. Stop condition: a single job not finished in 2 h is stopped and reported.
- **chain** (`job`): #246's `job_cmd` unchanged: fates at p*_h -/+ delta, then #41's chain to e^{-f} = 4.0e8 (K = 28, dxp = 14; 18 at D = 6, e = 11) at A = p*_h - delta. M = plateau mean of M_AH over the last 1.0 of x+ (`plat1`).
- **pair** (`member`): #266's `member_cmd` at ND = 3, 4: the two runs p*_h -/+ delta through `throat_locus.sweep` (tcap 34, profile slices every 0.5 in t from t = 3), then #267's reading: t_dep = first t >= 6 at which the pair's odd part reaches 1e-3 of r_th (the unstable mode); the member (r_th, s_th, gamma_1) is read on the pair's mean profile by #225's `slice_masses` and `fit_asym` (`b.member_at`, imported), r_th is the minimum of r on the slice; dr_th/dtau is #255's local slope. The reading is *defined* if t_dep > 6.05.
- Planted: `planted --cases=5G,5W,6G,6W` (below), one unit, after the pass; the mutations on the record (`mut/`).

## Declared checks

Gating unless marked ph. Bars are fixed here; a failed check is a result.

| id | statement | bar |
|---|---|---|
| RUNS | all 36 (D, k, e) chain and pair runs of the record finished with rc 0 and are readable | exact |
| SETT-5, SETT-6 | every chain ends at the limit (status limit, e^{-f} in [2.0e8, 4.03e8)), horizon >= Nc/8 cells from the box edges, plateau change over the last 1.0 <= 1e-4, mean horizon flux over the last 0.5 <= 1e-5 | #246's RC5 and RC8 at K = 28 |
| REP | the chain at delta = 1e-8, 1e-6 reproduces #246's plateau and both lifetimes (k = 0, 1, 2; both D) | 1e-10, lifetimes exactly |
| SIX-5, SIX-6 | the member at departure is defined (t_dep > 6.05) at all six delta at both h | exact |
| HST-r-D, HST-g-D | r_th and gamma_1 at departure agree at the two h (k = 1, 2) to 1e-4 relative, every delta (acceptance 2) | 1e-4 |
| FUNC-a-D | M is single valued in r_th(dep): over the delta with a defined member (ordered by delta) every step of r_th is resolved (>= 3 times the h difference of r_th) and M moves the same way, at both h | exact |
| FUNC-b-D | the points of both h (12) lie on one quadratic M = c0 + c1 x + c2 x^2, x = r_th^(n-1), to 2 times the largest h difference of M (acceptance 1) | 2 x max_e \|M(k=1) - M(k=2)\| |
| PROP-D | M follows the member's scale: M / r_th^(n-1) is constant over the delta at each h | 5e-3 relative spread |
| TRAJ-ph | the pair's mean r_th at t = 9, 10, 11 is the same for every delta whose odd part is below 3e-4 | 2e-5 |
| ORD-ph | observed order in h of r_th(dep) and M over k = 0, 1, 2 in (1.5, 2.5) | band |

Printed, not checked: t_dep, r_th, gamma_1, dr_th/dtau, the static member's fit rms, M, M / r_th^(n-1), the local exponent d ln M / d ln r_th, t_dep per decade, leave-one-delta-out errors of the quadratic, the relation M / r_th^(n-1) - M_S = a gamma_1 + b gamma_1^2 (+ c dr_th/dtau) of #266 and #283 refitted (post hoc, 6 points: a description, not a test), the readings at epsilon = 1e-2.

Answer rule: acceptance 1 is *met* if FUNC-a and FUNC-b pass at both D; if FUNC-a passes and FUNC-b fails, M is single valued in r_th but not on the declared quadratic, and the residuals are reported; if FUNC-a fails it is not a function. Error bars are kept apart: the h terms are the differences between the two resolutions of this code (the orders say they are truncation), the roundoff scatter is #246's (0.003 to 0.12 of the h difference, not remeasured), a delta term is physical.

## Planted cases (before the real data)

Run by `planted` (`dev/planted/`; all pass in development):
- **PT0, PT1** (#246's, through the same chain, `d56.planted_checks`): the exact Tangherlini in the stretching gauge, four h each, K = 28: D = 5 and 6, G-like (lam 0.73, 1.19; kp 1.9, 1.75 = #246's) and **W-like (new: lam 0.79, kp 1.74 at D = 5; lam 1.43, kp 1.45 at D = 6, the horizon radius and stretching of the delta = 1e-11 runs, where M is largest: 0.31, 1.46)**. Bars #246's: M error <= 3e-4 of M_exact at the finest h, orders in (1.75, 2.25). Development: errors at the finest h 3.4e-6, 3.3e-6 (D = 5), 5.8e-6, 7.0e-6 (D = 6); orders 1.92 to 2.08.
- **FLX** (the first-law integrand), **PMEM** (planted static members r_th 1.0 to 2.0, gamma_1 0 to 0.3 at D = 5, 6, finest h, through `slice_masses`, `fit_asym` and the parabolic throat minimum; the numerical static member stands in for GGS09a's D = 4 closed form, so the ODE is shared with the fit: bars gamma_1 1e-5, r_th 1e-6 relative; development 7e-7, 7e-14), **PDEP** (a planted growing pair through `departure_time`, bar 2e-5; development 2e-7), **PFUN** (the function tests: a quadratic passes FUNC-a and FUNC-b, r_th relaxing then rising fails FUNC-a, a cubic fails FUNC-b), **PHST** (2e-5 passes, 3e-4 fails), **PPROP** (constant passes, a 3 % drift fails).

## Mutations (effects computed on the development set, `dev/mut/`, before this declaration)

`analyze --mutate=NAME` (and `planted --mutate=NAME`, `NAME@5G` runs the D = 5 Tangherlini) must fail exactly the set in the driver's `MUTATIONS` (the baseline plus the effect below). The baseline in development fails HST-r-5, HST-g-5, HST-r-6, HST-g-6, FUNC-b-5, PROP-5, PROP-6 and the post hoc ORD-ph-5, ORD-ph-6. Checks that fail without a mutation cannot show a new failure: for them a planted check shows that the test can pass and fail (PHST, PPROP, PFUN) and a loosened bar (`hst_loose`, `prop_loose`, `func_loose`) shows it can stop failing.

baseline (no mutation): HST-r-5, HST-g-5, HST-r-6, HST-g-6, FUNC-b-5, PROP-5, PROP-6, ORD-ph-5, ORD-ph-6

| mutation | checks that fail beyond the baseline | checks that stop failing |
|---|---|---|
| `dep_eps` | PDEP | none |
| `e_swap` | FUNC-a-5, FUNC-a-6, FUNC-b-6 | none |
| `eps_dep` | FUNC-b-6 | none |
| `fa_nosign` | PFUN | none |
| `flux_sign` | FLX | none |
| `func_loose` | PFUN | FUNC-b-5 |
| `g_off` | none | none |
| `h_off` | none | none |
| `hst_loose` | PHST | HST-r-5, HST-g-5 |
| `mass_exponent` | PT1-5G | none |
| `n_exp` | FUNC-b-6 | none |
| `pmem_sign` | PMEM | none |
| `prop_exp` | none | none |
| `prop_loose` | PPROP | PROP-5, PROP-6 |
| `rc_fake` | RUNS | none |
| `rep_shift` | REP | none |
| `rth_side` | none | ORD-ph-5, ORD-ph-6 |
| `short_limit` | SETT-5, SETT-6 | none |
| `t_floor` | SIX-5, SIX-6 | none |
| `tang_kappa` | PT0, PT1-5G | none |

`h_off`, `g_off` and `prop_exp` raise the differences the HST and PROP details print (3e-4 relative; the exponent n for n - 1) but change no verdict, because those checks already fail. `rth_side` reads the collapse side's own throat radius (#225's literal reading): no gating verdict changes, the post hoc order test stops failing.

## Expected at the record (the development set's verdicts; the runs of record are expected to equal it bit for bit)

Pass: RUNS, SETT-5, SETT-6, REP, SIX-5, SIX-6, FUNC-a-5, FUNC-a-6, FUNC-b-6 (residual 4.64e-3 against its bar 4.73e-3: by a hair), TRAJ-ph (1e-7), the planted checks. Fail: HST-r-5, HST-g-5 (r_th 0.8e-4 to 1.5e-4, gamma_1 up to 1.1e-4), HST-r-6, HST-g-6 (0.8e-3 to 2.4e-3), FUNC-b-5 (4.45e-4 against 3.24e-4), PROP-5 (3.0 %), PROP-6 (40 %), ORD-ph-5 and ORD-ph-6 (orders 2.0 to 2.3 except e = 10, 11, where the roundoff of p*_h and of the pair enters: 3 to 4). The exit code of `analyze` is 1 by these failures.

## Development record (all in `dev/`, none of it a run of record)

- `ctl_member_d4`: the member reading on #267's D = 4 run (delta = 1e-8, h = 0.01): t_dep 13.61485, r_th 1.00287748, gamma_1 0.04831510 against the printed 13.615, 1.002877, 0.048315 (within half a unit of the last digit). `dev/ctl_pair_d4`: the pair path rerun at D = 4, h = 0.02 here against #267's Mac run: not bitwise (t_dep 1.7e-6, r_th 4e-9 relative, gamma_1 2e-10; declared pass 1e-4, 1e-6, 1e-6).
- `dev/pilot` (D = 6, h = 0.0025, e = 8, 11), `dev/pass1` (48 jobs: D = 5, 6; k = 1, 2; e = 11, 10, 9, 8, 6, 4; analysis `dev/analysis_pass1_1.log`), `dev/pass1b` (D = 5, 6: e = 7 at k = 1, 2; k = 0 at all six; D = 6, e = 11 with dxp = 18; 30 jobs), `dev/analysis_dev_1.log` (the set the checks and the mutations were read on: `dev/pass1b` over `dev/pass1`), `dev/planted` (D = 5: 102 s; D = 6: 245 s), `dev/mut` (20 mutations, analysis and planted), `dev/mut_old` (a first, analysis-only version).
- Cost: chain 66 s (D = 6, h = 0.0025) to 450 s and 15.5 GB (D = 6, h = 0.00125, e = 11); pair 120 to 450 s and 0.3 GB.
- The chain at delta = 1e-8, 1e-6 equals #246's bit for bit at both D and all three h.

## Files

`README.md` (this), `posts/` (issue posts), `runs/` (`pstar/`: #246's p*_h; the runs of record), `dev/`, `mut/` (mutations on the record), `scripts/` (`run1.sh`, `lane.sh`, `queue_*.txt`, `mutlane.sh`, `mut_table.py`, `planted1.sh`, `ctl_*`, `plot_settled_mass_delta_d56.py` with the vendored `data_graphs.py`, `dev_scratch/`), `figures/`.

## Corrections after the declaration (nothing declared was moved)

- **`rth_side`.** The effect declared above for it ("no new failure; ORD-ph-5, ORD-ph-6 stop failing") was read from a mutated analysis that stopped at the post hoc relation (the collapse-side reading had no speed: `LinAlgError`), in
  development and on the record (`dev/mut/rth_side.an.{log,err}.run1`, `mut/rth_side.an.{log,err}.run1`); the ORD-ph lines printed after the stop never ran. The reading got its speed and fit rms in code 5d0e911 and the mutation was rerun on both
  sets: no gating verdict changes and ORD-ph still fails; its declared set in the driver is the baseline's. Every other mutation has the effect declared above.
- **Report-only code** (5d0e911): the printed Richardson block of `analyze`. No check, bar, window or mutation other than `rth_side` changed; `runs/analysis_record_1.log` (0e2a8ae) and `runs/analysis_record_2.log` (5d0e911) have the same verdict lines.
- The runs of record equal the development set bit for bit (`runs/cmp_rec_dev.log`: chains 36 of 36, pairs 36 of 36; the D = 6, delta = 1e-11 chains differ in dxp, 18 against 14, by ruling).

## Results of record (2026-11-28; code 0e2a8ae for every run and check, 5d0e911 for the analysis and `rth_side`)

- 72 of 72 jobs rc 0. `analyze`: 22 checks (6 post hoc), 7 gating failures, as in the development set: HST-r-5, HST-g-5, HST-r-6, HST-g-6, FUNC-b-5 (4.45e-4 against 3.24e-4), PROP-5, PROP-6; ORD-ph-5, ORD-ph-6 fail (post hoc). Passing: RUNS, SETT-5, SETT-6, REP, SIX-5, SIX-6,
  FUNC-a-5, FUNC-a-6, FUNC-b-6 (4.64e-3 against 4.73e-3), TRAJ-ph. `planted`: 11 of 11 pass. Mutations: 40 of 40 mutated runs match their declared sets (`mut/`, `mut/mut_table_record.md`).
- Time and memory: chain 7 to 500 s, 0.4 to 15.1 GB; pair 18 to 864 s, 0.2 to 0.4 GB (the D = 6, h = 0.00125 chains 200 to 500 s). The runs took the four lanes about 55 minutes; `runs/planted` 318 s.
- Two OOM kills on dh610, not mine (14:13: rustc, 33 GB; 16:36: python `form_s.py`, 26.8 GB): `posts/02_oom.md`, `posts/05_oom2.md`.
- The note, the output of record and the figure are in negative-mass `notes/wormhole_evolution/settled_mass_delta_d56*`; the figure's script and table are `scripts/plot_settled_mass_delta_d56.py` and `figures/settled_mass_delta_d56_table.txt`.
