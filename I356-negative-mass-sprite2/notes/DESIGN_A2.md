# Amendment A2 to the design of #356 (written after run 2, before run 3)

Run 2 (raw: `run2_auto_default.log`) is the first run of the `Auto { reach }` rule of A1, default `reach` 4. It showed:

- Rule A met in f64, dd and qd (27 closed-form and 21 crossing cells); the control of rule C fired exactly as declared in all lanes; rule S met at
  2^-540, 2^-100, 2^100, 2^520 in all lanes, and `AutoRawQuad` differs at 2^520 and 2^-540 only, as declared; `AutoNoReform` fails exactly the declared set.
- The pinned digests of `AUTO` were still the placeholder 0 (their test fails on purpose and prints the digests); they are pinned in run 3 from the
  values of the three x86_64 backends if those agree.
- Rule B failed on the decay case D to x = 40 in every lane: `Conserve` itself is 2.4e9 (f64), 2.2e-1 (dd), 1.3e-29 (qd) from the closed form, `Auto` the
  same bit for bit (0 corrections, no zero of A0 ahead), `Project` within bar (1.3e-14, 3.8e-31, 3.4e-63). N is conserved at the rounding of the start while the terms of N
  fall by exp(-80), so the conserved residual overtakes them: `Conserve`'s own limit ("N small against the terms"), which `Auto` inherits. The design said a case that
  `Conserve` misses is dropped and reported. A2: D is gated to x = 5 (y = 6.7e-3, residual / terms about 2.5e-12 in f64; both with hmax 0.3 and uncapped), and D to x = 40
  is a reported observation (`auto_decay_long`): `Project` must be within bar (planted truth for it); the errors of `Conserve` and `Auto` are printed and not gated.
  This is a finding for the report (a trigger on the drift of N is a follow-up), not a pass.
- Reported with no gate: `Auto` corrects at Q-B in 9 of its 15 to 17 starts, K-A 1, K-C 2, R-A 1, R-C 2 (the grid shows `reach` 4 inside a window 2 to 8 where all of rule A is met and
  the rule B deviations are 0 outside D-40); Q-B takes one step more than `Conserve` in dd and qd (17 against 16, +6.3 %), and Q-B has a double root, so rule B does not cover it.
  Cause to test: the quadratic of A0 is a truncation, and after a maximum of A0 (Q-B: `(x^2 - 1) exp(-x^2/2)` past its peak) a concave quadratic has a root ahead that A0 does not.
  Not changed in this amendment (the default and the rule stay as run 2 ran them).
- Q1 (the qd bit difference of rule S under the first rule) and Q2 (the octo-double `NonFinite`) were observed under the first rule only; under the A1 rule neither occurs
  (rule S met in qd, `auto_octo_double` met). They are not explained and the first rule is dropped; reported as such.

Run 3 = the same tests with D at x = 5 for rule B, the pins set, and `auto_decay_long`.
