# #204 report: #183's floor and small-η* points below η = 10⁻⁶

Sprite `negative-mass-sprite2`, worktree `~/w204` (main at 9bd16fe, uncommitted). Nothing committed, pushed or posted. Files changed:
`notes/warp/conical_offgrid.py` (mode `--below`), `notes/warp/conical_global/src/offgrid.rs` (options only), `notes/warp/conical_offgrid.md`
(new section "Below η = 10⁻⁶ (#204)": D design, R results), new `notes/warp/conical_offgrid_i204_output.txt`. Raw folder:
`~/out204/raw/I204-negative-mass-sprite2/` (README, DESIGN.md, DESIGN_first.md, run and control logs, `dump_*` records, `sys/`, `work/`).
The design was saved as `~/out204/DESIGN.md` at 17:48 UTC and again, with amendment A1, at 17:57 (`DESIGN.md`; the first text is kept as `DESIGN_first.md`, a copy made at 17:57 of the 17:48 file),
before any run of record (stage a started 17:59). Amendment A2 (declared effects of three controls) is in the note only, written after stage a started and before any control ran.

## Answer

All numbers are **numerical evidence** (quad-double walks, x* of the locator); the map comparisons are **conditional** on #205.

- **S4 (4 `F->0` points, η* < 10⁻⁴):** all four end `F->0` at η* = 1.127e-6, 1.655e-6, 2.421e-5, 7.500e-5, equal to #183's to 6.4e-12 relative.
- **S23 (23 floor points with p rising), to 10⁻¹²:** 10 end at an η* with kind `F->0` (η* from 1.0185e-7 to 1.0597e-11): 5 at once
  (±1, 10⁴: 1.018474e-7; ±1, 3·10⁴: 5.290260e-9; (0.1, 10): 7.159684e-10) and 5 after the ladder below. **13 do not end by 10⁻¹²**: p(10⁻¹²)/p(10⁻¹⁰) is
  1.109 to 11.36 against the 10 % bar. So singularities below the floor are real at 10 of the 23 points. The first acceptance line is **not met** at 13 of 27.
- **The inner crossing.** At 5 of S23 (and 2 more of S188) the locator stops at x_c with kind `fold`, F/(xF′) = 0.6 to 1.0. Lowering its bound from 1e-18 to 1e-24 (the ladder, D3.6)
  lets the walk through, and it ends `F->0` at η* = x_c/r, r = 1.4266 to 1.4272 at F_∞ = ±1, 1.956 at (0.2, 30), 1.9986 at (0.01, 1) and 1.9996 to 1.9998 at the map points of F_∞ = 0.0025, 0.00125.
  So #205's η* ≈ x_c/2 holds as F_∞ → 0 and not at F_∞ = 1.
- **Extension to 10⁻³⁰ (not asked) for the 13:** `F->0` at 4.123324e-13 (±1, 10⁶) and 8.396840e-16 (±1, 10⁷); `TINYSTEP` for 8 (x = 2.139e-14, 4.394e-17, 1.741e-18, 8.505e-15, 2.190e-24); `FLOOR` still rising at 10⁻³⁰ for (0.75, 10⁴).
- **Lane x.** The library's `Walker` carries x as f64 and is not edited. Where it matters (below 10⁻¹², 7 of the 13) a separate walk in X = 2^M (x − b) (`xlane`, in `offgrid.rs`) goes further than the f64 walk;
  for the 10 ends above they agree to 1e-12 relative, so those do not depend on it.

## Acceptance

