import sys
sys.argv = ["planted_yinf.py", "check", "--mutate=pi_off", f"--cache={sys.argv[1]}"]
sys.path.insert(0, ".")
import numpy as np
import planted_yinf as py
ri, rr, rb = py.planted_series("inf"), py.planted_series("ref"), py.planted_series("b")
i0 = py.I0()
print("Pis", py.PIS_ALL)
for hi, (ci, cr, cb) in enumerate(zip(ri, rr, rb)):
    for k in range(len(py.PIS_ALL)):
        wi, wr, wb = ci[2][k], cr[2][k], cb[2][k]
        d = np.abs(wi[2] - (wr[2] - wb[2] / i0)) / py.AMP
        m = int(np.argmax(d))
        print(f"h {py.HL[hi]} Pi {py.PIS_ALL[k]}: max {d.max():.3e} at V {wi[1][m]:.3f}; median {np.median(d):.2e}; max over V>=8 {d[wi[1] >= 8].max():.2e}")
