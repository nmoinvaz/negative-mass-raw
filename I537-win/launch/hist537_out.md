| lane | step | start | end | rc | wall s | peak GiB | samples |
|---|---|---|---|---|---|---|---|
| 0 | p_s2_m0.5_e-1_nth80 | 2026-12-03T01:00:34 | 2026-12-03T01:14:34 | 0 | 840 | 14.35 | 166 |
| 0 | p_s2_m0.5_e-1_nth96 | 2026-12-03T01:14:34 | 2026-12-03T01:34:14 | 0 | 1180 | 20.30 | 234 |
| 0 | p_s4_m0.5_e-1_nth64 | 2026-12-03T01:34:14 | 2026-12-03T01:58:29 | 0 | 1455 | 20.41 | 286 |

Last log line of each run (`logs\<step>.log`), in the order of the step table:

```
points sigma 2 m 0.5 sign -1 nth 80 h 0.1: n 15088, 1 speeds; 839 s    [peak 14.35 GiB]
points sigma 2 m 0.5 sign -1 nth 96 h 0.1: n 18032, 1 speeds; 1179 s    [peak 20.30 GiB]
points sigma 4 m 0.5 sign -1 nth 64 h 0.05: n 18084, 3 speeds; 1453 s    [peak 20.41 GiB]
```

memlog.csv: 343 samples, 2026-12-03T01:00:34 to 2026-12-03T01:58:23, minimum free memory 4.85 GiB, largest sampler gap 11 s.
