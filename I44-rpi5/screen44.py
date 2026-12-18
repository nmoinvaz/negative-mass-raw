#!/usr/bin/env python3
"""Keyword screen of the stored citer lists (title + abstract). Usage: python3 screen44.py [--open] [--mutate=drop]
Lists: this folder's inspire/Q14..Q24 and #27's citers_ts13/ggsa/ggsb (read only, ../I27-negative-mass-sprite3/inspire).
Prints one summary line per list and, with --open, the flagged records (the ones to open). Standard library only."""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
I27 = os.path.join(HERE, "..", "I27-negative-mass-sprite3", "inspire")
LISTS = [("GCD99", ["Q14.json"]), ("BHKVO02", ["Q15.json"]), ("SO05", ["Q16.json"]), ("BPBKH05", ["Q17.json"]),
         ("RW18", ["Q18.json"]), ("AGH11", ["Q19.json"]), ("LRR07", ["Q20.json", "Q20_p2.json"]), ("GHMG25", ["Q21.json"]),
         ("BCG97", ["Q22.json"]), ("CCB96", ["Q23.json"]), ("SN26", ["Q24.json"]), ("SL05", ["Q71.json"]), ("K05", ["Q73.json"]),
         ("TS13", [I27 + "/citers_ts13.json"]), ("GGS09a", [I27 + "/citers_ggsa_p1.json", I27 + "/citers_ggsa_p2.json"]),
         ("GGS09b", [I27 + "/citers_ggsb_p1.json"])]
TYPE1 = re.compile(r"\b[Tt]ype[- ]?I\b(?!I)")
TYPE2 = re.compile(r"\b[Tt]ype[- ]?II\b")
SOL = re.compile(r"soliton|boson star|oscillaton|Proca star|Q-ball|mass gap|lifetime|static solution|unstable mode|bound state|stable solution", re.I)
WORM = re.compile(r"wormhole|throat|ghost|phantom", re.I)
CRIT = re.compile(r"critical (collapse|phenomena|behavio|solution|exponent|gravitational|scaling|point)|Choptuik|threshold|mass scaling", re.I)
DIM = re.compile(r"higher[- ]dimension|\bD ?= ?\d|\bd ?= ?\d|D-dimension|\bD dimensions|arbitrary dimension|any dimension|"
                 r"(four|five|six|seven|eight|nine|ten|\d+) dimensions|\b[dDn]-dimension|dimension[- ]dependen|dependence on the dimension|"
                 r"spacetime dimension|space-time dimension|large[- ]D|\b[4-9]\+1\b|\b[1-9]D\b|extra dimension|general dimension|dimensional dependence", re.I)

def recs(files):
    seen = {}
    for f in files:
        p = f if os.path.isabs(f) else os.path.join(HERE, "inspire", f)
        for h in json.load(open(p))["hits"]["hits"]:
            seen[h["id"]] = h["metadata"]
    return seen

def text(m):
    t = m["titles"][0]["title"]
    a = (m.get("abstracts") or [{}])[0].get("value", "")
    return t + " . " + a

def main():
    argv = sys.argv[1:]
    mutate = [a.split("=", 1)[1] for a in argv if a.startswith("--mutate=")]
    flagged = {}
    for key, files in LISTS:
        rs = recs(files)
        c = dict(n=len(rs), t1=0, t1d=0, t1t2=0, wc=0, scd=0)
        for rid, m in rs.items():
            s = text(m)
            if "drop" in mutate:
                s = TYPE1.sub("", s)  # mutation: the type I keyword is never seen
            t1, t2, sol, wo, cr, di = (bool(x.search(s)) for x in (TYPE1, TYPE2, SOL, WORM, CRIT, DIM))
            c["t1"] += t1
            c["t1d"] += t1 and di
            c["t1t2"] += t1 and t2
            c["wc"] += wo and cr
            c["scd"] += sol and cr and di
            why = []
            if t1 and di: why.append("typeI+dim")
            if t1 and t2: why.append("typeI+typeII")
            if wo and cr: why.append("wormhole/ghost+critical")
            if sol and cr and di: why.append("soliton/gap+critical+dim")
            if why:
                ax = [e["value"] for e in m.get("arxiv_eprints", [])]
                flagged.setdefault(rid, [ax[0] if ax else "recid " + rid, m["titles"][0]["title"], set(), set()])
                flagged[rid][2].add(key); flagged[rid][3].update(why)
        print("%s (recid list): %d records; typeI: %d; typeI and dim: %d; typeI and typeII: %d; wormhole/ghost and critical: %d; "
              "soliton/gap and critical and dim: %d" % (key, c["n"], c["t1"], c["t1d"], c["t1t2"], c["wc"], c["scd"]))
    print("flagged records (distinct): %d" % len(flagged))
    if "--open" in argv:
        for rid, (ax, t, ks, why) in sorted(flagged.items(), key=lambda kv: kv[1][0]):
            print("%s\t%s\t%s\t%s\t%s" % (rid, ax, "+".join(sorted(ks)), ",".join(sorted(why)), t[:110]))

main()
