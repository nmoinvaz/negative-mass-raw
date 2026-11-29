# I346-mac-review: the coordinator's rerun of #346

Machine: the coordinator's Mac. Issue: https://github.com/nmoinvaz/negative-mass/issues/346. Runs read: `I346-rpi5` (f0f3e433).

- `rerun.txt`: `conical_classes.py` (wip/i346-conical-classes fdc41e6), 7 of 7 checks and 10 of 10 controls on target, exit 0. Against rpi5's
  output every physics number is equal; only rounding-level agreements (walk_sigma against walk_t, 1e-13), the far blow-up times of the
  bisection ends (beyond T = 1e19) and the timings differ.
