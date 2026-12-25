# I358-negative-mass-sprite1: logs of the cargo and crate runs for the scalar series in multidouble

Machine: sprite1 (Fly sprite, x86_64 Linux, 8 cores, 8 GB; runs capped at 4 processes, nice 10).
Issue: https://github.com/nmoinvaz/negative-mass/issues/358

Each log is named for its command; its last line is `exit <code>`.

## Added by the coordinator

- `notes/`: the sprite's design (`DESIGN.md`, saved before `src/ser.rs` existed), its amendment, `NOTE.md`, `REPORT.md`,
  the draft PR body and commit plan, the library diff, the crates' adapter diff (`crates_adapter.diff`, for #359) and the
  comparisons of the crates' logs.
- `mac_review/`: the Mac (aarch64) run of `gates.sh`. `tests/scalar_series` passes on the default and `portable,mutate`
  builds, and its pinned digests equal x86_64's. fmt, the libm scan and doc pass. Clippy 1.100 flags 8
  `needless_range_loop` in the new test (`clippy_mutate.log`); after an `allow` at the top of the file, as the repository's
  other test files have, both clippy runs pass (`clippy_*_2.log`). `clippy_f128.log` needs nightly and is not a check.
- The change went in as nmoinvaz/multidouble#325 (head 27e2284). Before it was committed, a mention of this project's
  issue number was removed from one comment in the test file.
