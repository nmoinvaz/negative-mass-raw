# I251-dh170/mac_review: the coordinator's rerun of multisolver#63's locate tests on aarch64

Machine: the coordinator's Mac (aarch64). Issue: https://github.com/nmoinvaz/negative-mass/issues/251. See `notes/warp/locate_signal.md`, Coordinator's review.

- `locate_tests_aarch64.log`: `cargo test --release --test locate` at b4d7e97, 12 pass, fingerprints 0xcc8a555fc5d8543f (on) and 0x8fcffd3b32ed2d42 (legacy).
- `mut_noise_faint_default.log`: default `noise_factor` 2e-3; `bitwise_across_backends` fails, D6 and legacy pass.
