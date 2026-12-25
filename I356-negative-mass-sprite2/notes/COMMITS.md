Two commits, each building on the one before.

1.
implicit: add Branch::Auto between Conserve and Project

Auto takes Conserve's steps and corrects y'' once, as Project does, at a step whose A0 series has a real root within
`reach` planned steps ahead, then forms the series again. Conserve turns the double roots of K-B, R-B and R-D into
avoided crossings; Auto crosses them and costs a Conserve step elsewhere. WalkOut::corrections counts the corrections,
and the mutate controls AutoNoReform and AutoRawQuad are added to ImplicitControl.

(src/implicit.rs, src/control.rs, README.md's implicit section, and the two `AutoNoReform | AutoRawQuad` match arms of
`declared` in tests/implicit.rs)

2.
implicit: plant checks and controls for Branch::Auto

Auto is held to the nine planted branches in f64, dd and qd, to Conserve's bits and steps on branches without a double
root, to its own pinned digests, and to scale invariance of N. A reach of 1e-3 and the lost correction fail the cells
that Conserve records as not met; the rest of the file is unchanged.

(tests/implicit.rs)
