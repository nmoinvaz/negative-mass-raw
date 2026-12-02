| lane | step | start | end | rc | wall s | peak GiB | samples |
|---|---|---|---|---|---|---|---|
| 0 | planted | 2026-12-02T10:59:40 | 2026-12-02T11:08:50 | 0 | 550 | 1.65 | 108 |
| 0 | mut_half_scan_s2_m0.5_e-1 | 2026-12-02T11:08:50 | 2026-12-02T11:16:59 | 0 | 489 | 1.65 | 96 |
| 0 | mut_lip_scan_s2_m0.5_e-1 | 2026-12-02T11:16:59 | 2026-12-02T11:18:16 | 0 | 77 | 1.65 | 16 |
| 0 | scan_s4_m0.5_e-1 | 2026-12-02T11:18:16 | 2026-12-02T12:01:48 | 0 | 2612 | 3.42 | 512 |
| 0 | scan_s2_m1.5_e-1 | 2026-12-02T12:01:48 | 2026-12-02T12:05:07 | 0 | 199 | 1.55 | 38 |
| 0 | scan_s2_m2.5_e-1 | 2026-12-02T12:05:07 | 2026-12-02T12:06:52 | 0 | 105 | 1.55 | 22 |
| 1 | scan_s4_m0.5_e1 | 2026-12-02T10:59:40 | 2026-12-02T11:28:09 | 0 | 1709 | 3.42 | 336 |
| 1 | scan_s2_m1.5_e1 | 2026-12-02T11:28:09 | 2026-12-02T11:33:13 | 0 | 304 | 1.55 | 58 |
| 1 | scan_s2_m2.5_e1 | 2026-12-02T11:33:13 | 2026-12-02T11:36:33 | 0 | 200 | 1.55 | 40 |
| 2 | scan_s4_m1.5_e-1 | 2026-12-02T10:59:40 | 2026-12-02T11:13:33 | 0 | 833 | 3.19 | 164 |
| 2 | scan_s4_m1.5_e1 | 2026-12-02T11:13:33 | 2026-12-02T11:24:22 | 0 | 649 | 3.19 | 126 |
| 2 | scan_s2_m0.5_e1 | 2026-12-02T11:24:22 | 2026-12-02T11:40:05 | 0 | 943 | 1.65 | 186 |
| 3 | scan_s4_m2.5_e-1 | 2026-12-02T10:59:41 | 2026-12-02T11:08:28 | 0 | 527 | 3.19 | 104 |
| 3 | scan_s4_m2.5_e1 | 2026-12-02T11:08:28 | 2026-12-02T11:16:38 | 0 | 490 | 3.19 | 96 |
| 3 | scan_s2_m0.5_e-1 | 2026-12-02T11:16:38 | 2026-12-02T11:48:25 | 0 | 1907 | 1.65 | 374 |

`planted` P lines (`logs\planted.log`):

```
  P1 PASS: s_min(+-i) below 1e-3: 1.1e-04, 1.1e-04
  P2 PASS: real-v s_min above 0.5: 0.7520
  P3 PASS: the certificate finds roots near +-i and no real root in [-3, 3]: 4 roots within 2e-2 of +-i (-0.0000+0.9996j, -0.0000-0.9996j, 0.0000+1.0004j, 0.0000-1.0004j), real in range 0
planted: PASS
```

Last line of each `mut_*` log:

```
mut_half_scan_s2_m0.5_e-1 (rc 0): scan sigma 2 m 0.5 sign -1: vc 3.744900, n 4784, L 0.4806, 79 samples to v/vc 10.000, reached True, least s 0.157817 at v/vc 10.000; 488 s
mut_lip_scan_s2_m0.5_e-1 (rc 0): scan sigma 2 m 0.5 sign -1: vc 3.744900, n 4784, L 0.2403, 3 samples to v/vc 4.000, reached True, least s 0.347574 at v/vc 4.000; 76 s
```

Last log line of each run (`logs\<step>.log`), in the order of the step table:

```
scan sigma 4 m 0.5 sign -1: vc 2.470971, n 7124, L 0.3425, 170 samples to v/vc 40.000, reached True, least s 0.145838 at v/vc 40.000; 2611 s
scan sigma 2 m 1.5 sign -1: vc 3.744900, n 4600, L 0.1107, 45 samples to v/vc 40.000, reached True, least s 0.279461 at v/vc 40.000; 198 s
scan sigma 2 m 2.5 sign -1: vc 3.744900, n 4600, L 0.0756, 24 samples to v/vc 40.000, reached True, least s 0.411135 at v/vc 40.000; 104 s
scan sigma 4 m 0.5 sign +1: vc 2.470971, n 7124, L 0.3425, 93 samples to v/vc 40.000, reached True, least s 0.282931 at v/vc 40.000; 1708 s
scan sigma 2 m 1.5 sign +1: vc 3.744900, n 4600, L 0.1107, 34 samples to v/vc 40.000, reached True, least s 0.406843 at v/vc 40.000; 303 s
scan sigma 2 m 2.5 sign +1: vc 3.744900, n 4600, L 0.0756, 21 samples to v/vc 40.000, reached True, least s 0.513719 at v/vc 40.000; 199 s
scan sigma 4 m 1.5 sign -1: vc 2.470971, n 6850, L 0.1679, 43 samples to v/vc 40.000, reached True, least s 0.306845 at v/vc 40.000; 832 s
scan sigma 4 m 1.5 sign +1: vc 2.470971, n 6850, L 0.1679, 33 samples to v/vc 40.000, reached True, least s 0.420866 at v/vc 40.000; 647 s
scan sigma 2 m 0.5 sign +1: vc 3.744900, n 4784, L 0.2403, 100 samples to v/vc 40.000, reached True, least s 0.267109 at v/vc 40.000; 942 s
scan sigma 4 m 2.5 sign -1: vc 2.470971, n 6850, L 0.1192, 24 samples to v/vc 40.000, reached True, least s 0.430901 at v/vc 40.000; 527 s
scan sigma 4 m 2.5 sign +1: vc 2.470971, n 6850, L 0.1192, 21 samples to v/vc 40.000, reached True, least s 0.522264 at v/vc 40.000; 489 s
scan sigma 2 m 0.5 sign -1: vc 3.744900, n 4784, L 0.2403, 215 samples to v/vc 40.000, reached True, least s 0.120113 at v/vc 40.000; 1905 s
```

memlog.csv: 396 samples, 2026-12-02T10:59:41 to 2026-12-02T12:06:48, minimum free memory 11.73 GiB, largest sampler gap 11 s.
