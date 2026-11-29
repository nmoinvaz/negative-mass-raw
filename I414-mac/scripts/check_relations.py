"""check_relations.py (#414): the relations of order8_masters_mzv.py / order9_reduce_mzv.py against the statements in
quotes.tsv, on explicit instances, exactly; and the 127 values against the Data Mine table (mzvlow.h).

Run from the I414-mac folder:
  nice -n 10 ~/Source/negative-mass/.venv/bin/python -I scripts/check_relations.py [--code DIR] [--mutate=NAME]
--code DIR  the folder holding order9_reduce_mzv.py (default: the #414 worktree, notes/wormhole_largeD).
Checks (each prints PASS or FAIL, exit 1 when any fails):
  RS1 stuffle(a,b) equals the finite-sum expansion H_N(a)H_N(b) = sum m H_N(c), N = 6, 7, exactly (Fractions)
  RS2 stuffle(a,b) equals the multiset of the literal closure of BBBL 5.1 (tagged strings, merge and swap rules)
  RS3 BBBL Example 5.1 and Hoffman p. 276 (depth 2), BBBL Example 5.4 (stuffle side), Data Mine (5.1)
  RH1 shuffle(a,b) equals the power-series identity Li_a(x) Li_b(x) = sum m Li_c(x) through x^14, exactly
  RH2 shuffle(a,b) equals the literal BBBL (5.4) permutation sum
  RH3 BBBL Example 5.4 (shuffle side), Data Mine (5.2)
  RD1 dual(c) equals Hoffman's tau = Sigma^-1 R_n C_n Sigma (and C_n R_n) for all 127; tau(3,4,1) = (3,1,1,2,1)
  RD2 dual(c) equals BBBL (6.4) read by blocks, and the blocks cover all 127 once
  RD3 BBBL Example 6.2, Hoffman (2) and Theorem 4.4, Proposition 3.1, the p. 289 instances
  RD4 zeta(c) = zeta(dual c) numerically (iterated-integral evaluator, shares the flip with dual)
  RF1 hoffman(s) equals a transcription of Hoffman Theorem 5.1 for all admissible s of weight <= 7
  RF2 Hoffman p. 288: the k = 1 form and instance (3)
  RF3 sum_c hoffman(s)[c] zeta(c) = 0 numerically (evaluator independent of the relations), weight(s) <= 6
  RZ  sum formula (BBBL p. 17, Granville) on the 127 values, exactly
  T1  the Data Mine table parses: 71 entries, words admissible, basis z2 z3 z5 z7 z5z3
  T2  every listed entry equals the code's value, exactly
  T3  the listed set is the rule on Data Mine pdf p. 25 (depth < w/2, or = w/2 and lexicographically first)
  T4p the direct depth-2 sum (Euler-Maclaurin, analytic derivatives) on zeta(2,1), zeta(3,1), zeta(2,2): planted truth
  T4  the table closed forms equal the numeric evaluator (all), and the direct depth-2 sum (all depth-2 entries incl. zeta(5,3))
MUTATE names: stuffle_diag shuffle_drop hoffman_sign mid_split no_hoffman (set in the code under test),
  lit_nomerge lit_unordered tau_noR dual_blocks dual_id thm51_j em_nocorr table_negate table_wordrev sum_drop
  (break this script's input)."""
import os
import sys
import time
from collections import Counter
from fractions import Fraction
from itertools import accumulate, permutations
import re

import mpmath as mp

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
code = os.path.expanduser("~/Source/negative-mass-i414/notes/wormhole_largeD")
mutate = None
for i, a in enumerate(sys.argv[1:], 1):
    if a.startswith("--mutate="):
        mutate = a.split("=", 1)[1]
    if a == "--code":
        code = sys.argv[i + 1]
    if a.startswith("--code="):
        code = a.split("=", 1)[1]
sys.path.insert(0, code)
import order9_reduce_mzv as Z  # noqa: E402

CODE_MUT = {"stuffle_diag", "shuffle_drop", "hoffman_sign", "mid_split", "no_hoffman"}
Z.setup(mutate if mutate in CODE_MUT else None)
DPS = 30
mp.mp.dps = DPS
dual = (lambda c: c) if mutate == "dual_id" else Z.dual          # the checks call this one; the code under test is untouched

