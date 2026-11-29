#!/bin/zsh
# Development trees of #382: the base (no mutation) and every declared mutation, two at a time. Not records.
HERE=${0:A:h}
cd $HERE
printf '%s\n' base2:none fate_swap:fate_swap scan_dir:scan_dir grid_off:grid_off bis_flip:bis_flip side_swap:side_swap ps_off:ps_off family_B:family_B ha_swap:ha_swap \
  cls_sign:cls_sign rm_sign:rm_sign rp_sign:rp_sign throat_max:throat_max throat_nodead:throat_nodead xp_scale:xp_scale alive_off:alive_off \
  rm_onesided:rm_onesided rm_order1:rm_order1 cls_gap0:cls_gap0 | xargs -P 2 -I{} zsh -c 'n=${1%%:*}; m=${1##*:}; ./dev_effects.sh $n $m fam >> dev/all_driver.log 2>&1' _ {}
echo ALLDONE >> dev/all_driver.log
