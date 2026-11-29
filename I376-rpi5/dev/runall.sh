#!/bin/bash
SP=/tmp/claude-1000/-home-nathan-Source-negative-mass-i376/b641b86a-93ff-47c5-b9ec-5bf5807c205b/scratchpad/dev
printf '%s\n' ric-gamma jets-urr frob-rho dir-norm typed-n plant-pass plant-fail pair-vieta norm2 jets-a2 jets-a3 jets-a6 tgt-sign deta-prec | xargs -P2 -n1 $SP/runmut.sh
echo done > $SP/mut/ALL
