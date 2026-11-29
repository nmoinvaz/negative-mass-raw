# I475-mac-review: the coordinator's rerun of #475 and an independent comparison of its forms with #378's table

Issue: https://github.com/nmoinvaz/negative-mass/issues/475. Branch wip/i475-weight8-all c5bf969; raw `I475-mac` (00d38a08).

Declared before the runs (2026-11-29 ~14:30 UTC):

- ORDER: in `I475-mac`'s history the README (baa53f3f) precedes `real/forms_all124.json` (16df9f4e), which precedes every comparison
  commit, and the forms file has no later commit.
- RR475: `--part=id8,plant8,cmp8,spot --stage=all` and `--part=quadall --stage=all` on the Mac: every PASS/FAIL line equal to the output of
  record's, 0 FAIL.
- CMP-IND (my own `cmp475.py`, sympy, reads only `I475-mac/real/forms_all124.json` at 16df9f4e and `I378-mac/table_270.json`): for each of the
  124 keys, #378's value expanded equals π·(a₁π⁸ + a₂π²ζ(3)² + a₃ζ(3)ζ(5) + a₄ζ(5,3)) with #475's route-A rationals exactly (difference
  expands to 0), route B equal to route A wherever present, and the count of nonzero a₄ equal to 98. Mutation `one_off` (a₃ of the first key
  + 1/1000) must fail exactly one key.

## Results

| check | result |
|---|---|
| ORDER | met: README baa53f3f, forms 16df9f4e, comparisons 21e6c84c … 00d38a08; the forms file has the one commit |
| RR475 | met: the first command 400 checks, 0 FAIL, all 525 lines equal to the output of record (`rr475_cmp.log`); `quadall` 347 checks, 0 FAIL, its lines equal to `real/quad_all124_and_spot_output.txt`'s first 347 (the other 10 are the spot part, in the first command) (`rr475_quadall.log`, 609 s) |
| CMP-IND | met: 124 of 124 exact, route B present for 98 and equal to A, 98 carry ζ(5,3) (`cmp475.log`); `one_off` fails exactly one key (`cmp475_one_off.log`) |

CMP-IND shares the two JSON files with #475; it checks the comparison, not the engine that made the forms.
