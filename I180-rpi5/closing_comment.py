#!/usr/bin/env python3
"""Write logs/closing_comment.md for #180 from the logs of the run of record. Every number is parsed, none typed.

Usage: python3 closing_comment.py <code-repo-notes-warp-dir> <raw-commit-of-logs>
"""
import glob, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
NOTES, RAWC = sys.argv[1], sys.argv[2]
out = open(os.path.join(NOTES, "conical_params_output.txt"), encoding="utf-8").read()
tm = open(os.path.join(HERE, "logs", "run01.time"), encoding="utf-8").read()
ts = open(os.path.join(HERE, "logs", "table_stats.txt"), encoding="utf-8").read()


def grab(pat, text=out, g=1):
    m = re.search(pat, text)
    assert m, f"no match for {pat!r}"
    return m.group(g)


npass = int(grab(r"checks: (\d+) passed, 0 failed"))
nfired = len(re.findall(r"^\[FIRED\]", out, re.M))
assert "controls: all fired on target only" in out and nfired == len(glob.glob(os.path.join(HERE, "logs", "ctl_*.rc")))
assert all(open(f).read().strip() == "1" for f in glob.glob(os.path.join(HERE, "logs", "ctl_*.rc")))
assert grab(r"Exit status: (\d+)", tm) == "0"
wall = grab(r"(?m)Elapsed \(wall clock\).*: ([\d:.]+)\s*$", tm)
rss = int(grab(r"Maximum resident set size \(kbytes\): (\d+)", tm))
dc, dg_ = grab(r"max \|dc\| = ([\d.e+-]+)"), grab(r"max \|dG/G\| = ([\d.e+-]+)")
inside, outside = grab(r"the (\d+) targets with the exact preimage"), grab(r"preimage inside the box are certified \(True\), the (\d+) outside refused \(True\)")
n980 = int(grab(r"eta_table: (\d+) pairs"))
le200, le1000, mx = (int(grab(p)) for p in (r"eta_R <= 200 for (\d+)", r"<= 1000 for (\d+)", r"max eta_R = (\d+)"))
m11dF, m11dC = grab(r"M11 1\.0010119468011742, diff ([\d.e+-]+)"), grab(r"link_m11:.*?C = F \(F\^2 \+ 15 - c\)/4 = [\d.-]+[^;]*?diff ([\d.e+-]+)")
jmin, jmax = grab(r"min ([\d.]+), max ([\d.]+) \(in", g=1), grab(r"min ([\d.]+), max ([\d.]+) \(in", g=2)
directs = re.findall(r"diff ([\d.e+-]+) \(<= 1e-13\)", out)
sub = re.search(r"#167's F values, \|C\| <= 3000: (\d+) pairs, eta_R <= 200 for (\d+), max \(([\d.]+), ([\d.]+), (\d+)\)", ts)
npair167, le200_167, mx167 = int(sub.group(1)), int(sub.group(2)), sub.group(5)
floor_ex = grab(r"for (\d+ of \d+) values of F; others \[\(([\d.]+), (\d+), (\d+)\)\]", ts, 1)
fx = re.search(r"others \[\(([\d.]+), (\d+), (\d+)\)\]", ts)
sha = subprocess.check_output(["sha256sum", os.path.join(NOTES, "conical_params.py")], text=True).split()[0]
code = subprocess.check_output(["git", "-C", NOTES, "log", "--format=%h", "-3"], text=True).split()
assert len(code) == 3 and npass == 17 and nfired == 18 and n980 == 980

