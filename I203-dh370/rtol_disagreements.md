rows 126, the two tolerances end in different places on 37

| index | F_inf | C | #207 | rtol 1e-12: end | below the crossing | accepted | rejected | rtol 1e-14: end | below the crossing | accepted | rejected | seconds | difference (eta, F) | crate from the rtol 1e-12 state |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 16 | -2 | -30000 |  | a3->0 vertical | 4.48e-7 | 1631 | 0 | a3->0 vertical | 4.408e-6 | 9346 | 7316 | 925 | 2.3e-06,1.7e-06 | agrees |
| 19 | 2 | 30000 |  | a3->0 vertical | 4.48e-7 | 1631 | 0 | a3->0 vertical | 4.408e-6 | 9346 | 7316 | 910 | 2.3e-06,1.7e-06 | agrees |
| 43 | 5 | 30000 | F->0 | a3->0 vertical | 4.701e-6 | 1456 | 1 | a3->0 transversal | 0.07826 | 19772 | 17 | 128 | 1.6e-02,1.5e-02 | agrees |
| 65 | 12 | 100000 | F->0 | a3->0 vertical | 5.14e-6 | 1412 | 5 | a3->0 transversal | 0.03318 | 13253 | 16 | 84 | 2.8e-03,2.8e-03 | agrees |
| 78 | 24 | 300000 | F->0 | a3->0 vertical | 3.736e-6 | 1393 | 3 | a3->0 transversal | 0.01663 | 11307 | 15 | 70 | 6.9e-04,6.9e-04 | agrees |
| 84 | 32 | 1e+06 |  | a3->0 vertical | 8.44e-7 | 1448 | 1 | a3->0 transversal | 0.01253 | 18912 | 16 | 125 | 3.9e-04,3.9e-04 | agrees |
| 89 | 64 | 1e+06 | F->0 | a3->0 transversal | 0.0063 | 4136 | 7 | a3->0 transversal | 0.006255 | 9922 | 18 | 65 | 7.1e-07,1.0e-06 | not applicable |
| 90 | 64 | 3e+06 |  | a3->0 vertical | 4.98e-7 | 1439 | 1 | a3->0 transversal | 0.006267 | 17602 | 15 | 112 | 9.8e-05,9.8e-05 | agrees |
| 94 | 128 | -3e+06 | F->0 | a3->0 transversal | 0.003148 | 3648 | 9 | a3->0 transversal | 0.003128 | 8753 | 19 | 56 | 1.5e-07,2.2e-07 | not applicable |
| 95 | 128 | -1e+06 | TINYSTEP | a3->0 transversal | 0.003163 | 4535 | 7 | a3->0 transversal | 0.003131 | 10812 | 16 | 70 | 2.5e-07,3.6e-07 | not applicable |
| 96 | 128 | -300000 |  | a3->0 vertical | 6.73e-7 | 1396 | 4 | a3->0 transversal | 0.003136 | 11514 | 16 | 74 | 2.4e-05,2.5e-05 | agrees |
| 97 | 128 | -100000 |  | a3->0 vertical | 6.467e-7 | 1397 | 3 | a3->0 transversal | 0.003122 | 11712 | 15 | 64 | 2.4e-05,2.4e-05 | agrees |
| 98 | 128 | -30000 |  | a3->0 vertical | 6.38e-7 | 1396 | 3 | a3->0 transversal | 0.003132 | 11782 | 16 | 58 | 2.4e-05,2.5e-05 | agrees |
| 99 | 128 | -10000 |  | a3->0 vertical | 6.355e-7 | 1397 | 3 | a3->0 transversal | 0.003136 | 11802 | 16 | 46 | 2.4e-05,2.5e-05 | agrees |
| 100 | 128 | -3000 |  | a3->0 vertical | 6.342e-7 | 1397 | 3 | a3->0 transversal | 0.003137 | 11809 | 16 | 48 | 2.5e-05,2.5e-05 | agrees |
| 101 | 128 | -1000 |  | a3->0 vertical | 6.346e-7 | 1397 | 3 | a3->0 transversal | 0.003138 | 11811 | 16 | 53 | 2.5e-05,2.5e-05 | agrees |
| 102 | 128 | -300 |  | a3->0 vertical | 6.336e-7 | 1397 | 3 | a3->0 transversal | 0.003126 | 11811 | 15 | 56 | 2.4e-05,2.4e-05 | agrees |
| 103 | 128 | -100 |  | a3->0 vertical | 6.345e-7 | 1397 | 3 | a3->0 transversal | 0.003121 | 11811 | 15 | 59 | 2.4e-05,2.4e-05 | agrees |
| 104 | 128 | -30 |  | a3->0 vertical | 6.336e-7 | 1397 | 3 | a3->0 transversal | 0.00312 | 11811 | 15 | 50 | 2.4e-05,2.4e-05 | agrees |
| 105 | 128 | -10 |  | a3->0 vertical | 6.345e-7 | 1397 | 3 | a3->0 transversal | 0.00314 | 11812 | 15 | 58 | 2.5e-05,2.5e-05 | agrees |
| 106 | 128 | -3 |  | a3->0 vertical | 6.336e-7 | 1397 | 3 | a3->0 transversal | 0.003138 | 11812 | 16 | 48 | 2.5e-05,2.5e-05 | agrees |
| 107 | 128 | -1 |  | a3->0 vertical | 6.345e-7 | 1397 | 3 | a3->0 transversal | 0.003138 | 11812 | 16 | 67 | 2.5e-05,2.5e-05 | agrees |
| 108 | 128 | 0 |  | a3->0 vertical | 6.339e-7 | 1397 | 3 | a3->0 transversal | 0.003138 | 11812 | 16 | 68 | 2.5e-05,2.5e-05 | agrees |
| 109 | 128 | 1 |  | a3->0 vertical | 6.344e-7 | 1397 | 3 | a3->0 transversal | 0.003138 | 11812 | 16 | 67 | 2.5e-05,2.5e-05 | agrees |
| 110 | 128 | 3 |  | a3->0 vertical | 6.342e-7 | 1397 | 3 | a3->0 transversal | 0.003138 | 11812 | 16 | 68 | 2.5e-05,2.5e-05 | agrees |
| 111 | 128 | 10 |  | a3->0 vertical | 6.344e-7 | 1397 | 3 | a3->0 transversal | 0.003138 | 11812 | 16 | 68 | 2.5e-05,2.5e-05 | agrees |
| 112 | 128 | 30 |  | a3->0 vertical | 6.342e-7 | 1397 | 3 | a3->0 transversal | 0.003137 | 11812 | 16 | 70 | 2.5e-05,2.5e-05 | agrees |
| 113 | 128 | 100 |  | a3->0 vertical | 6.343e-7 | 1397 | 3 | a3->0 transversal | 0.003136 | 11812 | 16 | 68 | 2.4e-05,2.5e-05 | agrees |
| 114 | 128 | 300 |  | a3->0 vertical | 6.342e-7 | 1397 | 3 | a3->0 transversal | 0.003132 | 11812 | 16 | 69 | 2.4e-05,2.5e-05 | agrees |
| 115 | 128 | 1000 |  | a3->0 vertical | 6.343e-7 | 1397 | 3 | a3->0 transversal | 0.00314 | 11813 | 15 | 67 | 2.5e-05,2.5e-05 | agrees |
| 116 | 128 | 3000 |  | a3->0 vertical | 6.333e-7 | 1397 | 3 | a3->0 transversal | 0.00312 | 11814 | 15 | 69 | 2.4e-05,2.4e-05 | agrees |
| 117 | 128 | 10000 |  | a3->0 vertical | 6.325e-7 | 1397 | 3 | a3->0 transversal | 0.003121 | 11821 | 15 | 66 | 2.4e-05,2.4e-05 | agrees |
| 118 | 128 | 30000 |  | a3->0 vertical | 6.298e-7 | 1397 | 3 | a3->0 transversal | 0.003127 | 11841 | 15 | 68 | 2.4e-05,2.4e-05 | agrees |
| 119 | 128 | 100000 |  | a3->0 vertical | 6.223e-7 | 1398 | 3 | a3->0 transversal | 0.003121 | 11910 | 15 | 68 | 2.4e-05,2.4e-05 | agrees |
| 120 | 128 | 300000 |  | a3->0 vertical | 5.985e-7 | 1401 | 6 | a3->0 transversal | 0.003133 | 12108 | 16 | 59 | 2.4e-05,2.5e-05 | agrees |
| 121 | 128 | 1e+06 |  | a3->0 vertical | 5.267e-7 | 1405 | 3 | a3->0 transversal | 0.00312 | 12792 | 15 | 72 | 2.4e-05,2.4e-05 | agrees |
| 122 | 128 | 3e+06 |  | a3->0 vertical | 3.801e-7 | 1420 | 2 | a3->0 transversal | 0.003133 | 14704 | 15 | 83 | 2.4e-05,2.5e-05 | agrees |
