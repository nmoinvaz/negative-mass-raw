import re, subprocess
R = "/home/sprite/out312/raw/I312-negative-mass-sprite2/runs/"
t = open("/home/sprite/out312/tools/report_template.md").read()
codes = [l.strip() for l in open(R + "codes.txt") if l.strip() != "done"] + [l.strip() for l in open(R + "codes_extra.txt")]
mut = subprocess.run(["/home/sprite/venv/bin/python", "/home/sprite/w312/notes/black_universe/first_law_lit.py", "mutations", R], capture_output=True, text=True)
rows = ["| command (from `notes/black_universe`, `~/venv/bin/python`, `nice -n 10`, `OMP_NUM_THREADS=1`, `PYTHONDONTWRITEBYTECODE=1`) | exit | result |", "|---|---|---|"]
def last(log):
    return [l for l in open(R + log).read().strip().split("\n") if re.match(r"\d+ of \d+ checks pass", l)][-1]
rows.append(f"| `first_law_lit.py derive` | 0 | {last('derive.log')} |")
rows.append(f"| `first_law_lit.py planted` | 0 | {last('planted.log')} |")
rows.append(f"| `first_law_lit.py derive --only=S0,S1,S2,S3,S4,S5 --eps=1` | 0 | {last('derive_eps1.log')} |")
rows.append(f"| `first_law_lit.py quotes` | 0 | {last('quotes.log')} |")
for l in codes:
    m = re.match(r"mut_(\w+) exit derive (\d+) planted (\d+)", l)
    if m:
        rows.append(f"| `derive --mutate={m.group(1)}`, `planted --mutate={m.group(1)}` | {m.group(2)}, {m.group(3)} | fires {', '.join(sorted(set(re.findall(r'^.FAIL. (\w+):', open(R + 'mut_' + m.group(1) + '.log').read(), re.M))))} |")
    m = re.match(r"mut_(q5_plant|quote_alter) exit (\d+)", l)
    if m:
        cmd = "--only=Q5 --mutate=q5_plant" if m.group(1) == "q5_plant" else "--only=Q1 --mutate=quote_alter"
        rows.append(f"| `quotes {cmd}` | {m.group(2)} | fires {', '.join(sorted(set(re.findall(r'^.FAIL. (\w+):', open(R + 'mut_' + m.group(1) + '.log').read(), re.M))))} |")
rows.append("| `quotes --only=Q1n`, one quote of the note changed by hand and restored | 1 | fires Q1n (`runs/mut_note_alter.log`) |")
rows.append(f"| `first_law_lit.py mutations runs/` | {mut.returncode} | {mut.stdout.strip().split(chr(10))[-1]} |")
rows.append("| downloads (curl) and INSPIRE/arXiv queries | see raw README, `papers/bch73/access_log.txt`, `queries/` | BCH: Project Euclid bot challenge (HTTP 200, 1153-byte challenge page), Springer HTTP 503 |")
CODES = "\n".join(rows) + "\n\nThe non-zero exits of the mutation rows are the point: each mutated run must fail. `runs/md5.txt` has the md5 of the script the runs used; `runs/dev_aborted*/` are discarded launches (Sec. 5 of the note, \"Changes after the design\")."
neq = sum(1 for l in mut.stdout.split("\n") if l.endswith("equal"))
DIS = """- **Disagreement with a published statement.** Ding et al. (arXiv:2407.16916, App. C): their (C9) M = 2TS + (2M − ρ_h) contradicts their own (C4) T
  and S for the [BF06] black universe (D1: misses by −0.5940 at c = −1.5 and −2.1082 at c = −0.3). #301's relation is their (C4). Not
  changed in any note of the project; recorded in the new entry. No contact with the authors (external action, not made).
- **Mutation sets differ from the declared ones: """ + f"{neq} of 15 equal." + """** The design's sets were reasoned, not computed. Extras (shared code):
  S4a with S4; S2 with Θ; S1 with S0's field equations (m_pot); S5 and P1 with Φ (m_alpha, m_gam, m_noN); S6b with Q (m_q2); S6c is the
  group "S6" (m_S6). **Misses:** P1 does not fire m_thgr and m_noxth: for the Schwarzschild mass variation ξ·Θ vanishes (P1 unchanged to 5e-51), so
  P1 does not test Θ; S1, S3, S4, S5 and P2 do. Every mutation fires at least its main check. The design is not edited.
- **P2's grid.** The design says 40 points on 4 slices; the first grid gave 32, the s list was widened to give 50. The bar 1e-8 was not touched
  (both read 8e-13). Reported in the note.
- **Checks not in the design**, added before the runs of record: S4a, S6a to S6c with S6n, S6d, S7, D1, Q5, `q5_plant`. S6n's bars were set from
  the size of the neglected tail; its first development version failed on numerical cancellation and was rewritten.
- **Printed equation numbers.** My count from the TeX of Iyer–Wald is 2 too high from their (20) on (the PDF prints 148 numbers, the count gives
  150; the cause was not traced). Every number quoted was read from the PDF text layer. Wald's, the Living Review's and the others agree with the
  PDF directly.
- **BCH not read.** The first acceptance item is met for the sources read and not for BCH; the second says "not stated" for BCH. Everything
  said of BCH is second-hand from [LR], [GKK96] and [Behiel26]'s abstract.
- **Not compared with the literature:** the factor and sign of S7 against Gibbons–Kallosh–Kol's (9) (the kinetic normalizations differ: ½G_ab ∂φ∂φ
  there, (1/16π)ε(∇φ)² here), and Ballesteros–Ortín's (4.20) against S6 (mapped by hand, sign of V by their conventions).
- **Discarded launches:** five launches of the mutation runs were stopped and discarded because the script was edited during or just after them
  (`runs/dev_aborted*`); the logs of record are from one launch of one file.
- **The arXiv record of [DLXC25]** prints the journal reference as "Eur. Phys. J. C 85 73 (2005)"; INSPIRE gives 2025.
- **Not changed, by instruction:** `c1_off_s.md`, `static_c1.md`, `static_c1_members.md` still say *(unverified)*; follow-up 2 gives the text."""
t = t.replace("{{CODES}}", CODES).replace("{{DISAGREE}}", DIS).replace("{{NQ}}", "71").replace("A of 14 equal the declared ones", f"{neq} of 15 equal the declared ones").replace("14 mutations, each run once", "15 mutations, each run once")
open("/home/sprite/out312/REPORT.md", "w").write(t)
print(len(t.splitlines()), "lines")
