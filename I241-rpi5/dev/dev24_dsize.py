"""max |delta-hat| (as #217 computed it) and its change under the fixed end, on the offsets #217's runs use (to x = 50)."""
import numpy as np
R = "/tmp/claude-1000/s/843924826223/scratchpad/dev2/raw/delta/"
for c in (-1.5, -1.0):
    for h in (0.02, 0.01):
        n = int(round(50.0 / h)) + 1
        own = np.load(R + f"c{c:g}_h{h:g}_X75_Y0.0002_own.npz")
        ours = np.load(R + f"c{c:g}_h{h:g}_X145_Y0.0002_end300.npz")
        size = max(np.abs(own[k][:, :n]).max() for k in ("dR", "dL"))
        dd = max(np.abs(own[k][:, :n] - ours[k][:, :n]).max() for k in ("dR", "dL"))
        print(f"c = {c:g}, h = {h:g}: max |delta-hat| {size:.3g}, change {dd:.1e}, at A = 1e-3: {1e-3 * dd:.1e}")
