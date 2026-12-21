# I112-rpi5: phantom family continued past ω = 1 as quasi-bound stars

Machine: rpi5 (Raspberry Pi 5, 4 cores, aarch64, 8 GB), one process at a time, `nice -n 10`, `OMP_NUM_THREADS=1`.
Issue: https://github.com/nmoinvaz/negative-mass/issues/112

Code: `phase2/radial/` of nmoinvaz/negative-mass on branch `wip/i112-quasi-bound` (base main 5197043). Python 3.14.10 from
`negative-mass-venv314`. Run from `phase2/radial/`, with `$R` this folder. Inputs are `../negative-mass-raw/I10-rpi5/`
(`follow.jsonl`, `follow_ckpt.npz`, `snap/`, `stop.json`).

The design is in `phase2/radial/RESULTS.md` section 7, "Past ω = 1: the quasi-bound continuation (design, #112)".
Files are added below as the runs finish.

| file | what |
|---|---|
