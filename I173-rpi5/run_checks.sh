#!/bin/bash
# Run check_quotes.py clean (must exit 0) and with each mutation (each must exit 1). Logs beside this script.
cd "$(dirname "$0")" || exit 2
python3 -I check_quotes.py > check_quotes.log 2>&1
clean=$?
echo "clean exit $clean (want 0)" | tee run_checks.log
bad=0
[ "$clean" -eq 0 ] || bad=1
for m in alter comment sec num words pages pdfnum pdf lacks control sha unlisted external; do
  python3 -I check_quotes.py --mutate=$m > check_quotes_mutate_$m.log 2>&1
  rc=$?
  echo "mutate=$m exit $rc (want 1); first failure: $(grep -m1 '^FAIL' check_quotes_mutate_$m.log | cut -c1-110)" | tee -a run_checks.log
  [ "$rc" -eq 1 ] || bad=1
done
python3 -I nu_map.py > nu_map.log 2>&1
rc=$?
echo "nu_map clean exit $rc (want 0)" | tee -a run_checks.log
[ "$rc" -eq 0 ] || bad=1
for m in mass time inverse; do
  python3 -I nu_map.py --mutate=$m > nu_map_mutate_$m.log 2>&1
  rc=$?
  echo "nu_map mutate=$m exit $rc (want 1); first failure: $(grep -m1 '^FAIL' nu_map_mutate_$m.log | cut -c1-110)" | tee -a run_checks.log
  [ "$rc" -eq 1 ] || bad=1
done
echo "overall $([ $bad -eq 0 ] && echo OK || echo BAD)" | tee -a run_checks.log
exit $bad
