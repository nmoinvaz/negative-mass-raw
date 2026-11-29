**Every pair (F_∞ ≠ 0, C real) is realized as a germ at infinity.** For each pair and each integer η₀ ≥ η_R(F_∞, C) there is a solution of N = 0 on [η₀, ∞) with that limit and that C, and (G₀, ζ₀) ↦ (F_∞, C) at fixed η₀ is injective and open. η_R is ≤ 200 for 263 of 980 tabulated pairs (maximum 1319640) and for 126 of 136 pairs on #167's F values with |C| ≤ 3000; the throat is not touched and the No of #167 and #183 stands.

| acceptance line | result | verdict |
|---|---|---|
| 1. injective and open, or a solution for every pair | Both. Theorem D: every pair, exact rational certificate plus Poincaré–Miranda (**certified**, conditional on the assumed facts of note §10). Theorem E: injective on Theorem A's class, open on the interior by invariance of domain (**proved**, with non-explicit analytic constants) | met, conditional |
| 2. planted first, same argument | plant (ln G)′ = 4σ, ζ′ = −2ζ − 4σ(g + 7) has a closed form: integrator agrees with the closed form to 4.55e-13 in c and 5.55e-15 relative in G; same certificate function: 6 targets inside certified and found, 3 outside refused; the rate-1 plant is rejected | met |
| 3. a check per constant, each with `--mutate=` | 17 checks, 18 mutations, each fires on its declared checks and no others. Not covered: k, k′, k″ of Theorem E are existence constants and have no check; `jacobian` (det/η₀² in [0.8902, 1.1320]) is numerical evidence for openness, not part of the proof | partly met |

**What ran.** `conical_params.py` (sha256 `0a12853e12f4a142`, frozen before the run), one process, nice 10: exit 0, 17 passed 0 failed, 18 of 18 controls fired on target only (each mutated run exits 1), wall 8:19.92, maximum resident 122552 KB. It includes #168's `conical_attraction.py --only=…` (6 of 6). `direct_n` integrates N = 0 itself (shares N with the rest, not the reduced system, the fixed-point root or the link) and agrees with the series to 2.7e-15 and 4.1e-15. Agreement with #168: M11's F_∞ differs by 0.0e+00, its C by 1.7e-10.

**Raw.** [negative-mass-raw](https://github.com/nmoinvaz/negative-mass-raw) `I180-rpi5/` at 33cb4027: README (route, amendments A1–A12), `logs/` (stdout, `time -v`, 18 control logs, `eta_table.csv`, `table_stats.txt`), `eta_R_vs_C.svg`, `dev/`.

**Failed or disagrees.**
- Four development controls ended in a Python exception before the freeze (faces-swap, Gb-low and c-nozeta: a `None` in the η_R printout; phi-noz: a singular matrix in `newton_solve`). The fixes touch the printout and the solver's failure return, no threshold; the four were rerun for full target sets. The script now records an exception as a failed check.
- At C = 0, η_R equals ⌈√(1000(1 + F_∞²))⌉ for 27 of 28 values of F_∞; at F_∞ = 3 it is 101, not 100.
- The pairs above 200 are many: 717 of 980 tabulated pairs need η₀ > 200, up to 1319640. Pairs of #167 and #183 started at η = 200 from the series may lie outside what is certified here.
- The computer-assisted parts have had no independent review (first task below).
- Miranda 1940 and Brouwer 1912 are cited and *(unverified)*. Theorem A, Lemma 2 and Theorem B of #168 and N = 8ρ⁶D are assumed.
- Two draft statements of the note were wrong against the logs (the jacobian grid, a scaling remark) and were corrected; the figure `eta_R_vs_C.svg` was checked by text extents only, not rendered.

**Commits.** `wip/i180-conical-params`: d95d81d (script, frozen), 9f1de11 (note, output), ebf31f4 (figure pointer). Raw 33cb4027. Proposed text for `conical_attraction.md` and `conical_global.md` is in note §8, not applied; lemmas J1–J6 for #135 in §9.

**Recommended tasks**
- Independent review of #180's certificate and Proposition 6: a second implementation (no `conical_params` or `ca.*` import) recomputes η_R on the 980 pairs and the five integrals' bounds; fails if any η_R differs or if a planted break of R is not caught; depends on nothing.
- Start of #167 and #183 against η_R: for the pairs with η_R > 200, integrate the certified solution from η_R down to 200 and compare with the series start the scans used; fails if the states differ by more than the series truncation estimate; depends on #167, #183.
- Lean statements for J1–J6 (#135): state the six lemmas of note §9 with every hypothesis; fails if a lemma compiles with a hypothesis dropped; depends on #135.
- Explicit constants for Theorem E: compute k, k′, k″ on the box by interval arithmetic and check Ξ ≤ εΞ numerically; fails if a constant exceeds its interval bound; depends on this note.
- Verify the Miranda and Brouwer citations against the publishers; fails if a page or title differs; no dependencies.
