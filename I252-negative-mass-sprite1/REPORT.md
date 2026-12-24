# #252 report: `locate` under noise relative to each coefficient

## Answer

**The "at most 1 confidently wrong per 100 resolved" criterion is NOT MET, narrowly: 2 of the 180 gated cells break it.**
Everything else is met.

- W2d (dressed alpha = -1/2) in f64 at delta = 100^2 u = 2.2e-12: 2 wrong of 100 resolved (draws 19, 37).
- E1 (exp(u)) in f64 at the same delta: 1 of 100 resolved, wrong (draw 73; there is no singularity).
- Over all 180 gated cells: 10801 resolved, 11 confidently wrong (0.10%), which are only 5 noise draws (the same xi_k are
  used at every delta, and a wrong draw stays wrong in every column below about 1e-4).
- 1000 more seeds (diagnostic): per draw the weak series are wrong 0.43% (f64), 0.28% (double-double), 0.03% (quad-double);
  the worst cell is 9 of 1000. The weak cells keep the rule at 1000 seeds. The null series do not: 4 resolved null draws
  in 1100 draws per cell of 48 cells (f64 and double-double), 0 in quad-double.
- The wrong-location control fails the count check as designed; planted baseline right 18 of 18; every mutation makes its
  test exit 101.

Status words: **numerical evidence**. `src/locate.rs` is unchanged. The design was saved before any run of this design's
series (`DESIGN.md`, with amendment A1 written before the first run; `DESIGN_A2.md` was written after the sweep of record
and before the diagnostics).

## Acceptance criteria

| criterion | result | number |
|---|---|---|
| A1 counts of resolved, right, wrong in each cell | met | 288 cells, 100 seeds (baseline 1); every cell's counts sum to its seeds; `assemble.py` flags a missing cell and a bad sum (run_13) |
| A2 at most 1 wrong per 100 resolved in each gated cell | **NOT MET** | W2d f64 j4 2 of 100; E1 f64 j4 1 of 1. Pooled over the gated cells it holds (11 of 10801) |
| A3 a wrong-location control that fails | met | `shift-s` and `flip-sign`: at least 95 resolved and 95 wrong in each of W1p, W2p, W3p (f64, 100 u); unmutated 0 wrong |
| P1 noise-free weak series right | met | 18 of 18 |
| P2 closed form (independent of the recurrence) | met | 1e-13 |
| P3 generator, P4 noise reaches the series, P5 rule on planted pairs | met | each fails under its mutation |
| mutations | met | 11 runs exit 101, 8 unmutated tests exit 0 (run_16) |
| #206 reproduced | met | 9 passed, 4 ignored; `weak_sweep` equals section 6 of #206 in all 9 rows (2340 + 30, 2202 + 30) |
| fmt, clippy `-D warnings` on the new file | met | exit 0, exit 0 |

## Commands and exit codes

All from `~/lib252/multisolver` with `OMP_NUM_THREADS=1`, `nice -n 10`, at most 4 processes.

| command (test binary `locate_rounding` unless noted) | exit |
|---|---|
| `cargo test --release --test locate -- --nocapture` (run_01) | 0 |
| `cargo test --release --test locate weak_sweep -- --ignored --nocapture --test-threads 1` (run_02) | 0 |
| `compare_206.py run_02_...log` | 0 |
| cheap tests (run_03, run_15 on the final source) | 0, 0 |
| each mutation on its test, `run_mutations.sh` (run_16) | 101 x 11 |
| the 8 unmutated tests (run_16) | 0 x 8 |
| pilot: W1d, quad-double, j8, 100 seeds (run_05; 9.5 s) | 0 |
| sweep of record, `LOCATE_ROUNDING_SHARD=i/3 ... rounding_sweep --ignored` (run_06) | 101, 0, 101 (the gate) |
| the two failing cells rerun (run_07; run_17 on the final binary) | 101, 101, the same counts |
| D1 seeds 101..1100: f64, double-double, quad-double column a (run_08, 09, 10) | 101, 101, 0 |
| D2 delta 3e-2 ... 1: f64 and double-double, quad-double (run_11, 12) | 0, 0 |
| `assemble.py` on the record; on a planted worse cell, a dropped cell, a bad sum (run_13) | 1; 1, 1, 1 (each with its own message) |
| `make_output.sh` (writes `locate_rounding_output.txt`) | 1 (A2) |
| `cargo fmt -- --check`; `cargo clippy --release --test locate_rounding -- -D warnings` | 0; 101 first (`!(x <= y)`), 0 after the fix |
| `git add -N tests/locate_rounding.rs && git diff > multisolver_locate_rounding.diff` | 0 |