| criterion | result |
|---|---|
| each point ends at an η* with a kind, or at 10⁻¹² with p flat (|p(10⁻¹²)/p(10⁻¹⁰) − 1| ≤ 0.10, #183's bar moved down) | **NOT MET**: S4 4 of 4; S23 10 of 23 (`F->0` η*), 0 flat, 13 undecided (ratios above). 14 of 27 |
| a planted blow-up at 10⁻⁹ is located | **MET** (`plant_9`, double- and quad-double, through `verdict_p`): F″ = 2F³ x* error 0 (kind `F->inf`); FF″ + F′² = 0 error 7.0e-15 (dd), 1.9e-15 (qd) relative (kind `F->0`); planted log end reaches 10⁻¹² with p = 0.7 to 1e-12 |
| a control that inverts the locator's side fails | **MET**: `locator-side` fails `plant_9` (not located: `TINYSTEP` at 10⁻⁹), `repro183`, `map1pct`, `next_lane`, `lanes` |
| added: at f = 1e-8, 1e-9 the `F->0` η* is within 1 % of #205's map at F_∞ = 0.0025, 0.00125 | **MET**: +0.648 %, +0.167 % (1e-8), +0.906 %, +0.235 % (1e-9) against η_pred(c)(1 + A(c)F_∞); the zeroth-order η_pred is 6 % to 16 % off |
| reproduce two stored points through the new mode first | **MET** (`repro183`): (1, 10⁴) states at 10⁻², 10⁻⁴, 10⁻⁶ to 3.9e-29, (0.02, 1) η* to 6.4e-12 |
| each check has a `--mutate=` with declared fire set | 5 of 6 controls fired on their declared set only; `locator-side` was silent on `halving` and also failed `lanes` (declared before the run; kept) |
| lane stated, next lane on one point | quad-double for all walks, double-double check on the 27 (equal to 1e-9), octo-double at (1, 10⁴): 1.0184741984880987e-7 in all three |
| crate edits limited to `offgrid.rs`, default path bit for bit | **MET**: 818 grid lines equal those of a binary from the unmodified file (`work/bit_for_bit.py`) |
| pilot and stop condition | cost is small, so no subset: one quad-double point 4 s, double-double 0.2 s, octo-double 485 s; the whole record 1407 s at most per stage |

## Commands and exit codes (from `~/w204`; `OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1`, `nice -n 10`, at most 4 processes)

| command | exit |
|---|---|
| `cargo build --release --locked -j 4` (in `notes/warp/conical_global`; binary sha256 9eb9fcb5a844… for the record; c4f91bdd9d04… after the comments lost their issue numbers and one `clamp`) | 0 |
| the six gating checks without lanes, halving and next_lane, with the final binary (stage h) | 0, same PASS lines |
| `python3 notes/warp/conical_offgrid.py --below --nobuild --no-controls --only=inputs,repro183,plant_9,flat_test,lanes,next_lane,halving,map1pct,xlane` (stage a, 854 s; 9 of 9 pass) | 0 |
| the same `--only=notes_a` (b, 241 s), `notes_b` (c, 839 s), `notes_c` (d, 1223 s), `notes_d` (e, 767 s), `notes_f` (f, 1407 s), `notes_g` (g, 66 s) | 0 each |
| reruns with the final script: stage a (`a2`, 895 s) and `notes_a` (`b2`, 227 s): equal to a and b line for line, times apart | 0, 0 |
| `… --below --nobuild --controls-only --controls=locator-side,plant-shift --logdir=<raw>/ctl` (p1, 1964 s) | 1 (`locator-side` silent on `halving`, extra `lanes`) |
| `… --controls=eq-coeff,flat-side` (p2, 913 s) | 1 (first `eq-coeff`: extra `notes_a`, a `KeyError` on a `NOSTART` record, fixed in `at_x`) |
| `… --controls=eq-coeff,map-scale,xlane-off` (p3, 1770 s; `eq-coeff` rerun) | 0 |
| `work/bit_for_bit.py` (new binary against one built from the unmodified `offgrid.rs`) | 0 |
| `work/regress_default.py` (options off against #183's stored records) | 1: class, kind, η*, bar equal at 818 of 818; `est` differs at 339 and `steps` at 18, the same for the unmodified crate (the library pins of #216), floor states within 9.6e-23 |

## What failed or disagrees

1. Acceptance line 1 is not met for 13 of 27 points (above). The bar of 10 % over two decades was taken from #183 before the runs; at 25 % three of the 13 ((0.15, 30), (0.2, 100), (0.75, 10⁴)) would count as flat. Not changed.
2. `locator-side`: declared set was `repro183`, `plant_9`, `halving`, `map1pct`, `next_lane`. Silent on `halving` (one `SINGULAR` end survives at (0.2, 30) on the ctl grid, and both halvings agree), extra `lanes` (dd and qd differ by 1.8e-9 there).
3. `eq-coeff` first run: extra failure of `notes_a` (a script defect, not a check). Fixed, rerun in p3, first log kept (`ctl/ctl_eq-coeff_first_EXTRA_notes_a.log`).
4. Amendments before the record, in the note: A1 (the planted pair is a = 2³⁴, δ = 10⁻⁷, bar 1e-18, after the first choice lost 7e-12 to conditioning; the f64 walk of the pair is `NONFINITE` at its first step and not `TINYSTEP`; the ladder replaced "second pass if built"), A2 (declared effects completed from one-point runs). Pilots before the design are disclosed in D0 (not saved as files except the octo-double and lane logs).
5. The script changed after stage a started: declared sets (A2), the `NOSTART` guard, added `notes_d`, `notes_f`, `notes_g`, the `e` argument of `ladder`, `is_flat`'s default bars, `at_x` without a `deep` key, and a docstring. No record point is affected; stages a and b were rerun with the script of that moment and agree. Final sha256 of the script at the last edit: see `sys/final_script_sha_after_g.txt` (the docstring edit came after it).
6. Options reach the binary as `--mutate=KEY=VALUE` names (`deep=`, `deep-rstop=`, `deep-tiny=`, `plant=`, `xlane=`) because `src/bin/offgrid.rs` is outside the brief. A `--deep` flag there would be cleaner.
7. `xlane_walk` in `offgrid.rs` duplicates the loop of `hp_walk` (about 200 lines) because `hp_walk` cannot take another coefficient source and `hp.rs` is not to be edited. It should be reviewed, and replaced when #309 moves the walker.
8. The first comment on #204 (#185's `floor15` flow on the 188 floor points; outward orbits of `iia_exists` to η = 200) is not done. S188 here is #183's flow walked to 10⁻¹²: 13 `F->0`, 162 flat, 13 undecided.
9. `X:` is a rule of mine (kind other than `F->0`, F/(xF′) in [0.4, 1.6]); the ladder passes all 7 `X:fold` ends of S188 to `F->0`, but whether the 0.4 to 1.6 window is the right one is not tested.
10. At the first-pass walks the double-double lane reads the crossing as a `fold` at (0.00125, 73.31): 2.000045e-9 against quad-double's `F->0` at 1.000130e-9 (stage g). The record's map check at that point rests on the quad-double fit window.
11. At f = 1e-10 and 1e-11 the walk is +1.22 % and +1.60 % above the first-order map at F_∞ = 0.0025 (+0.32 %, +0.42 % at 0.00125): the map is inside 1 % only through f = 1e-9 at the larger F_∞. No bar was set there.
12. TINYSTEP ends of the extension (8 points) are not located: they are within 0.05 % of x_c/1.4266 (the F_∞ = 1 ratio) but that is a consistency, not a measurement.

## Recommended follow-ups

1. Decide the 9 points still open below 10⁻¹² ((±1, 3·10⁶ … 10⁸), (0.15, 30), (0.2, 100), (0.75, 10⁴)): a locator with a relative bound and an octo-double lane, or the series in ln η near the end.
2. Do the first comment's task (#185's `floor15` on S188 and the outward orbits).
3. Put x in lane precision into the library walker (with #309) and delete the duplicate loop; add the CLI flags in `src/bin/offgrid.rs`.
4. Derive r(F_∞) (x_c/η* = 1.4266 at F_∞ = 1, 2 as F_∞ → 0) and the pair's distance from the axis, which the locator only brackets (1e-24 to 1e-18).
5. Extend the map comparison below f = 1e-9 with the second-order term of #205 (its b in c*(F_∞; f), 100 to 194 at f = 1e-5 to 1e-7), since the first-order map leaves +1.2 % to +1.6 % at F_∞ = 0.0025.
6. The 162 flat points of S188 drift in p by up to 10 % per two decades; walk them to 10⁻³⁰ with the ladder before calling them log ends.
