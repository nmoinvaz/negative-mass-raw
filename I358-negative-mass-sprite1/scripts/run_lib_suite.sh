#!/bin/bash
# the whole existing suite plus the new tests, per build; one log per run, last line "exit N"
export OMP_NUM_THREADS=1
L=$HOME/out358/raw/I358-negative-mass-sprite1
run() { # name dir target-dir rustflags features
  local name=$1 dir=$2 tdir=$3 flags=$4 feats=$5
  ( cd "$dir" && CARGO_TARGET_DIR=$tdir RUSTFLAGS="$flags" nice -n 10 cargo test --release -j 3 --features "$feats" > "$L/lib_suite_$name.log" 2>&1; echo "exit $?" >> "$L/lib_suite_$name.log" )
}
run before_default $HOME/Worktrees/multidouble/main-21936ef $HOME/lib358/t_before "" mutate
run after_default $HOME/lib358/multidouble $HOME/lib358/t_after_default "" mutate
run after_portable $HOME/lib358/multidouble $HOME/lib358/t_after_portable "" portable,mutate
run after_avx2 $HOME/lib358/multidouble $HOME/lib358/t_after_avx2 "-C target-feature=+avx2,+fma" mutate
echo finished > $L/lib_suite_done
