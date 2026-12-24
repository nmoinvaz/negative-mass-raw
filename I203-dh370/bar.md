subset (b) of 12.8: `random.Random(203).sample(population, 20)`, the population the 120 records of conical_kappa_ends_records.json outside the six, in file order, drawn before any run on them

| index | F_inf | C |
|---|---|---|
| 3 | 1.5 | 300000 |
| 4 | 1.5 | 1e+06 |
| 6 | 1.5 | 1e+07 |
| 12 | -2 | -3e+06 |
| 13 | -2 | -1e+06 |
| 29 | 3 | 300000 |
| 32 | 3 | 1e+07 |
| 33 | 3 | 3e+07 |
| 35 | 4 | 30000 |
| 47 | 5 | 3e+06 |
| 65 | 12 | 100000 |
| 80 | 24 | 3e+06 |
| 82 | 24 | 3e+07 |
| 86 | 32 | 1e+07 |
| 97 | 128 | -100000 |
| 101 | 128 | -1000 |
| 105 | 128 | -10 |
| 111 | 128 | 10 |
| 113 | 128 | 100 |
| 124 | 128 | 3e+07 |

only: 1.5:300000,1.5:1e+06,1.5:1e+07,-2:-3e+06,-2:-1e+06,3:300000,3:1e+07,3:3e+07,4:30000,5:3e+06,12:100000,24:3e+06,24:3e+07,32:1e+07,128:-100000,128:-1000,128:-10,128:10,128:100,128:3e+07

agreement bar: crossing distance within 1e-06 of the B reference's Hermite zero; events of the two tolerances within 1e-06 of their distance, a vertical end within 1e-09

| F_inf | C | B reference | its zero (below eta_kappa) | rtol 1e-12: first crossing | difference | rtol 1e-14: first crossing | difference | F'' there | against B | observation: the reference's own zero | difference of the 1e-12 run |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1.5 | 10000 | 1.5_10000_1e-18_60_cap0.0002 | 0.1696677855 | 0.1696678003 | 8.7e-08 | 0.1696678003 | 8.7e-08 | -4.4430284 | confirmed | 0.1696678001 | 1.0e-9 |
| 2 | 30000 | 2_30000_1e-18_60_cap0.0002 | 0.1606247461 | 0.160624694 | 3.2e-07 | 0.160624694 | 3.2e-07 | -5.4450088 | confirmed | 0.1606246936 | 2.6e-9 |
| 5 | 30000 | 5_30000_1e-16_34_cap0.0002 | 0.0777309939 | 0.07773095761 | 4.7e-07 | 0.07773095758 | 4.7e-07 | -12.68208 | confirmed | 0.07773095676 | 1.1e-8 |
| 16 | 1e+06 | 16_1000000_1e-18_60_cap0.0002 | 0.02489149757 | 0.02489149743 | 5.6e-09 | 0.02489149743 | 5.6e-09 | -40.365569 | confirmed | 0.0248914973 | 5.2e-9 |
| 64 | 1e+06 | 64_1000000_1e-18_60_cap0.0002 | 0.006238814545 | 0.006238813955 | 9.5e-08 | 0.006238813953 | 9.5e-08 | -161.35956 | confirmed | 0.006238813947 | 1.3e-9 |
| 128 | -30000 | 128_-30000_1e-16_34_cap0.0002 | 0.003119401712 | 0.003119400508 | 3.9e-07 | 0.003119400507 | 3.9e-07 | -322.75081 | confirmed | 0.003119400473 | 1.1e-8 |

| F_inf | C | events at rtol 1e-12 (distance below eta_kappa) | events at rtol 1e-14 | the two tolerances: crossing, end (eta_e, F_e) | end distance below eta_kappa, relative difference | seconds |
|---|---|---|---|---|---|---|
| 1.5 | 10000 | cross 0.1696678003 ; turn 0.5272538364 | cross 0.1696678003 ; turn 0.5272538354 | differ: 1.3e-10 end 9.8e-10,1.7e-03 | 1.9e-09 | 1392.8 |
| 2 | 30000 | cross 0.160624694 ; turn 0.5055796279 | cross 0.160624694 ; turn 0.5055795858 | differ: 1.9e-10 end 3.4e-08,3.2e-03 | 8.3e-08 | 2325.2 |
| 5 | 30000 | cross 0.07773095761 ; turn 0.2658142355 | cross 0.07773095758 ; turn 0.2658142631 | differ: 3.8e-10 end 6.0e-09,2.1e-05 | 1.0e-07 | 446.0 |
| 16 | 1e+06 | cross 0.02489149743 ; turn 0.08632554102 | cross 0.02489149743 ; turn 0.08632532299 | differ: 2.5e-12 end 1.4e-08,2.9e-05 | 2.5e-06 | 1671.5 |
| 64 | 1e+06 | cross 0.006238813955 ; turn 0.02166450874 | cross 0.006238813953 ; turn 0.0216643853 | differ: 3.0e-10 end 1.9e-09,3.9e-06 | 5.7e-06 | 64.0 |
| 128 | -30000 | cross 0.003119400508 ; turn 0.01083286544 | cross 0.003119400507 ; turn 0.01083286595 | differ: 4.6e-10 end 4.0e-12,8.1e-09 | 4.7e-08 | 98.9 |