fails, nchecks = [], 0
T0 = time.time()


def report(cid, ok, detail=""):
    global nchecks
    nchecks += 1
    print(f"{cid:5s} {'PASS' if ok else 'FAIL'}  {detail}  [{time.time() - T0:.0f}s]", flush=True)
    if not ok:
        fails.append(cid)


def adm_upto(w):
    return [c for w_ in range(2, w + 1) for c in Z.admissible(w_)]


ALL127 = adm_upto(8)
assert len(ALL127) == 127


def pairs(wmax, unordered=False):
    out = []
    for wa in range(2, wmax - 1):
        for wb in range(2, wmax - wa + 1):
            for a in Z.admissible(wa):
                for b in Z.admissible(wb):
                    if unordered and (wa, a) > (wb, b):
                        continue
                    out.append((a, b))
    return out


# ------------------------------------------------------------------ RS: stuffle
def H(c, N):
    """finite harmonic sum: sum over N >= n1 > ... > nk >= 1 of prod n_j^-s_j, exactly"""
    arr = [Fraction(1, n ** c[-1]) for n in range(1, N + 1)]
    for s in reversed(c[:-1]):
        run, new = Fraction(0), []
        for n in range(1, N + 1):
            new.append(run * Fraction(1, n ** s))
            run += arr[n - 1]
        arr = new
    return sum(arr)


def literal_stuffle(s, t):
    """BBBL 5.1: smallest set of tagged strings with (s,t) and the swap and merge rules; Counter of compositions"""
    start = tuple(("s", i) for i in range(len(s))) + tuple(("t", j) for j in range(len(t)))
    seen, stack = {start}, [start]
    while stack:
        u = stack.pop()
        for p in range(len(u) - 1):
            x, y = u[p], u[p + 1]
            if x[0] == "s" and y[0] == "t":
                nxt = [u[:p] + (y, x) + u[p + 2:]]
                if mutate != "lit_nomerge":
                    nxt.append(u[:p] + (("st", x[1], y[1]),) + u[p + 2:])
                for v in nxt:
                    if v not in seen:
                        seen.add(v)
                        stack.append(v)
    out = Counter()
    for u in seen:
        out[tuple(s[e[1]] if e[0] == "s" else t[e[1]] if e[0] == "t" else s[e[1]] + t[e[2]] for e in u)] += 1
    return out


P8 = pairs(8)
bad1 = bad2 = 0
for a, b in P8:
    code_st = Counter()
    for c, m in Z.stuffle(a, b):
        code_st[c] += m
    for N in (6, 7):
        if H(a, N) * H(b, N) != sum(m * H(c, N) for c, m in code_st.items()):
            bad1 += 1
    if literal_stuffle(a, b) != code_st:
        bad2 += 1
report("RS1", bad1 == 0, f"{len(P8)} ordered pairs of admissible a, b with |a|+|b| <= 8, N = 6, 7: {bad1} differ")
report("RS2", bad2 == 0, f"{len(P8)} pairs against the literal BBBL 5.1 closure: {bad2} differ")


def st(a, b):
    out = Counter()
    for c, m in Z.stuffle(a, b):
        out[c] += m
    return out


ok = True
for r, s, t in [(2, 3, 4), (3, 2, 2), (2, 2, 2), (4, 2, 3)]:
    want = Counter([(r, s, t), (r, s + t), (r, t, s), (r + t, s), (t, r, s)])
    ok &= st((r, s), (t,)) == want
for a, b in [(2, 2), (2, 3), (3, 2), (3, 4), (5, 2), (4, 4)]:
    ok &= st((a,), (b,)) == Counter([(a, b), (b, a), (a + b,)])
ok &= st((2, 1), (2,)) == Counter({(2, 2, 1): 2, (4, 1): 1, (2, 3): 1, (2, 1, 2): 1})
ok &= st((2,), (2,)) == Counter({(4,): 1, (2, 2): 2})
report("RS3", ok, "BBBL Ex. 5.1 (4 triples), Hoffman p. 276 (6 pairs), BBBL Ex. 5.4 stuffle side, Data Mine (5.1)")


