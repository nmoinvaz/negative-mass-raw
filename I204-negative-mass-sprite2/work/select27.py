# the points of #204: from #183's stored records (the main grid only), by the rules written in DESIGN
import json, glob, sys
def grid_main():
    CS = [0.0] + [s*v for v in (1,3,10,30,100,300,1000,3000,1e4,3e4,1e5,3e5,1e6,3e6,1e7,3e7,1e8) for s in (1.0,-1.0)]
    pts = set()
    A = [0.25,0.5,0.75,1.0,1.5,2.0,3.0,4.0,-0.5,-1.0,-2.0]
    B = [0.2,0.15,0.1,0.07,0.05,0.03,0.02,0.01,0.005,0.002,0.001]
    Cc = [5.0,6.0,8.0,12.0,16.0,24.0,32.0,64.0,128.0]
    for f in A:
        for c in CS:
            if abs(c) >= 1e4: pts.add((f, c))
    for f in B:
        for c in CS:
            if abs(c) <= 1e8*abs(f): pts.add((f, c))
    for f in Cc:
        for c in CS: pts.add((f, c))
    return pts
def load(D):
    recs = {}
    for f in sorted(glob.glob(D + "/offgrid_*.jsonl")):
        L = open(f).read().splitlines()
        toks = L[0].split()
        if toks[0] != "scan": continue
        flags = []; i = 1
        while i < len(toks):
            if toks[i] in ("--fi", "--c"): i += 2
            else: flags.append(toks[i]); i += 1
        if " ".join(flags) != "--prec dd --mode conserve": continue
        for l in L[1:]:
            r = json.loads(l); recs[(r["fi"], r["c"][0])] = r
    return recs
def select(D):
    recs = load(D); g = grid_main()
    main = {k: recs[k] for k in g if k in recs}
    floor = {k: r for k, r in main.items() if r["class"] == "FLOOR"}
    for k, r in floor.items():
        p4 = 1e-4 * r["floor"][1][1][0]; p6 = 1e-6 * r["floor"][2][1][0]
        r["ratio"] = p6 / p4
    rising = sorted([k for k, r in floor.items() if r["ratio"] > 1.10])
    small = sorted([k for k, r in main.items() if r["class"] == "SINGULAR" and r["kind"] == "F->0" and r["xstar"] < 1e-4])
    return recs, main, floor, rising, small
if __name__ == "__main__":
    recs, main, floor, rising, small = select(sys.argv[1])
    print(len(g := grid_main()), "grid points;", len(main), "found;", len(floor), "floor;", len(rising), "rising;", len(small), "small")
