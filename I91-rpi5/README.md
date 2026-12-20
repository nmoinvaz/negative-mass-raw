# I91-rpi5: E_- for a zero-vorticity flat-slice warp drive (raw output)

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores, 8 GB, shared with another project), one process at a time at nice 10.
Issue: https://github.com/nmoinvaz/negative-mass/issues/91
Branch: `wip/i91-irrotational` (worktree `~/Source/negative-mass-i91`), scripts `notes/warp/irrotational.py`, design
`notes/warp/irrotational.md` (section 8 lists the amendments made after the first quick runs).

Script frozen at `ecbb6fb` for every run of record; each log starts with `HEAD <hash> dirty: <n>` (n = 0 means the script
equals the commit) and ends with `exit <code>`.

| path | what |
|---|---|
| `launch_I91.sh`, `jobs.txt`, `memwatch.sh` | detached queue (one worker), job list, a logger of rss, load and available memory (`memwatch.log`) |
| `pilot_id8.log` | `--part=identity --idcase=8:0.5:160`: sigma R = 8, L = 3, N = 160, the largest grid |
| `pilot_id4_full.log` | `--part=identity --idcase=4:0.9:128:full`: sigma R = 4, a = 0.9, e1, e+, e-, the most iterations |
| `record_all.log` | `python3 -B irrotational.py --part=all` from `notes/warp` (the table of record, copied to `irrotational_output.txt`) |
| `record_controls.log` | `python3 -B irrotational.py --controls` from `notes/warp` (every mutation run in a subprocess) |
| `quick/` | the quick runs before the record runs: the first identity quick run with its six misses, the second after the grids moved, the energy quick run |
| `probes/` | the three diagnosis scripts and `probe_output_transcribed.txt` (copied by hand from the terminal) |
| `queue.log`, `done/*.rc` | start and end times and exit status of each queue job |

Exit codes and run times are filled in below at each post.
