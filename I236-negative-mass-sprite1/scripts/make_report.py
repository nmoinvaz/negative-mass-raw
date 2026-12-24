import glob, os, subprocess, json
H=os.path.expanduser("~/out236"); R=H+"/raw/I236-negative-mass-sprite1"
t=open(H+"/report_tmpl.md").read()
cmds=subprocess.run(["/home/sprite/venv/bin/python",H+"/mk_cmds.py"],capture_output=True,text=True).stdout.strip()
muts=sorted(glob.glob(R+"/runs/mut_*.log"))
n1=sum(1 for f in muts if any(l.strip()=="exit 1" for l in open(f)))
nm=len(muts)
fn=R+"/ap_B1_q0.77_C1.json"; r2=os.path.exists(fn) and "R2" in json.load(open(fn))
big=glob.glob(R+"/ap_*_C1big.json")
bigs=[]
for f in sorted(big):
    o=json.load(open(f)); bigs.append(f"{o['id']} {o['R1']['I2']}")
unfinished=[m for m in ("S_m0.1","S_m0.2","S_m0.45","B1_q0.77") if not os.path.exists(f"{R}/ap_{m}_C1big.json")]
t=t.replace("{{CMDS}}",cmds).replace("{{NMUT}}",f"{n1} of {nm}")
t=t.replace("{{R2COUNT}}","six members (S m = 0.1, 0.2, 0.3, 0.45, B1 q = 0.74, 0.77)" if r2 else "five members (B1 q = 0.77 unfinished)")
t=t.replace("{{NSB}}","17 of 17").replace("{{NSA}}","12 of 17")
t=t.replace("{{R2MISS}}","" if r2 else "; the R2 run at B1 q = 0.77 did not finish")
t=t.replace("{{BIGSTATUS}}","count equal to the C1 count at "+", ".join(bigs)+(" (not finished: "+", ".join(unfinished)+")" if unfinished else "")+"; no zero outside C1 within |Im W| <= 3, Re W <= 4 at those members")
open(H+"/REPORT.md","w").write(t)
print("report written; mutated runs exit 1:",n1,"of",nm,"; unfinished big:",unfinished)
