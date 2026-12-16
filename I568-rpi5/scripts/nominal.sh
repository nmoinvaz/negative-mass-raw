#!/bin/bash
# nominal.sh PHASE   (PHASE = before | after): the declared nominal check of every script this task touches, run once, stdout in nominal/PHASE/<name>.out,
# exit status in <name>.rc.  Sequential, nice 10, one thread.  The `after` phase also runs the same list; compare_nominal.py diffs the two.
phase=$1
. "$(dirname "$0")/env568.sh"
out=$R568/nominal/$phase
mkdir -p "$out"
cd "$NR" || exit 2
run() { name=$1; shift; echo "$(date -Is) start $name" >> "$out/nominal.log"; nice -n 10 "$@" > "$out/$name.out" 2>&1; echo $? > "$out/$name.rc"; echo "$(date -Is) end $name rc=$(cat "$out/$name.rc")" >> "$out/nominal.log"; }
run upper552_selftest    $PY -u compact_polar_upper552.py selftest
run upper552_synth       $PY -u compact_polar_upper552.py synth --out="$out/upper552_synth.json"
run chain559_synth       $PY -u chain559.py synth --out="$out/chain559_synth.json"
run thresh565_synth      $PY -u thresh565.py synth --out="$out/thresh565_synth.json"
run touch551cls_synth    $PY -u compact_polar_touch551_cls.py synth --out="$out/touch551cls_synth.json"
run gzero558_synth       $PY -u gzero558_cls.py synth --out="$out/gzero558_synth.json"
run box_dump             $PY -u mut568_nominal_box.py --only-old=1
run E_c03_1.1281         $PY -u chain559_energy.py --key=c03_1.1281 --out="$out/E_c03_1.1281"
for m in swapab c2 noH0p noi csign drop_H0F Ecut3 noBW; do
  run E_c03_1.1281_$m    $PY -u chain559_energy.py --key=c03_1.1281 --mutate=$m --out="$out/E_c03_1.1281__m_$m"
done
unset I556_RAW
run E_real_130l3n1       $PY -u energy557_real.py --id=130l3n1 --out="$out/E_real_130l3n1"
run E_real_130l2n1       $PY -u energy557_real.py --id=130l2n1 --out="$out/E_real_130l2n1"
run E_real_130l2n1_drop  $PY -u energy557_real.py --id=130l2n1 --mutate=drop_H0F --out="$out/E_real_130l2n1__m_drop_H0F"
run E_real_130l3n1_noBW  $PY -u energy557_real.py --id=130l3n1 --mutate=noBW --out="$out/E_real_130l3n1__m_noBW"
run E_real_130l3n1_Ecut3 $PY -u energy557_real.py --id=130l3n1 --mutate=Ecut3 --out="$out/E_real_130l3n1__m_Ecut3"
