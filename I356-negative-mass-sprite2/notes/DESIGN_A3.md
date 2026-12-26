# Amendment A3 to the design of #356 (written after the default full run, before the run that tests it)

Date: 2026-12-25 20:22 UTC. Question left open by #190 and by rule X: why `Conserve` meets Q-B, K-A, K-C, R-A, R-C although each crosses a double root.
Run 2 and the final default run show the closest approach of `Conserve`'s step starts to a zero of A0 in |A0| / (largest |A0| so far): f64 K-A 0.48,
K-C 0.058, R-A 1.0, R-C 0.080, Q-B 0.023 (dd and qd similar), against 1e-11 for K-B and R-B, which stall. The K-B trace (dev_trace_kb.log) shows the crossing at
x = 1 taken by one step from 0.8 (h 0.2128, distance 0.2), and the stall at x = sqrt 3 after a step that fell short of the crossing (h 0.2224, distance 0.2321).

Hypothesis, to be tested by `auto_open_question_steps` (report only, no gate): under `Conserve`, a crossing is passed when the planned step from a start
before it is at least the distance to it (h / D >= 1); the walk stalls where the planned step is shorter than the distance (h / D < 1), because the next steps
then shrink geometrically. Declared prediction, per lane: for each crossing of Q-B, K-A, K-C, R-A, R-C and the crossing at x = 1 of K-B and R-B, the step that contains it has h / D >= 1,
with D the distance from that step's start; for the crossing at x = sqrt 3 of K-B and R-B the last start before the walk ends has h / D < 1. A deviation is reported.
The status of the claim is **numerical evidence** for these cases, not a proof, and it does not say why the planner's h / D falls on one side.
