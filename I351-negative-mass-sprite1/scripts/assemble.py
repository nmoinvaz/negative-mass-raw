import os, re, glob, subprocess
D = os.path.expanduser("~/out351/raw/I351-negative-mass-sprite1")
OUT = os.path.expanduser("~/w351/notes/wormhole_evolution/pulse_response_d6_output.txt")
def body(p, drop_iter=False):
    L = open(p).read().rstrip("\n").split("\n")
    if drop_iter:
        L = [l for l in L if not re.match(r"\s+match \w+ iter \d+:", l)]
    return L
out = []
out.append("pulse_response_d6.py output of record. Each block is one command, run from notes/wormhole_evolution with PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 nice -n 10 ~/venv/bin/python, --cache=<raw>/cache (the cache of D = 5 is <raw>/cache_D5).")
out.append("The slice data in the caches come from 'match' (--D=6 and 5, --h=0.01, then --h=0.005 with --corr0 = the corrections of h = 0.01); the logs are in the raw folder logs/match_*.log (the iterations of each are dropped here).")
out.append("Raw folder: negative-mass-raw I351-negative-mass-sprite1 (logs/ has every log below with its exit code, logs/mut/ the mutations, dev/ the development pass).")
out.append("Stages `late` and `h3` were added to the driver after the runs of record (print only, not gated); the other stages are unchanged since the design was saved.")
def block(cmd, path, drop=False):
    out.append("")
    out.append("################ " + cmd)
    out.extend(body(path, drop))
for D_, h, extra in ((6, "0.01", ""), (6, "0.005", " --corr0=<raw>/cache/corr_D6_h0.01.npz"), (5, "0.01", ""), (5, "0.005", " --corr0=<raw>/cache_D5/corr_D5_h0.01.npz"), (6, "0.0025", " --corr0=<raw>/cache/corr_D6_h0.005.npz (post hoc, for h3)")):
    p = f"{D}/logs/match_D{D_}_h{h}.log"
    if os.path.exists(p):
        block(f"python3 pulse_response_d6.py match --D={D_} --h={h} --cache=<raw>/cache{'_D5' if D_ == 5 else ''}{extra}", p, True)
block("python3 pulse_response_d6.py sym", f"{D}/logs/sym.log")
block("python3 pulse_response_d6.py planted --cache=<raw>/cache", f"{D}/logs/planted.log")
block("python3 pulse_response_d6.py nonlin --cache=<raw>/cache", f"{D}/logs/nonlin.log")
block("python3 pulse_response_d6.py control5 --cache=<raw>/cache_D5 --match5=<I289 raw>/cache", f"{D}/logs/control5.log")
block("python3 pulse_response_d6.py record --cache=<raw>/cache", f"{D}/logs/record.log")
for st in ("late", "h3"):
    p = f"{D}/logs/{st}.log"
    if os.path.exists(p):
        block(f"python3 pulse_response_d6.py {st} --cache=<raw>/cache", p)
out.append("")
out.append("################ rerun of sym, planted, nonlin, control5, record with the final file (logs/final_rerun/): same verdicts; lines equal the runs of record except A_lin* in record (0.79636 against 0.79650) and PL-tuned6's 9.56e-7 (9.51e-7)")
for st in ("sym","planted","nonlin","control5","record"):
    L = open(f"{D}/logs/final_rerun/{st}.log").read().rstrip("\n").split("\n")
    out.append(f"{st}: " + " | ".join(l for l in L if "checks," in l or l.startswith("exit")))
out.append("")
out.append("################ mutations (each: the checks that fail; logs/mut/<stage>_<mutation>.log; exit codes as in the logs)")
for p in sorted(glob.glob(f"{D}/logs/mut/*_*.log")):
    n = os.path.basename(p)[:-4]
    if n.startswith("match_"):
        continue
    L = open(p).read().split("\n")
    fails = [re.match(r"FAIL\s+(\S+?):", l).group(1) for l in L if l.startswith("FAIL")]
    ex = [l for l in L if l.startswith("exit")]
    out.append(f"{n}: {ex[-1] if ex else 'no exit line'}; fail: {' '.join(fails) if fails else '(none)'}")
open(OUT, "w").write("\n".join(out) + "\n")
print(OUT, len(out), "lines")
