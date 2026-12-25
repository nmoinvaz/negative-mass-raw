STAR and BRK: alpha_c, phi_c, M_ext against alpha_0, the BVP phi_c and the BVP M (bar 1e-07); the secant takes fewer than 30 iterations
| star | iters | alpha_c/alpha_0 - 1 | phi_c/phi_c(BVP) - 1 | M_ext/M(BVP) - 1 | verdict |
|---|---|---|---|---|---|
| a1.10 | 6 | 1.21e-09 | 5.03e-11 | 8.31e-09 | PASS |
| a1.15 | 7 | 1.15e-09 | 8.94e-11 | 1.90e-08 | PASS |
| a1.20 | 7 | 3.66e-09 | 2.13e-10 | 2.62e-08 | PASS |
| a1.25 | 7 | 3.94e-09 | 1.16e-10 | 5.31e-09 | PASS |
| a1.30 | 7 | 1.26e-09 | 4.31e-11 | 1.33e-09 | PASS |

REACH: quad-double star to r = 62; the double-double lane on the same pc, zc
| star | qd steps | qd r_end | dd lane exit | dd departure r | r_m + 1 | verdict |
|---|---|---|---|---|---|---|
| a1.10 | 490 | 62 | 0 | None | 34.30 | PASS |
| a1.15 | 468 | 62 | 101 | 47.43629910586741 | 39.59 | PASS |
| a1.20 | 447 | 62 | 101 | 47.930874397622496 | 44.30 | PASS |
| a1.25 | 426 | 62 | 0 | None | 48.63 | PASS |
| a1.30 | 406 | 62 | 0 | None | 52.69 | FAIL |

REACH3 (amendment): `star` in the double-double lane with the same arguments (the solve, not the table); alpha_0 = 1.30 must stop with the 200000-step panic
| star | exit | seconds | departure r | last stderr line | verdict |
|---|---|---|---|---|---|
| a1.10 | 101 | 44 | 46.1736986385757 | called `Result::unwrap()` on an `Err` value: Any { .. } | PASS |
| a1.15 | 101 | 39 | 46.68653034426168 | called `Result::unwrap()` on an `Err` value: Any { .. } | PASS |
| a1.20 | 101 | 39 | 47.05869183829588 | called `Result::unwrap()` on an `Err` value: Any { .. } | PASS |
| a1.25 | 101 | 38 | 47.69668197670732 | called `Result::unwrap()` on an `Err` value: Any { .. } | PASS |
| a1.30 | 101 | 37 | 48.40835805473547 | called `Result::unwrap()` on an `Err` value: Any { .. } | PASS |

REACH2 (amendment): the double-double table from the quad-double star's pc, zc against the quad-double table, phi_0 at r = 1, 2, ..., floor(r_m + 1); bar 1e-07
| star | r_m + 1 | first r where dd differs > bar | largest dd gap | qd 1e-45 against 1e-50: largest gap | verdict |
|---|---|---|---|---|---|
| a1.10 | 34.30 | None | 2.35e-10 | 6.52e-29 | PASS |
| a1.15 | 39.59 | 39.0 | 3.82e-07 | 1.18e-25 | PASS |
| a1.20 | 44.30 | 39.0 | 1.16e-03 | 2.41e-22 | PASS |
| a1.25 | 48.63 | 39.0 | 8.32e-01 | 7.66e-20 | PASS |
| a1.30 | 52.69 | 39.0 | 4.96e+02 | 2.11e-17 | PASS |

MISS: each bracket mutation exits 101 with the bracket panic and prints no star
| star | anchor_step | anchor_root | late_off | verdict |
|---|---|---|---|---|
| a1.10 | exit 101, no star | exit 101, no star | exit 101, no star | PASS |
| a1.15 | exit 101, no star | exit 101, no star | exit 101, no star | PASS |
| a1.20 | exit 101, no star | exit 101, no star | exit 101, no star | PASS |
| a1.25 | exit 101, no star | exit 101, no star | exit 101, no star | PASS |
| a1.30 | exit 101, no star | exit 101, no star | exit 101, no star | PASS |

