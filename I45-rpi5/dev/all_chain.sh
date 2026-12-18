#!/bin/bash
D=/tmp/claude-1000/s/171777348423/scratchpad/dev
PY=/home/nathan/Source/negative-mass-venv314/bin/python
cd /home/nathan/Source/negative-mass-i45/notes/ghost_admixture
nice -n 10 env OMP_NUM_THREADS=1 $PY $D/equiv.py > $D/equiv_dx1e-3.log 2>&1
echo "equiv.py exit $?" >> $D/equiv_dx1e-3.log
$D/mut_chain.sh diag $D/mut/diag.log none psi_input tpp_sign ghostsign_ham
$D/mut_chain.sh cld $D/mut/cld.log none lapse_coeff ham_coeff
$D/mut_chain.sh constraint $D/mut/constraint.log none ghostsign_ham ghostsign_slice
$D/mut_chain.sh fits $D/mut/fits.log none period window gamma_plant
echo ALL DONE > $D/mut/all_done
