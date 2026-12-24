import json, glob, os, re, sys
R=os.path.expanduser("~/out236/raw/I236-negative-mass-sprite1")
def load(p): return json.load(open(p))
which=sys.argv[1]
if which=="ap":
    rows={}
    for fn in glob.glob(R+"/ap_*.json"):
        o=load(fn); rows[(o["id"],o["region"])]=o
    sp={}
    for fn in glob.glob(R+"/spec_*.json"):
        o=load(fn); sp[(o["id"],o["region"])]=o
    def key(k): return (k[1], k[0][0], float(k[0].split("_")[1][1:]))
    print("| member | region | x_h | AP R1, level 1 / 2 (raw winding) | AP R2 | real roots in the region (R1 scan) | zeros off the real axis | spectral S-A / S-B (see text) |")
    print("|---|---|---|---|---|---|---|---|")
    for k in sorted(rows,key=key):
        o=rows[k]; r1=o["R1"]; r2=o.get("R2"); s=sp.get(k)
        real="-" if "real_roots" not in o else (", ".join("%.6f"%w for w in o["real_roots"]) or "none")
        off="-" if "complex_zeros" not in o else str(o["complex_zeros"])
        if s is None: sc="-"
        else:
            vals=[]
            for w in ("S-A","S-B"):
                if s[w]["form"]=="Y" and k[1]!="C0":
                    below=sum(1 for x in o.get("real_roots",[]) if x<0.1)
                    vals.append(sum(1 for x in s[w]["W"] if x[0]>=0.1)+below)
                else: vals.append(s[w]["count"])
            sc="%d / %d"%tuple(vals)
        xh=o["x_h"]; xh="none" if xh is None else "%.4g"%xh
        print(f"| {k[0]} | {k[1]} | {xh} | {r1['I1']} / {r1['I2']} ({r1['N2']:.4f}) | {'-' if r2 is None else '%d (%.4f)'%(r2['I2'],r2['N2'])} | {real} | {off} | {sc} |")
if which=="mut":
    print("| job | command | exit | criteria that failed |")
    print("|---|---|---|---|")
    for fn in sorted(glob.glob(R+"/runs/mut_*.log")):
        t=open(fn).read().splitlines()
        ex=[l for l in t if l.startswith("exit")]
        cmd=t[0].split("bounce_complex.py ",1)[1] if t and "bounce_complex.py" in t[0] else ""
        fails=[]
        for l in t:
            if l.startswith("FAIL"):
                m=re.match(r"FAIL\s+(.*?):",l); 
                if m and m.group(1) not in fails: fails.append(m.group(1))
        print(f"| {os.path.basename(fn)[:-4]} | `{cmd}` | {ex[-1][5:] if ex else 'running'} | {'; '.join(fails[:4]) or '-'} |")
if which=="fd":
    print("| member | x_h | reference W (shooting R2) | FD, unextrapolated n1 / n2 / n3 | Richardson (n1, n2) | Richardson (n2, n3) | relative difference (n2, n3) | note |")
    print("|---|---|---|---|---|---|---|---|")
    for mid in ["B3_q0.03","B3_q0.06","B3_q0.09","S_m0.6","B2_q0.1"]:
        o=load(f"{R}/fd_{mid}.json")
        print(f"| {mid} | {o['x_h']:.5g} | {o['ref']:.10g} | {' / '.join('%.8g'%w for w in o['W_unextrap'])} | {o['W_rich'][0]:.9g} | {o['W_rich'][1]:.9g} | {o['rel_rich'][1]:+.1e} | {'counted' if o['counted'] else 'horizon at rho_h = 0, not counted'} |")
if which=="big":
    out=[]
    for fn in sorted(glob.glob(R+"/ap_*_C1big.json")):
        o=load(fn); r=o["R1"]
        out.append(f"{o['id']}: {r['I1']} / {r['I2']} (raw {r['N2']:.3f}, {r['nodes2']} nodes)")
    print("; ".join(out) if out else "not run")
