"""Independent reading of #330's table from the raw JSON: exact decimals, no numpy, no floor_split.py."""
import json, os, sys
from decimal import Decimal, getcontext
getcontext().prec = 60
R227, R330 = sys.argv[1], sys.argv[2]
K = {4: 16, 5: 8, 6: 8}
FT = {4: "F", 5: "D5F", 6: "D6F"}
DT = {4: "f64", 5: "f64_D5", 6: "f64_D6"}
mid = lambda p: (lambda b: (Decimal(b["lo"]) + Decimal(b["hi"])) / 2)(json.load(open(p)))
val = lambda p: Decimal(json.load(open(p))["pstar"])
mean = lambda v: sum(v) / len(v)
bad = 0
for D in (4, 5, 6):
    ps = mid(os.path.join(R227, "runs", FT[D], "bisect.json"))
    m = [mid(os.path.join(R227, "runs", DT[D], f"f64_bisect_k{k}.json")) - ps for k in range(K[D])]
    d = [val(os.path.join(R330, "runs", f"dq_D{D}", f"bisect_k{k}.json")) - ps for k in range(K[D])]
    e = [val(os.path.join(R330, "runs", f"qd_D{D}", f"bisect_k{k}.json")) - ps for k in range(K[D])]
    mm, dm, em = mean(m), mean(d), mean(e)
    ratio = abs(dm + em - mm) / abs(mm)
    print(f"D={D} n={K[D]} m {float(mm):+.3e} d {float(dm):+.3e} e {float(em):+.3e} d+e {float(dm+em):+.3e} ratio {float(ratio):.3f} pass {ratio <= Decimal('0.3')}")
