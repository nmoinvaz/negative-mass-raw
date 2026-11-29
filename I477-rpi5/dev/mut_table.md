| `ric-gamma` | own Ricci tensor (#347) with the sign of the last quadratic Christoffel term flipped (#376) | ricci_guard, conical_guard, planted_bessel_guard, jets_typed, link376, planted_order, order_sym, order_points, order_law, bookkeeping, direct_indep, vs349 |
| `jets-urr` | u_rho,rho = (2 eta F' - eta^2 F'')/rho^2 in the chain rule (#347, #376) | conical_guard, homog_guard, direct_indep |
| `frob-rho` | d_rho f = -f - f' (the factor eta dropped) in the rho = 1 evaluation of O (#347, #376) | homog_guard, planted_eta, order_sym, order_points, order_law, bookkeeping |
| `plant-pass` | #376's planted closed pair spoiled: k_x + eta | planted_eta |
| `plant-fail` | #376's planted non-integrable delta replaced by 0 | planted_eta |
| `deta-prec` | d/d eta keeps the known order of its argument in place of lowering it by 1 (#376) | jets_typed, bookkeeping |
| `jets-a3` | a_3 + 1 in #376's own jets, not in this script's | link376, order_points, direct_indep |
| `own-slope` | the slopes this script's jets routine reports with 1 added to each, the recursion unchanged | jets_typed |
| `own-a4` | this script's true a_4 + 1 | jets_typed, link376, order_sym, order_points |
| `tails-off` | the free tails T_j replaced by the true a_j | planted_order, order_sym, order_points, order_law |
| `tails-first` | only the next coefficient a_(m+1) free, the later ones true | order_law |
| `plant-idx` | the planted term reads a_(P+1) in place of a_P | planted_order |
| `min-lenient` | the order search compares only the valuation of the leading coefficient | planted_order, order_sym, order_points |
| `law-shift` | the expected set of O+ coefficients m < j <= n + 2 in place of n + 1 | order_law |
| `typed-lead` | the typed leading coefficient of O+ with the opposite sign | order_sym |
| `typed-slope` | the typed slope 25 g (f^2-1)/f in place of 24 | order_sym, order_points, direct_indep |
| `dir-delta0` | the explicit-function shift of a_4 set to 0, the expected shift kept | direct_indep |
| `dir-tails-true` | the explicit-function case with random a_5..a_8 run with the true a_5..a_8 | direct_indep |
| `typed-a2` | the typed a_2 = +g^2/(2 f) in place of -g^2/(2 f) | jets_typed |
| `link-a` | the comparison of this script's a_3 with #376's offset by 1 | link376 |
| `pts-full` | the comparison of the full leading coefficient of O+ at the five points with #376's offset by 1 | order_points |
| `bk-offset` | the layer's expected known order of O+ eta^3 set to K = 5 in place of 4 | bookkeeping |
| `bound349` | #349's stated order of O+ typed as 3 in place of 6 | vs349 |
| `quote349` | the typed sentence of #349's note with eta^7 in place of eta^6 | vs349 |
