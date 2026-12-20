# I91-rpi5: E_- for a zero-vorticity flat-slice warp drive (raw output)

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores, 8 GB, shared with another project), one process at a time at nice 10.
Issue: https://github.com/nmoinvaz/negative-mass/issues/91
Branch: `wip/i91-irrotational` (worktree `~/Source/negative-mass-i91`), scripts `notes/warp/irrotational.py`, design
`notes/warp/irrotational.md` (section 8 lists the amendments made after the first quick runs).

Script `ecbb6fb` for the pilots, the record run and the first controls run (HEAD 43f4f00 and later differ from ecbb6fb in `.md`
files only: `git diff ecbb6fb 43f4f00 -- notes/warp/irrotational.py` is empty). The controls were rerun at `3e25cd8`, which changes the
`fdj` mutation and adds `fdjtr`, nothing else (see below). Each log starts with `HEAD <hash> dirty: <n>` (n = 0 means the script
equals the commit) and ends with `exit <code>`.

| path | what |
|---|---|
| `launch_I91.sh`, `jobs.txt`, `memwatch.sh` | detached queue (one worker), job list, a logger of rss, load and available memory (`memwatch.log`) |
| `pilot_id8.log` | `--part=identity --idcase=8:0.5:160`: sigma R = 8, L = 3, N = 160, the largest grid |
| `pilot_id4_full.log` | `--part=identity --idcase=4:0.9:128:full`: sigma R = 4, a = 0.9, e1, e+, e-, the most iterations |
| `record_all.log` | `python3 -B irrotational.py --part=all` from `notes/warp` (the table of record, copied to `irrotational_output.txt`) |
| `record_controls.log` | `python3 -B irrotational.py --controls` from `notes/warp`, first run (script ecbb6fb): exit 1, the row `--mutate=fdj (energy)` fails |
| `record_controls2.log` | the same command at 3e25cd8: exit 0, 37 PASS rows |
| `quick/` | the quick runs before the record runs: the first identity quick run with its six misses, the second after the grids moved, the energy quick run |
| `probes/` | the three diagnosis scripts and `probe_output_transcribed.txt` (copied by hand from the terminal); post hoc, after the first controls run: `fdj_energy_quick_old.log` (the failing row run alone, ecbb6fb), `fdj_fdjtr_energy_quick_new.log` (`fdj` and `fdjtr` alone, 3e25cd8), `probe_fdj_trace.py` and its output (tr K of Natario's K, max abs), `probe_fdj_bitwise.py` and its output (unmutated `fd_J` at ecbb6fb against 3e25cd8, bitwise equal) |
| `queue.log`, `done/*.rc` | start and end times and exit status of each queue job |

## Exit codes, times, HEADs

| job | HEAD in log | exit (last line of log) | start to end |
|---|---|---|---|
| `pilot_id8` | ecbb6fb | 1 (C_WIT 5.6e-3) | 20:42:38 to 20:47:45 (5.1 min) |
| `pilot_id4_full` | 43f4f00 | 0 | 20:47:45 to 20:55:29 (7.7 min) |
| `record_all` | 43f4f00 | 1 (C_WIT) | 20:55:29 to 21:21:56 (26.5 min) |
| `record_controls` | 43f4f00 | 1 (`--mutate=fdj` row) | 21:21:56 to 22:07:58 (46.0 min) |
| `record_controls2` | 3e25cd8 | 0 | 22:17:46 to 23:05:51 (48.1 min) |

`queue.log` and `done/*.rc` hold the status of the closing `echo "exit $?"` of each job, so they read 0 for every job. The exit
codes above are the `exit` lines at the end of each log.

Peak resident size 3619928 kB at 2026-12-19 20:47:38 (the pilot at sigma R = 8, N = 160); `memwatch.log` only reports.

## The `fdj` mutation

The first `--controls` run failed one row: `--mutate=fdj (energy)` did not make `control: finite-difference J of Natario's K = his
closed-form J` fail, because the mutation dropped the d_i tr K term and tr K = 0 for Natario's K (probes/probe_fdj_trace_output.txt).
At 3e25cd8 `fdj` drops the d_j K_ij term (the control fires) and `fdjtr` drops the trace term (only the drive's J check fires).
