# I364-negative-mass-sprite1: raw output of the 1/n parity induction for l >= 1 test fields

Machine: sprite1 (Fly sprite, Linux 6.12, 8 cores, slow), run for the negative-mass coordinator. Issue:
https://github.com/nmoinvaz/negative-mass/issues/364. Script `notes/wormhole_next/parity_ell364.py` (sympy 1.14.0,
Python of `~/venv`), at most one process at a time except where stated, `nice -n 10`.

## Method

#35's setting (`parity_test_field.py`) with the angular term of #36/#350, L = l (l + n - 1), added to E3 and E4:
`-(L/2) c a^2 q` on the right of E3, the opposite sign on E4, `x q_x = p + m`, `a^2 = 1 + B`, and the constraint
`T q + (p + m) = c (p - m) / x`. In eps = 1/n with Lam = eps L = l + eps l (l - 1) the sum equation is unchanged and the
difference equation is `(1 - eps) S - Lam Q = eps [x^2 D_x - x c S_x + x d_tau D] / (c b)`, S = x Q_x. Derivation, the
induction and the status words are in `notes/wormhole_next/parity_ell364.md`.

Modes: `free` (#35 taken literally: free homogeneous solutions x K_k of the D equation), `reg` (K_k = 0), `con` (D from
the constraint, the D equation is a check). `--ell sym` is symbolic l (reg and con).

## Criteria (declared before the runs of record)

| | criterion |
|---|---|
| C0 | the background equals #35's S, D, G, B term by term (every run); at l = 0 free the test field equals #35's too; C0b: the l -> 0 limit of the symbolic con series equals the l = 0 con series |
| C1 | no resonant term (x^1 in the D equation, x^l in the Q equation) at any order <= N |
| C2 | structure: Q_k, S_k in x^l E, D_k - x K_k in x^(l+1) E (l = 0: #35's), background as #35 |
| C3 | the series solves E3, E4 with the l term in raw form, and E1, E2: residuals first nonzero at eps^(N+1) (E3, E4), eps^(N+2) (E1, E2); S = x Q_x |
| C4 | constraint: Phi = c D / x - T Q - S = 0 (reg, free); the D equation holds for the constraint's D (con); not applicable at l = 0 free |

`parity_ell364.py --table` runs every configuration and compares its failed set with the one declared in `CONFIGS` in the
script. The sets were written from the hand derivation and from single development runs of the same code (printed
in the session, not kept as files, except the table in `dev_table.txt` and `dev_table/`, which ran with the sets below
as first declared). Three of them were wrong in that table and were corrected from its output, with the reason found:
`mut_shift0` (C1 does not fire: dropping the shifted resonance leaves no x^0 term), `mut_signT_con` (also C3: D is built
from the wrong constraint, so the raw equations fail), `mut_signG` (also C4: the constraint uses c). `mut_shift_limit`
was never run before the record. The table below shows the corrected sets.

| run | what | declared failed |
|---|---|---|
| l1_reg, l2_reg, l3_reg, l1_con, l2_con, sym_reg, sym_con, l0_free, l0_con, l0_con_limit | nothing broken | none |
| l1_free | #35's free xK_k kept, l = 1 | C2, C4 |
| l2_free | same, l = 2 | C1, C3, C4 |
| l3_free | same, l = 3 | C2, C4 |
| mut_signL | Lam -> -Lam | C1, C2, C3 |
| mut_halfL | Lam -> 2 Lam (L/2 -> L) | C1, C2, C3 |
| mut_shift | l -> l + 1 inside Lam, l = 1 | C2, C3 |
| mut_shift0 | the same at l = 0 free | C0, C2, C3 (first written C0, C1, C2, C3) |
| mut_coefL | Lam1 = l (l + 1) | C1, C3 |
| mut_noc | l term without its factor c | C1, C3 |
| mut_noa2 | l term without its factor a^2 | C3 |
| mut_signT_reg | T -> -T in the constraint | C4 |
| mut_signT_con | the same, D built from the constraint | C3, C4 (first written C4) |
| mut_signG | c = 1 + sum eps^k G_k | C0, C3, C4 (first written C0, C3) |
| mut_shift_limit | shift at l = 0 con against the symbolic series | C0b, C2, C3 |

## Files

- `dev_table.txt`, `dev_table/`: the development table (declared sets as first written; three differ, see above).
- `table_o2.txt`, `table_o2/`: the runs of record at N = 2 (24 configurations; `sym_con.dump` is the symbolic con series
  the limit runs read). Its last row lists the failed set in a different order, which the comparison then took as a
  difference; the comparison was changed to sets and `table_o2b.txt`, `table_o2b/` rerun `l0_free`, `l0_con_limit`
  and `mut_shift_limit` with `PYTHONHASHSEED=0`.
- `l1_reg_o3.log`, `l2_reg_o3.log`, `l0_free_o3.log`: order 3 (350 s, 343 s, 215 s).
- `dev/`: `sym_o2_reg.log` is the first symbolic-l attempt, which stopped on a denominator the monomial parser did not
  handle (fixed before the record); `l1_reg_o3_first_script_version.log` is an order-3 run of an earlier version of the
  script (same result as the record).
