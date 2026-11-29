#!/bin/bash
# Control (coordinator's ruling 2026-11-28): D = 6, h = 0.0025, delta = 1e-8 (both chains reach the limit) with dxp = 18 instead of 14, into dev/dxp18_ctl; compared with pass 1's run by ctl_dxp.py
RAW=$HOME/Source/negative-mass-raw/I298-dh610
out=$RAW/dev/dxp18_ctl/D6_G_k1/e8; mkdir -p $out/logs
export NUMBA_NUM_THREADS=1 OMP_NUM_THREADS=1
cd $HOME/Source/negative-mass-i298/notes/wormhole_evolution || exit 99
timeout 7200 $HOME/Source/negative-mass-venv314/bin/python settled_mass_delta_d56.py job --n=4 --k=1 --e=8 --dxp=18 --out=$out/chain --pstar=$RAW/runs/pstar > $out/logs/job.log 2> $out/logs/job.err
echo $? > $out/logs/job.rc