# ------------------------------------------------------------------ RH: shuffle
M = 14


def li_series(c):
    """coefficients of x^1..x^M of Li_c(x) = sum_{n1>...>nk>=1} x^n1 prod n_j^-s_j"""
    arr = [Fraction(0)] + [Fraction(1, n ** c[-1]) for n in range(1, M + 1)]
    for s in reversed(c[:-1]):
        run, new = Fraction(0), [Fraction(0)]
        for n in range(1, M + 1):
            new.append(run * Fraction(1, n ** s))
            run += arr[n]
        arr = new
    return arr


def smul(p, q):
    out = [Fraction(0)] * (M + 1)
    for i, pi in enumerate(p):
        if pi:
            for j, qj in enumerate(q):
                if i + j <= M:
                    out[i + j] += pi * qj
    return out


def sh(a, b):
    return Counter(dict(Z.shuffle(a, b)))


def literal_shuffle(a, b):
    """BBBL (5.4): sum over permutations sigma with sigma^-1(i) < sigma^-1(j) for i < j inside each block"""
    wa, wb = Z.word(a), Z.word(b)
    letters = wa + wb
    n, m = len(wa), len(wb)
    out = Counter()
    for sig in permutations(range(n + m)):                 # sig[k] = the form placed at position k
        first = [x for x in sig if x < n]
        second = [x for x in sig if x >= n]
        if first != sorted(first):
            continue
        if mutate != "lit_unordered" and second != sorted(second):
            continue
        wd = "".join(letters[x] for x in sig)
        out[Z.comp_of(wd) if wd.endswith("1") else ("not a word of a composition", wd)] += 1
    return out


Pu8 = pairs(8, unordered=True)
bad1 = bad2 = 0
for a, b in Pu8:
    cs = sh(a, b)
    lhs = smul(li_series(a), li_series(b))
    rhs = [Fraction(0)] * (M + 1)
    for c, m in cs.items():
        for i, v in enumerate(li_series(c)):
            rhs[i] += m * v
    if lhs != rhs:
        bad1 += 1
    if literal_shuffle(a, b) != cs:
        bad2 += 1
report("RH1", bad1 == 0, f"{len(Pu8)} unordered pairs |a|+|b| <= 8, Li products through x^{M}: {bad1} differ")
report("RH2", bad2 == 0, f"{len(Pu8)} pairs against the literal BBBL (5.4) permutation sum: {bad2} differ")
report("RH3", sh((2, 1), (2,)) == Counter({(3, 1, 1): 6, (2, 2, 1): 3, (2, 1, 2): 1})
       and sh((2,), (2,)) == Counter({(3, 1): 4, (2, 2): 2}),
       "BBBL Ex. 5.4 shuffle side, Data Mine (5.2)")


# ------------------------------------------------------------------ RD: duality
def tau(I, order="RC"):
    n = sum(I)
    S = tuple(accumulate(I))
    R = lambda a: tuple(n + 1 - x for x in reversed(a))
    C = lambda a: tuple(x for x in range(1, n + 1) if x not in set(a))
    if mutate == "tau_noR":
        T = C(S)
    else:
        T = R(C(S)) if order == "RC" else C(R(S))
    return tuple(x - y for x, y in zip(T, (0,) + T[:-1]))


bad = [c for c in ALL127 if not (dual(c) == tau(c, "RC") == tau(c, "CR"))]
ok = tau((3, 4, 1)) == (3, 1, 1, 2, 1) and dual((3, 4, 1)) == (3, 1, 1, 2, 1)
report("RD1", not bad and ok, f"127 compositions: {len(bad)} differ from tau; tau(3,4,1) = (3,1,1,2,1) {'ok' if ok else 'NOT ok'}")


def blocks(m, wmax):
    """all (s_j >= 0, r_j >= 0), j = 1..m, with sum (s_j + 2 + r_j) <= wmax"""
    def rec(j, left):
        if j == m:
            yield ()
            return
        for s in range(0, left - 1):
            for r in range(0, left - s - 1):
                for rest in rec(j + 1, left - (s + 2 + r)):
                    yield ((s, r),) + rest
    yield from rec(0, wmax)