body = f"""**Every pair (F_∞ ≠ 0, C real) is realized as a germ at infinity.** For each pair and each integer η₀ ≥ η_R(F_∞, C) there is a solution of N = 0 on [η₀, ∞) with that limit and that C, and (G₀, ζ₀) ↦ (F_∞, C) at fixed η₀ is injective and open. η_R is ≤ 200 for {le200} of {n980} tabulated pairs (maximum {mx}) and for {le200_167} of {npair167} pairs on #167's F values with |C| ≤ 3000; the throat is not touched and the No of #167 and #183 stands.

| acceptance line | result | verdict |
|---|---|---|
| 1. injective and open, or a solution for every pair | Both. Theorem D: every pair, exact rational certificate plus Poincaré–Miranda (**certified**, conditional on the assumed facts of note §10). Theorem E: injective on Theorem A's class, open on the interior by invariance of domain (**proved**, with non-explicit analytic constants) | met, conditional |
| 2. planted first, same argument | plant (ln G)′ = 4σ, ζ′ = −2ζ − 4σ(g + 7) has a closed form: integrator agrees with the closed form to {dc} in c and {dg_} relative in G; same certificate function: {inside} targets inside certified and found, {outside} outside refused; the rate-1 plant is rejected | met |
| 3. a check per constant, each with `--mutate=` | {npass} checks, {nfired} mutations, each fires on its declared checks and no others. Not covered: k, k′, k″ of Theorem E are existence constants and have no check; `jacobian` (det/η₀² in [{jmin}, {jmax}]) is numerical evidence for openness, not part of the proof | partly met |

**What ran.** `conical_params.py` (sha256 `{sha[:16]}`, frozen before the run), one process, nice 10: exit 0, {npass} passed 0 failed, {nfired} of {nfired} controls fired on target only (each mutated run exits 1), wall {wall}, maximum resident {rss} KB. It includes #168's `conical_attraction.py --only=…` (6 of 6). `direct_n` integrates N = 0 itself (shares N with the rest, not the reduced system, the fixed-point root or the link) and agrees with the series to {directs[0]} and {directs[1]}. Agreement with #168: M11's F_∞ differs by {m11dF}, its C by {m11dC}.

**Raw.** [negative-mass-raw](https://github.com/nmoinvaz/negative-mass-raw) `I180-rpi5/` at {RAWC}: README (route, amendments A1–A12), `logs/` (stdout, `time -v`, 18 control logs, `eta_table.csv`, `table_stats.txt`), `eta_R_vs_C.svg`, `dev/`.

**Failed or disagrees.**
- Four development controls ended in a Python exception before the freeze (faces-swap, Gb-low and c-nozeta: a `None` in the η_R printout; phi-noz: a singular matrix in `newton_solve`). The fixes touch the printout and the solver's failure return, no threshold; the four were rerun for full target sets. The script now records an exception as a failed check.
- At C = 0, η_R equals ⌈√(1000(1 + F_∞²))⌉ for {floor_ex} values of F_∞; at F_∞ = {float(fx.group(1)):g} it is {fx.group(2)}, not {fx.group(3)}.
- The pairs above 200 are many: {n980 - le200} of {n980} tabulated pairs need η₀ > 200, up to {mx}. Pairs of #167 and #183 started at η = 200 from the series may lie outside what is certified here.
- The computer-assisted parts have had no independent review (first task below).
- Miranda 1940 and Brouwer 1912 are cited and *(unverified)*. Theorem A, Lemma 2 and Theorem B of #168 and N = 8ρ⁶D are assumed.
- Two draft statements of the note were wrong against the logs (the jacobian grid, a scaling remark) and were corrected; the figure `eta_R_vs_C.svg` was checked by text extents only, not rendered.

**Commits.** `wip/i180-conical-params`: {code[2]} (script, frozen), {code[1]} (note, output), {code[0]} (figure pointer). Raw {RAWC}. Proposed text for `conical_attraction.md` and `conical_global.md` is in note §8, not applied; lemmas J1–J6 for #135 in §9.

**Recommended tasks**
- Independent review of #180's certificate and Proposition 6: a second implementation (no `conical_params` or `ca.*` import) recomputes η_R on the {n980} pairs and the five integrals' bounds; fails if any η_R differs or if a planted break of R is not caught; depends on nothing.
- Start of #167 and #183 against η_R: for the pairs with η_R > 200, integrate the certified solution from η_R down to 200 and compare with the series start the scans used; fails if the states differ by more than the series truncation estimate; depends on #167, #183.
- Lean statements for J1–J6 (#135): state the six lemmas of note §9 with every hypothesis; fails if a lemma compiles with a hypothesis dropped; depends on #135.
- Explicit constants for Theorem E: compute k, k′, k″ on the box by interval arithmetic and check Ξ ≤ εΞ numerically; fails if a constant exceeds its interval bound; depends on this note.
- Verify the Miranda and Brouwer citations against the publishers; fails if a page or title differs; no dependencies.
"""
open(os.path.join(HERE, "logs", "closing_comment.md"), "w", encoding="utf-8").write(body)
print(body)
