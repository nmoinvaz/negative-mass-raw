| star | alpha_0 | C-S resolved | Re s (S, -eta) | E | L_out | L_out / g^2 | Re s pred = -L_out/(2E) | pred / S | E0 checks | E1 |
|---|---|---|---|---|---|---|---|---|---|---|
| U1 | 1.0781 | yes | +1.7324e-09 | -8.06486e-04 | +6.9860e-13 | 1.529e-04 | 1.7324e-09 | 1.0000 | ok | pass |
| U0 | 1.0771 | yes | +7.9701e-11 | -7.77728e-04 | +3.0993e-14 | 1.364e-04 | 7.9702e-11 | 1.0000 | ok | pass |
| U2 | 1.0719 | yes | +3.5033e-08 | -6.23429e-04 | +1.0920e-11 | 9.891e-05 | 3.5033e-08 | 1.0000 | ok | pass |
| G0 | 1.18088 | yes | +2.1731e-16 | -5.79088e-03 | +2.6422e-16 | 4.467e-01 | 9.1252e-14 | 419.9148 | FAIL | E < 0 yes; ratio reported, no bar |

| U1 mutation | E0 ok_checks | E | pred / S | E1 | fired by |
|---|---|---|---|---|---|
| swapab | FAIL | -8.06354e-04 | 1.0002 | pass | E0 |
| c2 | FAIL | -3.21769e-03 | 0.2506 | FAIL | E0, E1 |
| noH0p | FAIL | -8.07070e-04 | 28.1630 | FAIL | E0, E1 |
| noi | FAIL | -8.06420e-04 | 149.3983 | FAIL | E0, E1 |
| csign | FAIL | -8.06486e-04 | 1.0000 | pass | E0 |
| drop_H0F | ok | -8.06268e-04 | 1.0003 | pass | none (MISSED) |
| Ecut3 | ok | -7.73321e-04 | 1.0429 | pass | none (MISSED) |
| noBW | ok | -8.06486e-04 | 0.2500 | FAIL | E1 |
