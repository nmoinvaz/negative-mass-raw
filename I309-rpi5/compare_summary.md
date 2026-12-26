| arm | job | exit, base / new | checks, base | checks, new | comparison | CPU time, new against base |
|---|---|---|---|---|---|---|
| off | walkdump | 0 / 0 | - | - | cases 442, walks that differ 2 (outcome kind unchanged in 2), loc counts that differ 2; only the two planted walks | -67.7% (68 s to 22 s) |
| off | bin | 0 / 0 | - | - | 8 files, 8 byte-identical | -69.5% (141 s to 43 s) |
| off | offgrid | 0 / 0 | 16 of 16 | 16 of 16 | 0 gated differences in 68 lines; dump 685 records, 0 files missing, 0 eta* differ, largest rel. 0.00e+00; exit 0 | -14.8% (167 s to 142 s) |
| off | global | 0 / 0 | 17 of 17; controls 13 of 13 | 17 of 17; controls 13 of 13 | 0 gated differences in 126 lines; exit 0; control logs compared: 13; with gated differences or missing: 0; exit codes that differ: 0 | -28.9% (2262 s to 1608 s) |
| off | loglog | 0 / 0 | 20 of 20; controls 17 of 17 | 20 of 20; controls 17 of 17 | 0 gated differences in 124 lines; exit 0; control logs compared: 17; with gated differences or missing: 0; exit codes that differ: 0 | -9.8% (1225 s to 1105 s) |
| on | walkdump | 0 / 0 | - | - | cases 442, walks that differ 6 (outcome kind unchanged in 2), loc counts that differ 6 | -4.4% (483 s to 462 s) |
| on | bin | 0 / 0 | - | - | 8 files, 6 byte-identical; differ: scan.out, scan_r8.out | -10.2% (870 s to 781 s) |
| on | offgrid | 1 / 0 | 15 of 16, fails ['regress167'] | 16 of 16 | 3 gated differences in 69 lines; dump 685 records, 0 files missing, 0 eta* differ, largest rel. 0.00e+00; exit 1 | -1.6% (989 s to 973 s) |
| on | global | 1 / 0 | 16 of 17, fails ['scan']; controls 13 of 13 | 17 of 17; controls 13 of 13 | 50 gated differences in 123 lines; exit 1; control logs compared: 13; with gated differences or missing: 1; exit codes that differ: 0 | +12.9% (5034 s to 5682 s) |
| on | loglog | 1 / 1 | 19 of 20, fails ['basin']; controls 17 of 17 | 19 of 20, fails ['basin']; controls 17 of 17 | 0 gated differences in 125 lines; exit 0; control logs compared: 17; with gated differences or missing: 0; exit codes that differ: 0 | -7.4% (2504 s to 2319 s) |
