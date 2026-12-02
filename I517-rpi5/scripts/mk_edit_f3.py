"""Control of F3 by editing a track file: a copy of dev/dev_P11.json in which the accepted star 1.04 has Im s raised by 0.2 (a move of 0.2, over 10 times the previous move),
written to dev/dev_P11_edit_f3.json.  `report` on it must fail F3 (NP-scan and NP-fit fail too: the edited root no longer equals its scan's estimate; F1 reads the stored `err` and does not).  `--mutate=no_window` of the runner is inert on P11: no step there exceeds
10 times its predecessor (the largest ratio is 2.3), and a ratio above 10 needs a move above 0.05 only after moves under 0.005, which BAR_JUMP rejects first."""
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
t = json.load(open(f"{R}/dev/dev_P11.json"))
for s in t["stars"]:
    if abs(s["alpha"] - 1.04) < 1e-9:
        s["s"][1] += 0.2
out = f"{R}/dev/dev_P11_edit_f3.json"
assert not os.path.exists(out)
json.dump(t, open(out, "w"), indent=1)
print("wrote", out)