seen, bad = Counter(), 0
for m in range(1, 5):
    for bl in blocks(m, 8):
        left = tuple(x for s, r in bl for x in (s + 2,) + (1,) * r)
        if mutate == "dual_blocks":
            right = tuple(x for s, r in reversed(bl) for x in (s + 2,) + (1,) * r)
        else:
            right = tuple(x for s, r in reversed(bl) for x in (r + 2,) + (1,) * s)
        seen[left] += 1
        if dual(left) != right:
            bad += 1
cover = set(seen) == set(ALL127) and all(v == 1 for v in seen.values())
report("RD2", bad == 0 and cover, f"(6.4) by blocks: {sum(seen.values())} block sets, {bad} differ, cover of the 127 once: {cover}")

ok = dual((2, 1)) == (3,)
for n in (1, 2, 3):
    ok &= dual((2, 1) * n) == (3,) * n
for n in range(0, 7):
    ok &= dual((2,) + (1,) * n) == (n + 2,)
for h in range(1, 8):
    for k in range(1, 9 - h):
        ok &= dual((h + 1,) + (1,) * (k - 1)) == (k + 1,) + (1,) * (h - 1)
nprop = 0
for w1 in range(2, 7):
    for w2 in range(2, 9 - w1):
        for I1 in Z.admissible(w1):
            for I2 in Z.admissible(w2):
                nprop += 1
                ok &= dual(I1 + I2) == dual(I2) + dual(I1)
ok &= dual((2, 3)) == (2, 1, 2) and dual((3, 1, 1)) == (4, 1) and dual((2, 2, 1)) == (3, 2)
ok &= dual((3, 1)) == (3, 1) and dual((2, 2)) == (2, 2)
report("RD3", ok, f"Ex. 6.2, Hoffman (2)/Thm 4.4 (h+k <= 8), Prop. 3.1 ({nprop} pairs), p. 288-289 instances, self-dual (3,1), (2,2)")

NUM = {}


def num(c):
    if c not in NUM:
        with mp.workdps(DPS + 10):
            NUM[c] = Z.mzv_numeric(c)
    return NUM[c]


worst = mp.mpf(0)
npairs = 0
for c in ALL127:
    d = dual(c)
    if d != c and c < d:
        npairs += 1
        worst = max(worst, abs(num(c) - num(d)))
report("RD4", npairs > 0 and worst < mp.mpf(10) ** (-DPS + 4), f"{npairs} dual pairs, max |zeta(c) - zeta(dual c)| = {mp.nstr(worst, 3)} (roundoff bound 1e-{DPS - 4})")


# ------------------------------------------------------------------ RF: Hoffman's relation
def thm51(s):
    """Theorem 5.1, LHS - RHS, as a dict"""
    k = len(s)
    out = Counter()
    for l in range(k):
        out[s[:l] + (s[l] + 1,) + s[l + 1:]] += 1
    for l in range(k):
        if s[l] >= 2:
            hi = s[l] - 1 if mutate != "thm51_j" else s[l]
            for j in range(0, hi):                          # j = 0 .. i_l - 2
                out[s[:l] + (s[l] - j, j + 1) + s[l + 1:]] -= 1
    return {c: v for c, v in out.items() if v}


S7 = adm_upto(7)
bad = [s for s in S7 if {c: v for c, v in Z.hoffman(s).items() if v} != thm51(s)]
report("RF1", not bad, f"{len(S7)} admissible s of weight <= 7: {len(bad)} differ from the transcription of Theorem 5.1")

ok = {c: v for c, v in Z.hoffman((3, 1)).items() if v} == {(4, 1): 1, (3, 2): 1, (3, 1, 1): -1, (2, 2, 1): -1}
for i in range(2, 8):
    want = {(i + 1,): 1}
    for j in range(0, i - 1):
        want[(i - j, j + 1)] = want.get((i - j, j + 1), 0) - 1
    ok &= {c: v for c, v in Z.hoffman((i,)).items() if v} == want
report("RF2", ok, "Hoffman p. 288: k = 1 form for i = 2..7 and instance (3) for s = (3,1)")

