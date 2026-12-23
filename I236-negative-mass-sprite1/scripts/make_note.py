import subprocess, os, re, json
H=os.path.expanduser("~/out236"); N=os.path.expanduser("~/w236/notes/black_universe/bounce_complex.md")
def gen(w): return subprocess.run(["/home/sprite/venv/bin/python",H+"/mk_tables.py",w],capture_output=True,text=True).stdout.strip()
t=open(H+"/note_results.md").read()
t=t.replace("{{MUT}}",gen("mut")).replace("{{AP}}",gen("ap")).replace("{{FD}}",gen("fd")).replace("{{BIG}}",gen("big"))
fn=H+"/raw/I236-negative-mass-sprite1/ap_B1_q0.77_C1.json"; r2=os.path.exists(fn) and "R2" in json.load(open(fn))
t=t.replace("{{R2NOTE}}",", 0.77" if r2 else "; the R2 run at B1 q = 0.77 did not finish")
base=open(N).read()
cut=base.find("\n## 2. Results")
if cut>=0: base=base[:cut]
open(N,"w").write(base.rstrip()+"\n"+t)
print("note written", len(t))
