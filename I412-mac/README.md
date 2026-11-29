# I412-mac: why #382's and #395's start-gain slopes at B = 0.175, h = 0.005 differ

Machine: the coordinator's Mac (`negative-mass-mac-i396-me`). Issue: https://github.com/nmoinvaz/negative-mass/issues/412
Code: branch `wip/i396-edge-mass` of nmoinvaz/negative-mass, `notes/wormhole_evolution/settled_mass_prompt_gain412.py` at acdc838 (imports #395's
`settled_mass_prompt_edge.py` and #382's `settled_mass_prompt_fate.py`, read only). Stored records only: `I382-mac/points`, `I395-mac/points` and the two
folders' ET-edge brackets, all read only. Nothing is re-evolved. Written before the checks on the records were run.

**Disclosure.** Before this file was written the stored rows of B = 0.175, h = 0.005 were listed once (A, label, start of run 2) to learn what is stored. No fit, slope,
gain or interpolation was computed from them. The planted checks and their mutations were run on synthetic laws laid on the real distances of #382's six reads.

## Question

#382 (`edgescale`) fitted start x+ of the second trapped run = c + s ln(dist) over six RC reads at B = 0.175, h = 0.005: s = -0.9255, rms 0.017. #395's SG2 predicted from it
the start gain between edge - 1e-6 and edge - 1e-8: s ln 100 = 4.262, bar 3 sqrt 2 rms = 0.071. #395's two stored records gave 4.345 (implied s = 4.345 / ln 100 = -0.9435),
0.083 off, outside the bar. At h = 0.01 the same check passes (4.34 against 4.343). Reconcile the two slopes to 0.01, or name the cause: points used, window, reader.

## Definitions

- **Start of run 2** of a record: `stretches[1][0]` (#381's reader, as in #382's `es_rows` and #395's `start2`). The mutation `sg_end` reads the end.
- **Edge** of #382: the midpoint of `I382-mac/bisect/B0.175_h0.005_dn_et.json` (lo, hi). Edge of #395: `edge` of `I395-mac/edge/B0.175_h0.005.json` (the midpoint of
  its a_non, a_et). Distance d = edge - A. The two edges differ by 2.07e-11; each bracket is 6e-11 and 9.6e-11 wide; the **common bracket** is the overlap of the two.
- **#382's six reads**: `es_rows` of #382's code (kind `bise` rows with two or more stretches, 2 bracket widths <= d <= 1e-4 A). Its line: `es_fit`.
- **#395's two records**: `sg_edge_m6`, `sg_edge_m8` (A = edge395 - 1e-6 and - 1e-8). Its gain: start(m8) - start(m6). Its slope: gain / ln 100 (a secant of two
  records, not a fit).
- **#382's records for the cross-prediction**: all rows of I382-mac with kind `bis` or `bise`, two or more stretches, 2 bracket widths <= d <= **2e-6**. The upper limit
  is set here, after the listing: #382's 1e-4 A (5e-6) includes `bis` rows at d = 3.5e-6 to 4.5e-6 that lie at the merge boundary, where the start is 7.7 to 8.2 and
  flat; the nearest record above the 1e-6 end is at 1.56e-6. The effect of the upper limit (1.6e-6, 2e-6, 3e-6, 5e-6) is printed, not gated.
