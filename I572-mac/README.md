# I572-mac: Lean build, axiom and mutation logs for #105's barrier lemma

Machine: the coordinator's Mac (Lean v4.34.1, Mathlib v4.34.1). Issue: https://github.com/nmoinvaz/negative-mass/issues/572

- `mutate_all.txt`: the task's full run of `lean/scripts/mutate.py` (3 baselines compile, 22 mutations fail, RESULT PASS).
- `axioms.txt`: `lake env lean scripts/Axioms.lean` after the merge (538da10).
- `mutate_w-neg_coordinator.txt`: the coordinator's rerun of the W < 0 control.
