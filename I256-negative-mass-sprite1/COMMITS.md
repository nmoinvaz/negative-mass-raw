# Suggested commits for `feat/jet-limit` (multishoot)

Two commits. The first builds and passes on its own (`src/plane.rs`, `src/control.rs`, `tests/plane.rs`); the second adds
`TableJets::limit` and the PH tests (`src/table.rs`, `tests/table.rs`, `README.md`).

```
plane: cap a step at the jet source's limit

JetSource::limit(x0, dir) gives the longest step its jets serve, infinity by default. Plane::advance cuts the
planner's step to it before the end-of-path rule and moves a rounded endpoint in until the step is within it, so a
source that does not override the method keeps its bits. The control NoLimit ignores it.
```

```
table: give TableJets the room left in the width as its limit

A plane step from inside a table step can now reach at most the width at which the stored series converged, whatever
the fraction. The limit is the width less the distance from the step's start, and at least the distance to the
table step's edge, so that it stays positive at a fraction of 1. PH runs at fractions 0.3 to 1.0 with no step past
the width, and FractionOne is run through the uncapped plane.
```
