# I29-rpi5: raw output of the charged pair's merge-limit derivation (premise check, scaled problem, finite-D comparison)

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores), worktree `~/Source/negative-mass-i29` on `wip/i29-merge-limit`,
2026-12-17.
Issue: https://github.com/nmoinvaz/negative-mass/issues/29

Task: derive the leading-order merge limit e* = lim eps2*(D-2)^2 of the symmetric charged wormhole's two real growth
rates. Scripts are in `notes/wormhole_largeD/general/` of that branch and run with
`~/Source/negative-mass-venv314/bin/python`, one at a time, `nice -n 10`, `OMP_NUM_THREADS=1`.

Contents are added as the runs finish; each file's last line holds its exit code and wall time.
