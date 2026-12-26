#!/bin/bash
# usage: bin_outputs.sh OUTDIR   stdout of the walk.rs commands of the binary in the crate's target/release, one file each
B=$HOME/Source/negative-mass-i309/notes/warp/conical_global/target/release/conical_global
OUT=$1
mkdir -p "$OUT"
FIS=0.25,0.5,0.75,1,1.5,2,3,4,-0.5,-1,-2
CS=-3000,-1000,-300,-100,-30,-10,-3,-1,0,1,3,10,30,100,300,1000,3000
F0S=0.1,0.25,0.5,0.75,1.5,2,3,5,-0.5,-2
F1S=-100,-10,-1,-0.1,-0.01,0.01,0.1,1,10,100
run() { local f=$1; shift; "$B" "$@" > "$OUT/$f.out" 2> "$OUT/$f.err"; local rc=$?; echo "$f rc=$rc lines=$(wc -l < "$OUT/$f.out")"; }
run scan_r8 scan $FIS $CS --rstop=1e-8
run scan scan $FIS $CS
run forward forward $F0S $F1S --rstop=1e-8
for p in blowup linear cubic walk; do run plant_$p plant $p; done
run series series 1 0
(cd "$OUT" && sha256sum *.out) > "$OUT/SHA256"
