# I285-mac: the coordinator's Mac side of #285 (where the laptop's noise-free runs part from #267's)

Machine: the coordinator's Mac (Apple M5, macOS), issue https://github.com/nmoinvaz/negative-mass/issues/285. The runs of record
are in `I285-win`. Their declared gate (the noise-free realization reproduces #267's stored member and chain bit for bit) fails on
the laptop at all four (h, E); on the Mac it held in the pilot (h = 0.01, E = 12). AGENTS.md: a control that fires stops the work
until the cause is known, so the analysis waits for this probe.

`probe_mac/`: `settled_mass_rn_probe.py run --out=probe_mac --pstar=~/Source/negative-mass-raw/I267-mac/runs --h=0.01 --e=12`
(wip/i285-roundoff-scatter at c6ac2d0, `NUMBA_NUM_THREADS=1`, nice 10). Two runs on the Mac compare equal (0 items differ);
`compare --mutate=ulp` fires on P3 only (exit 1). The laptop runs the same command into `I285-win/probe_win` and compares.

`probe_mac2/` (c4c8b7c, the probe with P1.x, the hash of its input): equal to `probe_mac` except the new key; P1.x = ee9bb27af0ef404f.
Its arrays are not kept (45 MB, equal to `probe_mac`'s; regenerated in 16 s).