X and Y: D(gamma), l = 2. gap_X = D_scipy(crate star)/D_crate - 1; gap_Y = D_scipy(T10 BVP star)/D_crate - 1; star gap = D_scipy(T10)/D_scipy(crate star) - 1.
AGREE: |gap_X| <= 1e-08. FLOOR: |gap_X| <= 3 max(eta, tau). Y: |gap_Y| <= 1e-08.
| star | gamma | D crate | D scipy (crate star) | D scipy (T10) | gap_X | eta | tau | X | gap_Y | star gap | Y |
|---|---|---|---|---|---|---|---|---|---|---|---|
| weak | 1 | -6.002202946080e-03 | -6.002202946078e-03 | -6.002202946078e-03 | 3.23e-13 | 9.2e-14 | 2.1e-13 | AGREE | 4.13e-13 | 8.97e-14 | PASS |
| weak | 10 | -2.645573595870e-05 | -2.645573595877e-05 | -2.645573595872e-05 | 2.66e-12 | 5.0e-12 | 2.3e-12 | AGREE | 6.81e-13 | 1.98e-12 | PASS |
| weak | 100 | -2.754126450538e-08 | -2.754126450579e-08 | -2.754126449279e-08 | 1.50e-11 | 2.4e-10 | 1.4e-10 | AGREE | 4.57e-10 | 4.72e-10 | PASS |
| a1.10 | 1 | -3.317766002714e-03 | -3.317766002704e-03 | -3.317766000438e-03 | 2.93e-12 | 1.3e-13 | 9.0e-14 | AGREE | 6.86e-10 | 6.83e-10 | PASS |
| a1.10 | 10 | -1.572108916247e-05 | -1.572108916232e-05 | -1.572108912609e-05 | 9.45e-12 | 3.7e-12 | 1.7e-12 | AGREE | 2.31e-09 | 2.30e-09 | PASS |
| a1.10 | 100 | -1.629535142152e-08 | -1.629535140731e-08 | -1.629535136772e-08 | 8.72e-10 | 8.9e-10 | 2.1e-09 | AGREE | 3.30e-09 | 2.43e-09 | PASS |
| a1.15 | 1 | -2.528598517427e-03 | -2.528598517427e-03 | -2.528598519458e-03 | 4.84e-14 | 2.6e-13 | 3.3e-13 | AGREE | 8.03e-10 | 8.03e-10 | PASS |
| a1.15 | 10 | -1.271866251419e-05 | -1.271866251425e-05 | -1.271866255484e-05 | 4.37e-12 | 2.7e-11 | 5.8e-12 | AGREE | 3.20e-09 | 3.19e-09 | PASS |
| a1.15 | 100 | -1.321223619688e-08 | -1.321223617763e-08 | -1.321223623753e-08 | 1.46e-09 | 1.1e-09 | 3.3e-10 | AGREE | 3.08e-09 | 4.53e-09 | PASS |
| a1.20 | 1 | -2.048621449013e-03 | -2.048621449012e-03 | -2.048621445189e-03 | 5.06e-13 | 3.8e-13 | 1.1e-12 | AGREE | 1.87e-09 | 1.87e-09 | PASS |
| a1.20 | 10 | -1.099640937501e-05 | -1.099640937520e-05 | -1.099640927224e-05 | 1.74e-11 | 3.5e-12 | 3.2e-11 | AGREE | 9.35e-09 | 9.36e-09 | PASS |
| a1.20 | 100 | -1.145361178760e-08 | -1.145361181979e-08 | -1.145361168734e-08 | 2.81e-09 | 6.9e-09 | 2.3e-09 | AGREE | 8.75e-09 | 1.16e-08 | PASS |
| a1.25 | 1 | -1.717646650240e-03 | -1.717646650239e-03 | -1.717646647813e-03 | 5.25e-13 | 6.5e-13 | 2.5e-13 | AGREE | 1.41e-09 | 1.41e-09 | PASS |
| a1.25 | 10 | -9.874342837374e-06 | -9.874342837598e-06 | -9.874342735040e-06 | 2.27e-11 | 6.4e-11 | 1.5e-11 | AGREE | 1.04e-08 | 1.04e-08 | NAMED: star |
| a1.25 | 100 | -1.031601039850e-08 | -1.031601038026e-08 | -1.031601026170e-08 | 1.77e-09 | 3.7e-09 | 8.2e-10 | AGREE | 1.33e-08 | 1.15e-08 | NAMED: star |
| a1.30 | 1 | -1.470628543023e-03 | -1.470628543021e-03 | -1.470628542747e-03 | 1.32e-12 | 7.0e-13 | 1.4e-12 | AGREE | 1.88e-10 | 1.86e-10 | PASS |
| a1.30 | 10 | -9.078623028185e-06 | -9.078623027702e-06 | -9.078622999676e-06 | 5.33e-11 | 5.8e-11 | 5.8e-11 | AGREE | 3.14e-09 | 3.09e-09 | PASS |
| a1.30 | 100 | -9.516472405451e-09 | -9.516472421456e-09 | -9.516472346556e-09 | 1.68e-09 | 1.4e-09 | 3.4e-09 | AGREE | 6.19e-09 | 7.87e-09 | PASS |

Supporting: scipy's D on a BVP star of a tighter tolerance against the crate's D
| star | BVP tol | gamma | D scipy | gap | gap (T10) |
|---|---|---|---|---|---|
| a1.25 | 1e-11 | 1 | -1.717646647805e-03 | 1.42e-09 | 1.41e-09 |
| a1.25 | 1e-11 | 10 | -9.874342734937e-06 | 1.04e-08 | 1.04e-08 |
| a1.25 | 1e-11 | 100 | -1.031601029098e-08 | 1.04e-08 | 1.33e-08 |

STORED: scipy's D on the T10 star of this run against `I6-mac/data/dcmp_<spec>.json` (D_T10), bar 1e-08
| star | gamma | D now | D stored | relative gap | verdict |
|---|---|---|---|---|---|
| a1.10 | 1 | -3.317766000438e-03 | -3.317766000437e-03 | 2.26e-13 | PASS |
| a1.10 | 10 | -1.572108912609e-05 | -1.572108912579e-05 | 1.86e-11 | PASS |
| a1.10 | 100 | -1.629535136772e-08 | -1.629535137849e-08 | 6.61e-10 | PASS |
| a1.20 | 1 | -2.048621445189e-03 | -2.048621445190e-03 | 2.50e-13 | PASS |
| a1.20 | 10 | -1.099640927224e-05 | -1.099640927191e-05 | 3.05e-11 | PASS |
| a1.20 | 100 | -1.145361168734e-08 | -1.145361166096e-08 | 2.30e-09 | PASS |
| a1.30 | 1 | -1.470628542747e-03 | -1.470628542749e-03 | 8.37e-13 | PASS |
| a1.30 | 10 | -9.078622999676e-06 | -9.078622999761e-06 | 9.43e-12 | PASS |
| a1.30 | 100 | -9.516472346556e-09 | -9.516472365572e-09 | 2.00e-09 | PASS |