## What failed or disagrees

- **A2 fails** as above. It is a rate near the limit, not a one-off: at a wrong rate of 0.9% a 100-seed cell breaks the
  rule 23% of the time. The coordinator may prefer the pooled reading (met); the note says why the pooled count repeats
  draws across columns.
- **Design expectation not met:** the stress columns (1e-6 to 1e-2) did not reach the loss of resolution. D2 (3e-2 to 1)
  was added after the record for that; it is diagnostic and not gated. The weak series are gone by 3e-1; near it,
  2% to 8% of quad-double results are wrong.
- **Stress cells (not gated) break the rule in 4 cells:** W2d Dd s6, s4, W2d Qd s4, W3d Dd s4 (3, 3, 5, 2 wrong of 100).
- **A mistake of mine, caught:** the first mutation loop (zsh, unsplit arguments) ran every mutation under an unknown name,
  which panics: all exit 101 for the wrong reason. It was replaced by `run_mutations.sh` (bash), which prints the count of
  unknown-name panics (0) and passes a bogus name once to show it does panic. `run_04` (the first, valid, loop) ran before
  rustfmt; `run_16` is the one to quote.
- The code changed after the sweep of record (the two diagnostic variables, rustfmt, a clippy fix); the record's failing cells
  and a control cell give the same counts on the final binary (run_17).
- #206's noise was uniform; this one is normal as the issue says, so seeds do not compare with #206's.
- The first copy of `DESIGN.md` had a garbled sentence in P4; I fixed it before any run (the saved copy and the note agree).

## Files

- `~/w252/notes/warp/locate_rounding.md` (design as section 0, amendments A1 and A2, results, reproduce),
  `locate_rounding_output.txt`, and one pointer line at the end of §9 of `singularity_locator_206.md`.
- `~/out252/multisolver_locate_rounding.diff` (new `tests/locate_rounding.rs`, 959 lines; the clone has it as intent-to-add,
  no commit).
- `~/out252/raw/I252-negative-mass-sprite1/` (README first; logs, `assemble.py`, `make_output.sh`, `diag_summary.py`,
  `compare_206.py`). `~/out252/DESIGN.md`, `DESIGN_A2.md`.

## Recommended follow-ups

1. **#251:** the five null results that `locate` resolved have a bar of alpha of 1.11 to 63.8 (note section 3 and output
   section 4c). Tabulate the bar of alpha of the right results and test a ceiling on it. Not tested here.
2. **#251:** why the bar misses (1.04 to 3.74 times the bar, with the bar already 2 times the largest neighbor disagreement):
   the neighbor windows overlap in rows, so common noise is invisible. Test by drawing the noise per window half. Not tested.
3. **#207:** measure the walkers' relative noise and set the range of delta from it; the range here (u to 1e8 u, and #191's
   levels) is stated, not measured.
4. If the per-cell rule is kept, use at least 1000 seeds per cell: at 100 seeds the rule cannot tell 0.3% from 1%.
5. Quad-double columns other than `a` at 1000 seeds (95 s per cell, about 2 hours in all) if the quad-double rate matters;
   a draw's verdict is the same across columns below 1e-4, so the gain is small.
6. An independent locator (the Python instrument of #206's exploration) on the same series, for an independent count.
