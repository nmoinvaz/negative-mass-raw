# feat(implicit): add Branch::Auto between Conserve and Project

`Conserve` turns a double root of N in y'' into an avoided crossing and the walk ends `Stop::Tiny` or on the other root;
`Project` crosses it but corrects y'' at every step start. `Branch::Auto { reach }` takes `Conserve`'s steps, and
`Project`'s correction only at a step that approaches a zero of `A0`.

The rule looks ahead along `A0`'s series in the planned step and not at `|A0|`. A `Conserve` step stops short of a
crossing and the next ones shrink to `Tiny`, so the correction has to come at the start of the step before, when `|A0|` is
still about 3 % of its largest value in the K-B walk, so a rule on `|A0|` acts too late. `reach` is in planned steps, so
nothing in it depends on the scale of N, on x or on the number type.

- `Branch::Auto { reach: f64 }` and `Branch::AUTO` (`reach` 4). A step approaches a zero when the quadratic
  `a0 + a1 s + a2 s^2` of `A0`'s series in the step has a real root ahead (in the walk's direction) within `reach`
  planned steps. There y'' is corrected once, as `Project` does, and the series is formed again from the corrected state.
- `Branch` loses `Eq` (it has an `f64`). `reach` NaN or negative panics in `Walker::new`; `reach = 0` is `Conserve` bit for
  bit.
- `WalkOut::corrections` counts the corrected starts. Away from a zero a step costs a `Conserve` step; a step that triggers
  costs a second Taylor recursion on top of `Project`'s correction.
- The walk keeps its direction (set by `run` and `advance`) for the look-ahead; a caller that steps by hand is forward until
  its first `advance`.
- `ImplicitControl::AutoNoReform` and `AutoRawQuad` (feature `mutate`): the correction applied and the series not formed
  again, and the quadratic formed from unscaled coefficients.
- Tests: with `Auto`, all 27 closed-form and 21 crossing cells of the nine #190 branches are met in f64, dd and qd,
  including K-B, R-B and R-D and the crossings of K-B and R-B that are recorded NOT MET under `Conserve`. Without a double
  root (Q-A, `(y'' - y)(y'' - 2y)` on exp(x), a decay with `y'' + 3y' + 2y` factors) `Auto` has `Conserve`'s bits, steps
  and no correction. A reach of 1e-3 fails exactly `recorded()`'s cells, and `AutoNoReform` fails the same set. `Project`
  and `Conserve` keep every pinned digest, and the digests of `Auto` are pinned and equal on the default, `portable` and
  AVX2 builds.
- README: the implicit section.

Limits, as found: `Auto` is `Conserve` where N's terms fall faster than its conserved residual (a branch that decays by
many orders of magnitude, 2e9 from the closed form in f64 at x = 40 where `Project` is 1e-14); there use `Project`. At the
fold F1 (exponent 1/2) `Auto` equals `Conserve`, so the recorded f64 drift remains; at F2 it equals `Project` in f64 and `Conserve`
in dd and qd. Near a double root `Auto` takes more Taylor recursions than `Project`
(K-B: 17 to 20 steps plus 10 second recursions, against 17 to 19 steps), and it corrects at some of the single zeros that
`Conserve` crosses unaided (Q-B 9 of 15 to 17 starts).

Checks run: the full `cargo test --release --features mutate` on the default build, with `--features portable` and with
`-C target-feature=+avx2,+fma` (x86_64); `cargo fmt` at width 120; `cargo clippy --all-targets -- -D warnings` with
`mutate` and with `portable,mutate`, on 1.99.1.
Not run: aarch64 (NEON), rustfmt and clippy on 1.100.
