import sys
sys.path.insert(0, ".")
import proto_table as P
for lane, xas in [("f64", [5 - 1e-12]), ("dd", [5 - 1e-12, 5 - 1e-14, 5 - 3e-14, 5 - 1e-9]), ("qd", [5 - 1e-9, 5 - 1e-14, 5 - 3e-14, 5 - 1e-12])]:
    for xa in xas:
        c = P.Case("G", [P.F_POLE5], xa, 10)
        t = P.build(c, lane, max_steps=5000)
        print(f"{lane} from {xa!r} (5 - xa = {5 - xa:.4e}): {t.error} after {len(t.start)} steps", flush=True)
