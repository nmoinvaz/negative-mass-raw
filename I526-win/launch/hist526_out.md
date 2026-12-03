| lane | step | start | end | rc | wall s | peak GiB | samples |
|---|---|---|---|---|---|---|---|
| 0 | runs7_scan_s2_m3.5_e-1 | 2026-12-02T12:27:34 | 2026-12-02T12:29:24 | 0 | 110 | 1.55 | 22 |
| 0 | runs7_scan_s2_m3.5_e1 | 2026-12-02T12:29:24 | 2026-12-02T12:31:33 | 0 | 129 | 1.55 | 26 |
| 0 | runs7_scan_s2_m4.5_e-1 | 2026-12-02T12:31:33 | 2026-12-02T12:33:21 | 0 | 108 | 1.55 | 20 |
| 0 | runs7_scan_s2_m4.5_e1 | 2026-12-02T12:33:21 | 2026-12-02T12:35:09 | 0 | 108 | 1.55 | 22 |
| 0 | runs100_scan_s2_m0.5_e-1 | 2026-12-02T12:35:09 | 2026-12-02T20:08:09 | 0 | 27180 | 1.65 | 5298 |
| 1 | runs7_scan_s4_m3.5_e-1 | 2026-12-02T12:27:34 | 2026-12-02T12:34:08 | 0 | 394 | 3.19 | 78 |
| 1 | runs7_scan_s4_m3.5_e1 | 2026-12-02T12:34:08 | 2026-12-02T12:40:32 | 0 | 384 | 3.19 | 74 |
| 1 | runs7_scan_s4_m4.5_e-1 | 2026-12-02T12:40:32 | 2026-12-02T12:46:31 | 0 | 359 | 3.19 | 71 |
| 1 | runs7_scan_s4_m4.5_e1 | 2026-12-02T12:46:31 | 2026-12-02T12:52:22 | 0 | 351 | 3.19 | 68 |
| 1 | res_rout_scan_s2_m0.5_e-1 | 2026-12-02T12:52:22 | 2026-12-02T20:59:28 | 0 | 29226 | 1.82 | 5698 |
| 2 | runs100_scan_s4_m0.5_e-1 | 2026-12-02T12:27:34 | 2026-12-02T21:57:14 | 0 | 34180 | 3.42 | 6672 |
| 3 | res_nth_scan_s2_m0.5_e-1 | 2026-12-02T12:27:35 | 2026-12-02T23:57:08 | 0 | 41373 | 2.69 | 8090 |

Last log line of each run (`logs\<step>.log`), in the order of the step table:

```
scan sigma 2 m 3.5 sign -1: vc 3.744900, n 4600, L 0.0584, 16 samples to v/vc 40.000, reached True, least s 0.515670 at v/vc 40.000; 109 s
scan sigma 2 m 3.5 sign +1: vc 3.744900, n 4600, L 0.0584, 15 samples to v/vc 40.000, reached True, least s 0.596715 at v/vc 40.000; 128 s
scan sigma 2 m 4.5 sign -1: vc 3.744900, n 4600, L 0.0478, 13 samples to v/vc 40.000, reached True, least s 0.597753 at v/vc 40.000; 107 s
scan sigma 2 m 4.5 sign +1: vc 3.744900, n 4600, L 0.0478, 13 samples to v/vc 40.000, reached True, least s 0.661635 at v/vc 40.000; 106 s
scan sigma 2 m 0.5 sign -1: vc 3.744900, n 4784, L 0.2403, 733 samples to v/vc 100.000, reached True, least s 0.095891 at v/vc 76.475; 27179 s
scan sigma 4 m 3.5 sign -1: vc 2.470971, n 6850, L 0.0944, 17 samples to v/vc 40.000, reached True, least s 0.527338 at v/vc 40.000; 392 s
scan sigma 4 m 3.5 sign +1: vc 2.470971, n 6850, L 0.0944, 16 samples to v/vc 40.000, reached True, least s 0.600020 at v/vc 40.000; 383 s
scan sigma 4 m 4.5 sign -1: vc 2.470971, n 6850, L 0.0787, 14 samples to v/vc 40.000, reached True, least s 0.602865 at v/vc 40.000; 358 s
scan sigma 4 m 4.5 sign +1: vc 2.470971, n 6850, L 0.0787, 13 samples to v/vc 40.000, reached True, least s 0.660874 at v/vc 40.000; 350 s
scan sigma 2 m 0.5 sign -1: vc 3.744900, n 5044, L 0.2404, 733 samples to v/vc 100.000, reached True, least s 0.095860 at v/vc 76.470; 29225 s
scan sigma 4 m 0.5 sign -1: vc 2.470971, n 7124, L 0.3425, 533 samples to v/vc 100.000, reached True, least s 0.124764 at v/vc 65.076; 34179 s
scan sigma 2 m 0.5 sign -1: vc 3.744900, n 6256, L 0.2403, 787 samples to v/vc 100.000, reached True, least s 0.087381 at v/vc 100.000; 41373 s
```

memlog.csv: 4045 samples, 2026-12-02T12:27:35 to 2026-12-02T23:57:00, minimum free memory 13.04 GiB, largest sampler gap 11 s.
