# I437-mac-review: the coordinator's reruns of #437, #438, #439 and an independent sum of #439's contributions

Issues: https://github.com/nmoinvaz/negative-mass/issues/437, /438, /439. Branch wip/i437-g9-followups 678f07a. Runs compared: `I437-mac`
(731e1f7c), `I438-mac` (b24548c3), `I439-mac` (ee433788). Mac, nice 10, at most 2 processes.

Declared before the reruns (2026-11-29, ~13:05 UTC):

- RR438: `omega7_g9_followups_438.py` exits 0 with 9 of 9, the same pass/fail lines as `I438-mac/run_01_nominal.log`.
- RR439: `omega7_g9_followups_439.py --out=<here>` exits 1 with T0 the only failure, and the ζ(5,3) coefficient −413696 on every route;
  its `contrib_A.csv` and `contrib_B.csv` byte-equal to `I439-mac`'s.
- RR437a: `omega7_g9_followups_437.py` exits 1 with PLANT the only failure.
- RR437b: `omega7_g9_followups_437_s2.py` exits 0 with 11 of 11, NS2's readings 47.02, 56.43, 49.17 to two decimals.
- IND439 (my own code, reads only the two CSVs, `fractions.Fraction`): Σ a over `contrib_A.csv` = Σ b over `contrib_B.csv` = −413696;
  every denominator divides 10; no numerator is divisible by 101; every share = a / (−413696). Mutation `sum_off` (one a changed by 1)
  must fail the sum.

## Results

| check | result |
|---|---|
| RR438 | met: exit 0, 9 of 9, pass/fail lines identical to the record (`rr438.log`) |
| RR439 | met: exit 1, T0 the only failure, −413696 on every route; both CSVs byte-equal (`rr439.log`, `rr439/`) |
| RR437a | met: exit 1, PLANT the only failure (`rr437a.log`) |
| RR437b | met: exit 0, 11 of 11, NS2 47.02, 56.43, 49.17 (`rr437b.log`) |
| IND439 | met: both tables sum to −413696, denominators divide 10, no numerator divisible by 101, shares a/T (`ind439.log`); `sum_off` fails the sum (`ind439_sum_off.log`) |

IND439 shares the two CSVs with #439; it checks their arithmetic, not the reduction that produced them.
