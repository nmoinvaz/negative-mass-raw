| lane | step | start | end | rc | wall s | peak GiB | samples |
|---|---|---|---|---|---|---|---|
| 0 | p_s2_m0.5_e-1_nth64 | 2026-12-03T00:12:54 | 2026-12-03T00:28:56 | 0 | 962 | 9.43 | 190 |
| 0 | p_s4_m0.5_e-1_nth48 | 2026-12-03T00:28:56 | 2026-12-03T00:42:24 | 0 | 808 | 11.90 | 158 |
| 1 | p_s2_m0.5_e-1_nth24 | 2026-12-03T00:12:55 | 2026-12-03T00:15:38 | 0 | 163 | 1.65 | 32 |
| 1 | p_s2_m0.5_e-1_nth32 | 2026-12-03T00:15:38 | 2026-12-03T00:21:07 | 0 | 329 | 2.69 | 66 |
| 1 | p_s2_m0.5_e-1_nth48 | 2026-12-03T00:21:07 | 2026-12-03T00:29:21 | 0 | 494 | 5.55 | 96 |
| 1 | p_s2_m0.5_e-1_nth24_offset | 2026-12-03T00:29:21 | 2026-12-03T00:30:04 | 0 | 43 | 1.65 | 10 |
| 2 | p_s4_m0.5_e-1_nth24 | 2026-12-03T00:12:55 | 2026-12-03T00:16:53 | 0 | 238 | 3.42 | 48 |
| 2 | p_s4_m0.5_e-1_nth32 | 2026-12-03T00:16:53 | 2026-12-03T00:24:30 | 0 | 457 | 5.68 | 90 |
| 2 | p_s2_m1.5_e-1_nth48 | 2026-12-03T00:24:30 | 2026-12-03T00:28:49 | 0 | 259 | 5.35 | 50 |

Last log line of each run (`logs\<step>.log`), in the order of the step table:

```
points sigma 2 m 0.5 sign -1 nth 64 h 0.1: n 12144, 4 speeds; 960 s    [peak 9.43 GiB]
points sigma 4 m 0.5 sign -1 nth 48 h 0.05: n 13700, 4 speeds; 807 s    [peak 11.90 GiB]
points sigma 2 m 0.5 sign -1 nth 24 h 0.1: n 4784, 4 speeds; 162 s    [peak 1.65 GiB]
points sigma 2 m 0.5 sign -1 nth 32 h 0.1: n 6256, 4 speeds; 328 s    [peak 2.69 GiB]
points sigma 2 m 0.5 sign -1 nth 48 h 0.1: n 9200, 4 speeds; 493 s    [peak 5.55 GiB]
points sigma 2 m 0.5 sign -1 nth 24 h 0.1: n 4784, 1 speeds; 42 s    [peak 1.65 GiB]
points sigma 4 m 0.5 sign -1 nth 24 h 0.05: n 7124, 4 speeds; 237 s    [peak 3.42 GiB]
points sigma 4 m 0.5 sign -1 nth 32 h 0.05: n 9316, 4 speeds; 456 s    [peak 5.68 GiB]
points sigma 2 m 1.5 sign -1 nth 48 h 0.1: n 9016, 2 speeds; 258 s    [peak 5.35 GiB]
```

memlog.csv: 174 samples, 2026-12-03T00:12:56 to 2026-12-03T00:42:14, minimum free memory 9.61 GiB, largest sampler gap 11 s.
