# Functions for run_lanes.sh (sourced; I382_HERE is the raw folder).
export NUMBA_NUM_THREADS=1
I382_PY=~/Source/negative-mass/.venv/bin/python
I382_DRV=~/Source/negative-mass-i382/notes/wormhole_evolution/settled_mass_prompt_fate.py
lane() { nice -n 10 $I382_PY $I382_DRV lane --raw=$I382_HERE --B=$1 --h=$2 --kinds=$3 > $I382_HERE/logs/lane_B$1_h$2_$3.txt 2>&1; echo "lane B $1 h $2 kinds $3 exit $?" >> $I382_HERE/logs/lanes_exit.txt; }
bis() { nice -n 10 $I382_PY $I382_DRV bisect --raw=$I382_HERE --B=$1 --h=$2 --dir=$3 > $I382_HERE/logs/bisect_B$1_h$2_$3.txt 2>&1; echo "bisect B $1 h $2 dir $3 exit $?" >> $I382_HERE/logs/lanes_exit.txt; }
bise() { nice -n 10 $I382_PY $I382_DRV bisect --raw=$I382_HERE --B=$1 --h=$2 --dir=dn --edge=et > $I382_HERE/logs/bisect_edge_B$1_h$2_dn.txt 2>&1; echo "bisect edge B $1 h $2 dir dn exit $?" >> $I382_HERE/logs/edge_exit.txt; }
