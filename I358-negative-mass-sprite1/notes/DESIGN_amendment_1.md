
## 1.9 Amendments before the first run of record (18:16; the DESIGN.md copy above 1.9 is unchanged)

* F2 takes b_0 = +-2^e (e in -2..2) instead of a random b_0, so that a_15 = -(sum of the other terms) / b_0 is exact in
  `exact::Dy` before the one rounding to the type. F1 is F2 with no offset.
* F3 is F2 with the coefficient exponents spread over 2^+-60 (wide dynamic range). The walk-level regime of #190
  (`N = p^4 (q + 3 p)`, an `add` that cancels, then a product) forms its cancellation in an add, which has no accumulator,
  and its products are not themselves cancelling sums; it cannot be rebuilt from `Ser::mul` alone without the walk. So
  F3 is the nearest planted family with the scale spread, not #190's tree. The report says so.
* The offsets s in {-60, -30, -10, 0, 10} apply to F2; F3 uses s in {-30, -10}.
* The backward-error bound for f64 `mul` is (k + 2) u_p W_k (a plain sum of k + 1 products), the multi-doubles' is
  4 u_p^n (|Z_k| + W_k).
* The digest of the bits on every build is pinned from the first run on the default build, then required equal on the
  portable and the AVX2 builds (a regression pin, not a planted truth).
* The set of `FIRES` cells is filled in from the first full run of the control test (the pilot of record), as 1.5 says.
