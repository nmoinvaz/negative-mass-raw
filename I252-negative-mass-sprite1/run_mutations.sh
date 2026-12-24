#!/bin/bash
# each mutation once on the test it must fail (exit non-zero); the unmutated tests exit 0
cd ~/lib252/multisolver
B=$(ls -t target/release/deps/locate_rounding-* | grep -v '\.d$' | head -1)
while read -r m t; do
  LOCATE_ROUNDING_MUTATE=$m OMP_NUM_THREADS=1 nice -n 10 $B $t --exact >/tmp/mut_$m_$t.out 2>&1; rc=$?
  why=$(grep -m1 -E "panicked|unknown LOCATE" /tmp/mut_$m_$t.out | cut -c1-60)
  echo "mutate=$m test=$t exit=$rc  [$(grep -c 'unknown LOCATE_ROUNDING_MUTATE' /tmp/mut_$m_$t.out) unknown-name panics]"
done <<'LIST'
shift-s p1_noise_free_weak_series_are_right
shift-s p2_series_match_the_closed_form
shift-s a3_planted_cells_obey_the_rule
flip-sign p1_noise_free_weak_series_are_right
flip-sign p2_series_match_the_closed_form
flip-sign a3_planted_cells_obey_the_rule
shrink-bar a3_planted_cells_obey_the_rule
loose-bar a2_null_series_are_unresolved
xi-scaled p3_generator_is_standard_normal
drop-noise p4_noise_reaches_the_series
rate-loose p5_rate_rule_on_planted_pairs
LIST
for t in p1_noise_free_weak_series_are_right p2_series_match_the_closed_form p3_generator_is_standard_normal p4_noise_reaches_the_series p5_rate_rule_on_planted_pairs a3_planted_cells_obey_the_rule a2_null_series_are_unresolved controls_fire; do
  OMP_NUM_THREADS=1 nice -n 10 $B $t --exact >/dev/null 2>&1; echo "unmutated test=$t exit=$?"
done
