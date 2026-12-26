Two commits, the second building on the first.

```
plane: add the start plane and the matching determinant

Add det and inverse over the plane's scalar with partial pivoting on mag and a reported zero pivot, the scaled Newton iteration for the matrix sign function, stable_plane and stable_plane_framed for the decaying or growing start plane of a frozen matrix, and det_join for det[Q_1 | Q_2 | ...] of planes' orthonormal bases. The iteration is the determinant-scaled one with a stop at 10 sqrt(eps) plus one step, chosen on a planted case near the imaginary axis, and it reports a matrix whose eigenvalue has no side the lane can tell.
```

```
plane: test the start plane against planted cases

Check det, inverse, the sign iteration, the start planes and det_join on integer and mpmath-referenced cases in f64, double-double and quad-double, real and complex, with the sign of the matching determinant along a parameter (an arbitrary start plane flips it where the start plane from a fixed frame does not). Each check has a control behind the mutate feature or a wrong input, and a harness compares twelve candidate iterations on the near-axis case.
```
