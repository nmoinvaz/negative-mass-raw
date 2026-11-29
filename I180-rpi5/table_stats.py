"""Statistics of logs/eta_table.csv quoted in the note (run from this folder: python3 table_stats.py > logs/table_stats.txt)."""
import csv, math

rows = [(float(r["F_inf"]), float(r["C"]), int(r["eta_R"]), r["recheck_1.5_2"]) for r in csv.DictReader(open("logs/eta_table.csv"))]
print(f"pairs {len(rows)}, all rechecked at 1.5 eta_R and 2 eta_R: {all(r[3] == 'True' for r in rows)}")
print(f"min eta_R {min(r[2] for r in rows)}, max eta_R {max(r[2] for r in rows)} at {max(rows, key=lambda r: r[2])[:2]}")
c0 = [(f, n, math.ceil(math.sqrt(1000 * (1 + f * f)))) for f, C, n, _ in rows if C == 0]
print(f"C = 0: eta_R equals ceil(sqrt(1000 (1 + F^2))) for {sum(1 for _, n, fl in c0 if n == fl)} of {len(c0)} values of F; others {[x for x in c0 if x[1] != x[2]]}")
big = [(f, C, n, n / (4 * math.sqrt(abs(C) / f))) for f, C, n, _ in rows if f <= 1 and abs(C) >= 3000]
print(f"F <= 1, |C| >= 3000: {len(big)} pairs, eta_R / (4 sqrt(|C|/F)) in [{min(b[3] for b in big):.3f}, {max(b[3] for b in big):.3f}]")
F167 = (0.25, 0.5, 0.75, 1, 1.5, 2, 3, 4)
sub = [r for r in rows if r[0] in F167 and abs(r[1]) <= 3000]
print(f"#167's F values, |C| <= 3000: {len(sub)} pairs, eta_R <= 200 for {sum(1 for r in sub if r[2] <= 200)}, max {max(sub, key=lambda r: r[2])[:3]}")
over = sorted({(r[0], r[1]) for r in sub if r[2] > 200})
print(f"  pairs above 200 at C = +-3000 only for F in {sorted({f for f, C in over if abs(C) == 3000})}; at |C| < 3000: {[(f, C) for f, C in over if abs(C) < 3000]}")
