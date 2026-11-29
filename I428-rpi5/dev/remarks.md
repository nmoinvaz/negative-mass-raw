Remarks on the declared sets.

- Every one of the 23 checks is in at least one declared set (table below), so every check can fail.
- Fired by an exception: `ric-gamma` fires 16 of its 19 checks by an exception (the recursions assert that order 0 of N
  vanishes; `planted_bessel_guard` compares a relational), the other three (`ricci_guard`, `conical_guard`, `own_n`) by a
  false value. `jets-urr` fires 6 of its 15 by an exception (the even recursion asserts one nonzero rational root of the
  order-4 polynomial); the `plant_jets` entry is the same assertion on the planted even case. A crash is a failure of the
  check, as in #376.
- The four `jets-*` mutations of a single coefficient (`jets-pm1-a3`, `jets-pm1-a5`, `jets-pm1m-a4`, `jets-even-a6`) change
  the coefficient after the recursion, so N(F) ≠ 0 and the recursion-level and printed-series checks see it. `truncation`
  is not in their sets: it compares runs of the same mutated recursion at different K, and the changed coefficient is
  the same at every K ≥ its index. `mirror` fires on all three F(0) = ±1 ones: it pairs F(0) = −1 at g with F(0) = +1 at −g, that is F → −F
  coefficientwise, so "+1" on a coefficient of both families is not odd under it (`jets-pm1m-a4` changes one family).
- The first dev measurement of those four had `truncation` fire by `KeyError: 3, 5, 4, 6` raised inside the mutation code
  (the K = 2 run of `truncation` has no such coefficient), which is a fire for the wrong reason. The mutations now act
  only when the coefficient exists (`3 in a`, …) and the four were measured again; the first logs are kept in
  `dev/ctl/superseded_keyerror/`. This and the table edit are the only changes between the dev base run
  (`dev/ctl/base.log`, 23 of 23 pass, 258 s) and the frozen script.
- `deta-prec` is not seen by `obstruction_*`: at K = 12 the orders it over-claims lie beyond the compared range; it is seen
  by `taylor_*`, `pair_pm1`, `pair_pm1m`, `symbolic_g` (known orders) and `truncation`.
- `tgt-pm1` and `tgt-pm1m` reach `symbolic_g` as well as `obstruction_*`, because `symbolic_g` reads the typed series; `tgt-even`
  reaches `obstruction_even` only.

The controls that fire each check:

| check | fired by |
|---|---|
@@PERCHECK@@
