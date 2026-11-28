**Pilot read** (D = 6, G, h = 0.0025, δ = 1e-8 and 1e-11; raw `I298-dh610/dev/pilot`). Development pass of the full set (48 jobs, 4 lanes, nice 10) started; criteria are declared before the runs of record.

- **Control.** The member reading on #267's D = 4 run (δ = 1e-8, h = 0.01) gives t_dep 13.6149, r_th 1.002877, γ₁ 0.048315 = #267's printed values (differences 1.5e-4, 4.8e-7, 1e-7; half-unit bars 5e-4, 5e-7, 5e-7). A D = 4 pair rerun here (h = 0.02) differs from #267's (Mac) by 1.7e-6 in t_dep and 4e-9 relative in r_th (another machine's roundoff). The chain at D = 6, δ = 1e-8 is bit-identical to #246's.

| δ | t_dep | r_th | γ₁ | ṙ_th | fit rms | M plateau | T₋ / T₊ |
|---|---|---|---|---|---|---|---|
| 1e-8 | 10.776 | 1.5749 | 0.2028 | +0.084 | 3.5e-2 | 0.860133 | 13.93 / 19.57 |
| 1e-11 | 17.325 | 2.0159 | 0.1024 | +0.062 | 2.7e-2 | 1.464788 | 20.93 / 28.28 |

- **Cost** (h = 0.0025): chain 66 s / 2.5 GB (1e-8), 88 s / 3.5 GB (1e-11); pair 123 s and 160 s, 0.3 GB. At h = 0.00125 about 4× both (chain 10 to 14 GB). Full pass about 2.7 h of single-thread time.
- **Reading.** The static member's fit residual is 3e-2 at D = 6 (1e-5 at D = 4): the stall member is not static (throat speed 0.06 to 0.08 per unit proper time, #255), so r_th is the clean reading and γ₁ is not. M/r_th³ falls from 0.220 to 0.179 over the three decades: M does not scale as the throat's r_th^(n−1) there.
