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

Layout: `bins_sha256.txt` (the binaries), `builds/` (build logs), `B0/` (the base binary against the stored outputs), `BI/` (new against base),
`stars/<spec>/` (per star, spec = weak, a1.10, a1.15, a1.20, a1.25, a1.30: `star*` the solve, `steps*` the quad-double table and the double-double
table, `reach*` the `starcheck` comparisons, `ddsolve*` the double-double solve, `scipy_y.json` and `scipy_x.json` scipy's D, `crate_d*` the crate's D,
`miss_*` the three bracket mutations, `*_mut_*` the controls, `scipy_t1*.log/json` the supporting BVP tolerances), `stars/verdict.md` (every table of
the section, made by `thinwall.py verdict`), `stars/controls.log` (`thinwall.py control`), `commands.log` (every command of record, its exit code and
seconds, UTC), `dev/` (the development runs). The scripts are in the repository, `phase2/nonradial/taylor_polar/tests/thinwall.py` and
`bitident.py` (branch `wip/i355-thinwall-bracket`); the runs used the versions of that branch as they stood when each ran, the last commits only
added the verdict rows and options named in the amendments of the section.

Amendments (2026-12-24) are appended to `DESIGN.md` below the design text, which is unchanged. Results: the section "Thin-wall stars (#355)" of
`phase2/nonradial/taylor_polar.md`, and the comments on the issue.