worst = mp.mpf(0)
S6 = adm_upto(6)
for s in S6:
    r = sum(v * num(c) for c, v in Z.hoffman(s).items())
    worst = max(worst, abs(r))
report("RF3", worst < mp.mpf(10) ** (-DPS + 4), f"{len(S6)} relations, max residual {mp.nstr(worst, 3)} (roundoff bound 1e-{DPS - 4})")

# ------------------------------------------------------------------ values
VAL, infos = Z.reduce_all(8)
determined = len(VAL) == 128 or all(c in VAL for c in ALL127)
if not determined:
    report("RZ", False, f"the code's relations do not determine all 127 values (info {infos})")
else:
    bad = []
    for w in range(3, 9):
        for k in range(1, w):
            tot = Z.Poly()
            terms = [c for c in Z.admissible(w) if len(c) == k]
            if mutate == "sum_drop" and w == 8 and k == 3:
                terms = terms[1:]
            for c in terms:
                tot = tot + VAL[c]
            if not (tot - VAL[(w,)]).iszero():
                bad.append((w, k))
    report("RZ", not bad, f"sum over depth k of weight w (w = 3..8, k = 1..w-1): {len(bad)} of 21 sums differ from zeta(w)")

def zeta2_direct(a, b, N=40, K=16):
    """zeta(a, b) = sum_{m>n>=1} m^-a n^-b by direct summation to N plus an Euler-Maclaurin tail with K correction terms;
    f(x) = x^-a g(x), g(x) = zeta(b) - zeta(b, x) (digamma + Euler for b = 1); derivatives of g are Hurwitz zetas.
    Shares no code with the relations or the iterated-integral evaluator."""
    def g(j, x):
        if j == 0:
            return mp.digamma(x) + mp.euler if b == 1 else mp.zeta(b) - mp.zeta(b, x)
        return -(-1) ** j * mp.rf(b, j) * mp.zeta(b + j, x)

    def fder(n, x):
        return sum(mp.binomial(n, j) * (-1) ** (n - j) * mp.rf(a, n - j) * x ** (-a - (n - j)) * g(j, x) for j in range(n + 1))
    if mutate == "em_nocorr":
        K = 0
    h, tot = mp.mpf(0), mp.mpf(0)
    for m in range(2, N):
        h += mp.mpf(m - 1) ** -b
        tot += mp.mpf(m) ** -a * h
    x = mp.mpf(N)
    tail = mp.quad(lambda t: t ** (a - 2) * g(0, x / t), [0, 1]) * x ** (1 - a) + fder(0, x) / 2
    for k in range(1, K + 1):
        tail -= mp.bernoulli(2 * k) / mp.factorial(2 * k) * fder(2 * k - 1, x)
    return tot + tail


# ------------------------------------------------------------------ T: Data Mine table
SYM = {"z2": "Z2", "z3": "Z3", "z5": "Z5", "z7": "Z7", "z5z3": "Z53"}


def parse_expr(e):
    P = Z.Poly()
    for sign, term in re.findall(r"([+-]?)([^+-]+)", e):
        coef, mono = Fraction(1), Z.Poly({(0,) * 5: Fraction(1)})
        for f in term.split("*"):
            if re.fullmatch(r"\d+(/\d+)?", f):
                coef *= Fraction(f)
            else:
                m = re.fullmatch(r"([a-z0-9]+)(\^(\d+))?", f)
                if not m or m.group(1) not in SYM:
                    raise ValueError(f"unparsed factor {f!r} in {e!r}")
                for _ in range(int(m.group(3) or 1)):
                    mono = mono * Z.Poly.sym(SYM[m.group(1)])
        P = P + mono.scale(-coef if sign == "-" else coef)
    return P


