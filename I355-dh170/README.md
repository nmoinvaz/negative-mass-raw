# I355-dh170: thin-wall stars in the polar crate: the central-amplitude bracket, the quad-double star lane, and the crate against scipy

Machine: dh170-fedora (Intel Core i7-7700, 8 cores, Linux 7.2.11, Fedora 45; shared with choptuik-large-d and other projects), runner negative-mass-dh170-i355-me2.
Issue: https://github.com/nmoinvaz/negative-mass/issues/355
Code: worktree `~/Source/negative-mass-i355`, branch `wip/i355-thinwall-bracket` (from origin/main 3a6fc452), crate `phase2/nonradial/taylor_polar`,
code commit f8e6e8b8. Design: `DESIGN.md` here, the same text as the "Design" part of the section "Thin-wall stars (#355)" in
`phase2/nonradial/taylor_polar.md`. Toolchain: rustc 1.100.0 (0ef1bc386 2026-11-09), cargo 1.100.0 (3acc79c0c 2026-11-05), every build
`cargo build --release --locked -j 2`. Python `~/Source/negative-mass-venv314/bin/python` (3.14.10, scipy 1.18.1, numpy 2.5.4).

This file and `DESIGN.md` are written before the runs of record. `dev/` holds the development runs that the design's expected effects come from
(`window_v0_old_class.py`, `class2.py`, `traj.py` and their logs: the shot's class along phi_c at alpha_0 = 1.30 and 1.10). Nothing in the design is
changed after the data of the runs of record are seen; an amendment would be appended to `DESIGN.md` and to the section, dated, with the reason.

Layout (filled as the runs finish): `bins_sha256.txt` (the binaries), `B0/` (the base binary against the stored outputs), `BI/` (new against base),
`stars/` (the five stars: `star` records, `starsteps`, `starcheck`), `D/` (the crate's and scipy's D, eta and tau), `controls/` (mutations),
`commands.log` (every command of record and its exit code, UTC), `tests/` (copies of the scripts of record).
