Suggested commits, in order (each builds on the one before; the first builds and passes the existing suite on its own).

1.
```
ser: add a scalar truncated power series over Real

Ser<T, K> holds K coefficients of an f64, double-double, quad-double or
octo-double series and a count of the leading nonzero ones. It has add, sub,
neg, scale, mul, recip, div, powi, sqrt, eval and taylor_shift; the Cauchy
sums of mul, recip and sqrt go through the type's accumulator.
```
Files: `src/ser.rs`, `src/lib.rs`, `README.md`.

2.
```
test: check the scalar series against closed forms and exact sums

Planted closed forms through every operation in f64, double-double and
quad-double at K = 32 and 66, backward error against exact::Dy, controls for
each operation (feature mutate) and for dropping the accumulator, which loses
a cancelling sum in octo-double, and a digest equal on every backend.
```
Files: `tests/scalar_series.rs`.