table, err, beyond = {}, [], 0
for ln in open(os.path.join(ROOT, "papers/datamine/mzvlow.h"), encoding="utf-8", errors="replace"):
    m = re.match(r"Fill mzv(\d+)\(([01,]+)\)\s*=\s*(.*?);\s*$", ln)
    if re.match(r"Fill mzv(9|10)\(", ln):
        beyond += 1
    if not m or int(m.group(1)) < 2:
        continue
    w = int(m.group(1))
    if w > 8:
        continue
    digits = m.group(2).replace(",", "")
    if mutate == "table_wordrev":
        digits = digits[::-1]
    if len(digits) != w or digits[0] != "0" or digits[-1] != "1":
        err.append(ln.strip())
        continue
    try:
        P = parse_expr(m.group(3))
    except ValueError as e:
        err.append(str(e))
        continue
    if mutate == "table_negate" and digits == "00000101":
        P = P.scale(-1)
    table[Z.comp_of(digits)] = P
wts = Counter(sum(c) for c in table)
report("T1", len(table) == 71 and not err, f"{len(table)} entries of weight 2..8 (expect 71), by weight {dict(sorted(wts.items()))}, {len(err)} rejected, "
       f"{beyond} Fill entries of weight 9, 10 skipped")

if not determined:
    for cid in ("T2", "T3", "T4p", "T4"):
        report(cid, False, "values not determined")
else:
    bad = [c for c, P in table.items() if not (VAL[c] - P).iszero()]
    report("T2", not bad and len(table) > 0, f"{len(table) - len(bad)} of {len(table)} listed entries equal the code's value exactly")

    def key(c):
        return (2 * len(c) < sum(c)) or (2 * len(c) == sum(c) and Z.word(c) <= Z.word(dual(c)))
    rule = {c for c in ALL127 if key(c)}
    omitted = [c for c in ALL127 if c not in table]
    dual_listed = [c for c in omitted if dual(c) in table]
    same = [c for c in dual_listed if (VAL[c] - VAL[dual(c)]).iszero()]
    report("T3", rule == set(table) and len(dual_listed) == len(omitted),
           f"rule set {len(rule)} == listed {len(table)}: {rule == set(table)}; {len(omitted)} omitted, dual listed for {len(dual_listed)}, "
           f"code's value equals the dual's for {len(same)} (not independent of the code's use of duality)")

    zv = Z.numeric_consts(DPS)
    worst = mp.mpf(0)
    with mp.workdps(DPS + 10):
        for c, P in table.items():
            worst = max(worst, abs(P.num(zv) - num(c)))
    tol = mp.mpf(10) ** (-DPS + 8)
    # planted truth: the direct sum on three classical values (Euler zeta(2,1) = zeta(3); zeta(3,1) = zeta(4)/4;
    # zeta(2,2) = (zeta(2)^2 - zeta(4))/2 from the stuffle product) before it is trusted on the table
    with mp.workdps(DPS + 10):
        plant = max(abs(zeta2_direct(2, 1) - mp.zeta(3)), abs(zeta2_direct(3, 1) - mp.zeta(4) / 4),
                    abs(zeta2_direct(2, 2) - (mp.zeta(2) ** 2 - mp.zeta(4)) / 2))
    report("T4p", plant < tol, f"direct Euler-Maclaurin sum on zeta(2,1), zeta(3,1), zeta(2,2): max error {mp.nstr(plant, 3)} (bound 1e-{DPS - 8})")
    worst2, spread, n2 = mp.mpf(0), mp.mpf(0), 0
    with mp.workdps(DPS + 10):
        for c, P in table.items():
            if len(c) != 2:
                continue
            v16, v12 = zeta2_direct(*c, K=16), zeta2_direct(*c, K=12)
            worst2 = max(worst2, abs(P.num(zv) - v16))
            spread = max(spread, abs(v16 - v12))
            n2 += 1
    report("T4", worst < tol and worst2 < tol,
           f"{len(table)} entries vs the iterated-integral evaluator: max {mp.nstr(worst, 3)}; {n2} depth-2 entries incl. zeta(5,3) vs the direct sum: "
           f"max {mp.nstr(worst2, 3)} (bound 1e-{DPS - 8}); the sum's own error estimate is the K = 12 vs 16 spread, max {mp.nstr(spread, 3)}, not a rigorous enclosure")

print(f"checks {nchecks}  failed {len(fails)}  mutate={mutate}  {time.time() - T0:.0f}s")
if mutate:
    print("fired on:", " ".join(fails) if fails else "(none)")
sys.exit(1 if fails else 0)
