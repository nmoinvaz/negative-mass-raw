# I265-dh170: the table's pole case PG past f64's range: premise check, design, and the library change's runs

Machine: dh170-fedora (Intel Core i7-7700, 4 cores / 8 threads, AVX2, Fedora). Issue: https://github.com/nmoinvaz/negative-mass/issues/265.
Library: a clone of multishoot at `~/Source/negative-mass-i265-libs/multishoot`, branch `feat/table-scaled-coefficients` from main af6bc68 (12.0.0).
Reference code, read only: negative-mass-raw `I192-mac/proto_table.py` (the table's rule in 90-digit decimal arithmetic).

## Stage 1: the premise check (criteria written before the first run)

The case is multishoot's PG: `1/(x-5)` on [0, 10], `Opts::new(nb, tail)` with the lane's setting (f64 nb 20 tail 1e-13, dd 30 1e-25,
qd 60 1e-55), the source `tests/table.rs` `Func::Pole5` (`c_0 = 1/d`, `c_(k+1) = -c_k / d` formed in the lane, d = x0 - 5).

| id | claim | passes if | fails if |
|---|---|---|---|
| P1 | in f64 the table returns `Err(Stall)` within 1e-9 below the pole | `Stall { x }` with 0 < 5 - x < 1e-9 | any other result |
| P2 | in dd and qd it returns `NotFinite` first | `NotFinite { f: 0, k: nb - 1 }` with 5 - x <= 10 f64::MAX^(-1/nb) (5.3e-11 dd, 7.3e-6 qd) | `Stall`, or another k, or an x farther than that |
| P3 | the overflow is in the source's own output, before the table reads it | calling the source alone at the x of P2's error gives a non-finite coefficient at order nb - 1 (the table reads no coefficient before its finite check) | the source's output is finite there |
| P4 | in exact arithmetic the table stalls within 1e-9 of the pole in every lane | `proto_table.py --cases PG` prints `Stall` after the step counts of I192's design (574 f64, 855 dd, 972 qd) with the last start within 1e-9 of 5 | a different outcome |

Files:
- `premise/`: `i265_probe.rs` (the throwaway test, copied from the clone's `tests/i265_probe.rs`, not committed to multishoot), `probe_af6bc68.log` (P1 to P3),
  `proto_pg.log` (P4, `I192-mac/proto_table.py --cases PG`), `probe_scaled_variable.log` (covariance and fixed-l runs; its last two lines use a source whose
  intermediate overflows and are superseded for qd by `probe_resume.log`), `probe_resume.log` (the scaled source resumed at the plain table's overflow),
  `probe_far.log` (a far pole: the underflow side).
- `design.md`: posted on the issue as "design for review". Stage 2's folders are added after approval.
- `stage2/`: written after the design was approved and before any change to `table.rs`. `criteria.md` (fire sets per control and lane, pass criteria of
  T1 to T7 and the two panics, and three corrections to `design.md`), `prototype_starts.py` and `.log` (the exact-decimal prototype from the T5 and T6 starts;
  run from a copy of `I192-mac/proto_table.py`'s directory), `margin_scan.py` (the closed-form margin of the ladder's accepted rung), `cap_unscaled_predicate.rs`
  and `cap_unscaled_predicate_from_plain_tables.log` (`CapUnscaled`'s fire set, from the plain tables of af6bc68).