- **Gain bar**: 0.01 in s is 0.01 ln 100 = 0.0461 in the gain over two decades (the brief's bar).

## Hypotheses (stated before the checks)

H-pts: the records of the two folders agree and the slopes differ only because they estimate different things. The six reads span d = 5.8e-7 down to 1.5e-10; #395's upper
point (1e-6) is outside that span, the lower (1e-8) inside. A line fitted over the six reads is evaluated at 1e-6 by extrapolation.
H-curve: start against ln d is curved (the slope grows in magnitude with d), so a line over six decades and a secant over two decades (1e-8 to 1e-6) have different slopes.
H-edge: the position of the edge inside the bracket changes ln d of the nearest read (d = 1.5e-10) and with it the fitted slope; the two folders' edges differ by 2.07e-11.
H-read: the readers or the runs differ between the folders (excluded by Z6 where the folders overlap).
The record decides which holds; more than one can.

## Checks (all computed from the stored rows; bars fixed here)

| id | what | bar |
|---|---|---|
| ZP1 | planted line start = -3 - 0.95 ln d on #382's six d: `es_fit` returns s; the interpolation and the quadratic return the gain | s to 1e-9, gain to 1e-8 |
| ZP2 | planted curved law (slope -0.95, curvature 0.02 per e-fold^2): the line differs from the slope by more than 0.02 and equals an explicit-sum fit; the quadratic returns q and the gain; the interpolation error is within q x gap^2 / 4 | 1e-8; the analytic bound |
| ZP3 | planted line read with the edge moved by 2.07e-11: the slope moves by more than 1e-3 and equals an explicit-sum refit | 1e-9 |
| Z1a, Z1b | #382's fit reproduced by its own code: h = 0.005: s -0.9255, rms 0.017, 6 reads; h = 0.01: s -0.943, rms 0.024, 5 reads | s 5e-4 (1e-3 at h = 0.01), rms 5e-4 |
| Z2a, Z2b | #395's gain reproduced from the stored sg records: 4.345 (h = 0.005), 4.34 (h = 0.01) | 5e-4 (5e-3) |
| Z3a, Z3b | #382's records, interpolated linearly in ln d between the two that bracket d, predict #395's gain at its two actual distances | 0.0461 |
| Z4a, Z4b | a quadratic in ln d over the same records gives the secant slope between #395's two points within 0.01 of #395's secant | 0.01 |
| Z6a, Z6b | at ref_m and ref_p (p*_h -/+ 1e-8) the stored records of #382 and #395 have equal A, label and stretch lists | exact |
| Z7a, Z7b (supplementary) | the line over #382's six reads moves by at most 0.01 when the edge is #395's or anywhere in the common bracket | 0.01 |

Z3 and Z4 are the reconciliation: if #382's own records predict #395's records (Z3) and a smooth curved law accounts for both slopes (Z4), the two numbers are two
estimates of one curve. If Z3 fails the records disagree and the cause is the reader or the runs; Z6 then separates them. Z7 prints the edge contribution
either way. Nothing is tuned to pass; a failed check is reported.

**Error bars.** The rms of a line is the spread of the reads about it, not an error of s. The edge is known to the common bracket, whose width is printed. The gain
from the interpolation is bounded by the curvature between neighbors (printed by the planted check). The start values lie on the x+ grid of h (0.005).

## Mutations (`--mutate=`)

| name | what it breaks |
|---|---|
| es_lin | #382's fit against d itself (its own mutation) |
| sg_end | the start of run 2 read as the end |
| interp_lin | interpolation in d instead of ln d |
| quad_off | the quadratic replaced by a line |
| kind_bise | the cross-prediction records restricted to kind `bise` (#382's six-read kind) |
| ref_shift | one stretch start of the #395 reference record moved by h |
| edge_blind | the edge shift ignored in ZP3 |

Effects computed on the planted laws before this file was committed: es_lin fails ZP1, ZP2, ZP3; interp_lin fails ZP1, ZP2; quad_off fails ZP2; edge_blind fails ZP3.
Effects on the stored rows are run after this file and listed below.

## Mutation effects on the stored rows
Run of the stored rows after this file was committed (3e9065d8). `Z3b`, `Z7a`, `Z7b` and `Z8a` fail without a mutation (Z3b is a gate; Z7 and Z8 are supplementary), so they appear in every list.

| mutation | checks that fail beyond those |
|---|---|
| es_lin | ZP1, ZP2, ZP3, Z1a, Z1b |
| sg_end | Z2a, Z2b, Z3a, Z4a, Z4b |
| interp_lin | ZP1, ZP2, Z3a |
| quad_off | ZP2 only. **Z4a and Z4b are blind**: the line over the same seven records is 0.0093 from #395's secant, inside the 0.01 bar |
| kind_bise | Z3a |
| ref_shift | Z6a, Z6b |
| edge_blind | ZP3 |

Logs: `logs/mutations_*.log`. Z1, Z2, Z6 are blind to the edge-sensitive mutations by construction (they read records that do not depend on it).

## Post hoc (written after the first run)

Z8 (supplementary, not gated) was added after Z7a failed: the six-read line without the reads closer than 10 bracket widths, for each edge (e382, e395, common-bracket ends; at
h = 0.01 also #394's fine edge, which is known to 5.6e-17). Output: `logs/analyze_posthoc_*.log`; the output of record is `output_of_record.txt` (script at the commit that follows this README).

## Result

Gate failed: Z3b (h = 0.01: no #382 record in the window brackets 1e-6). All other gates pass (13 of 14 counting the planted ones). The decomposition at h = 0.005 and the
error bars are in `notes/wormhole_evolution/settled_mass_prompt_gain412.md`: of the 0.0180 gap, 0.0125 is the edge convention and 0.0055 the estimator.
