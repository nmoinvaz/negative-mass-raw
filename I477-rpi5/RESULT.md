# I477-rpi5: result of the run of record

Script `notes/warp/conical_closure_eta0_ind3.py` at d5c5aee (sha256 bdf6863e…ef790), run_01: exit 0, 14 of 14 checks pass
(193 s), 24 of 24 controls fire exactly the declared checks, wall 1 h 21 min 26 s, peak 122 MiB, stderr empty. Stdout:
`logs/run_01.log` (copy: `notes/warp/conical_closure_eta0_ind3_output.txt` at ed2935c on `wip/i477-generic-order`). The
criteria in README.md were committed (245e6cc8) before run_01 and did not change after.

| acceptance item | verdict |
|---|---|
| smallest m for O₊'s leading coefficient, as an element of ℚ(f, g) | met: m = 4 (a₄), against #349's a₆ (`order_sym`, `order_points`) |
| dependence on a_{m+1} … vanishes symbolically | met: tail-free at every m' from 4 to 7 with a₅ … a₈ free; at m = 3 the η³ coefficient differs by exactly 24 g (f²−1)/f (T₄ − a₄); the law, 84 coefficients at each of 6 points (`order_law`). a₉ and beyond were not symbols |
| planted family with a known order first | met: `planted_order`, orders 4, 5, 7 and 4 returned with exact slopes, at the symbolic point and (2, 1) |
| independent path | `direct_indep` (explicit function, 100 digits, no series code) agrees: random a₅ … a₈ leave the η³ coefficient, a₄ + 1/3 moves it by 12 |
| a control per check | met: 24 controls; ten checks are the sole target of a control; four delegated guards never alone (README §5) |

O₋: the η⁻¹ coefficient is final from a₁ (#349: a₃). The layer's own bookkeeping reports O₊ from K = 4 and O₋ from K = 2.

Reported, not fixed: #349's stated orders (a₆, a₃) are upper bounds, 2 above the measured ones; why its series class
certifies later is not decided (its code was not read). The proposed replacement of #349's row is in the note and is not applied.

`dev/check_note_numbers.py` checks that the numbers quoted in the note occur in `logs/run_01.log`.
