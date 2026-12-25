# assembles notes/warp/conical_offgrid_i204_output.txt from the stage logs of the run of record
import os, sys
R = os.path.expanduser("~/out204/raw/I204-negative-mass-sprite2")
OUT = os.path.expanduser("~/w204/notes/warp/conical_offgrid_i204_output.txt")
stages = [("a", "checks: inputs, repro183, plant_9, flat_test, lanes, next_lane, halving, map1pct, xlane"),
          ("b", "acceptance table of S23 and S4 and the ladder (notes_a)"),
          ("c", "acceptance table of S188 (notes_b)"),
          ("d", "extensions: undecided points to 1e-30, the scan over c, the map at 1e-10 and 1e-11 (notes_c)"),
          ("e", "the ladder on the further points of S188 (notes_d)"),
          ("f", "the undecided floor points to 1e-30 with the ladder (notes_f)"),
          ("g", "double-double against quad-double at the map points and along a scan (notes_g)"),
          ("h", "the gating checks inputs, repro183, plant_9, flat_test, xlane, map1pct rerun with the final binary (comments and one clamp changed after the run of record; sha256 below)")]
out = ["# #204: walks below eta = 1e-6. Stdout of the run of record, stage by stage (raw I204-negative-mass-sprite2).",
       "# Command of each stage, from ~/w204: python notes/warp/conical_offgrid.py --below --nobuild --no-controls --only=<checks> --dump=<raw>/dump_<stage>",
       "# sympy 1.14.0, mpmath 1.3.0, numpy 2.5.4, scipy 1.18.1, Rust 1.99.1, multishoot 5.0.0, multisolver 0.3.0, multidouble 6.1.0 (the crate's Cargo.lock)",
       "# offgrid binary sha256 of the run of record " + open(R + "/sys/binary_sha256_prefix.txt").read().strip() + "..., of the final source " + open(R + "/sys/binary_sha256_prefix_final.txt").read().strip() + "...", ""]
for st, what in stages:
    rc = open(f"{R}/run_{st}.rc").read().strip()
    tm = open(f"{R}/run_{st}.time").read().strip()
    out.append(f"## stage {st}: {what}; exit {rc}; {tm}")
    out.append(open(f"{R}/run_{st}.log").read().rstrip("\n"))
    out.append("")
out.append("## controls (each runs every check on the ctl grid; the harness compares the failed checks with the declared ones)")
for tag in ("p1", "p2", "p3"):
    rc = open(f"{R}/ctl_{tag}.rc").read().strip()
    tm = open(f"{R}/ctl_{tag}.time").read().strip()
    out.append(f"## controls {tag}; exit {rc}; {tm}")
    out.append(open(f"{R}/ctl_{tag}.log").read().rstrip("\n"))
    out.append("")
open(OUT, "w").write("\n".join(out) + "\n")
print("wrote", OUT, len(out))
