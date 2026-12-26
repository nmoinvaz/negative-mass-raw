# Coordinator's gates for #357 on the Mac (aarch64, rustc 1.100.1)

Branch `feat/start-plane` of multishoot at e400ab3 (the sprite's diff applied on 13.0.0, c504cd5), PR nmoinvaz/multishoot#143.
`rc.txt` holds the exit codes: fmt, clippy with `mutate`, `portable,mutate` and no features, doc with `-D warnings`, the plane
tests with `mutate` (`plane_tests_summary.txt`, digest lines included), and the full `cargo test --release` (549 passed).
The 12 DIGEST lines equal those of the sprite's `final_default_mutate.log` (x86_64).
