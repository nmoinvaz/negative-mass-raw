#!/usr/bin/env python3
"""Check quotes.json of I173-rpi5 against the fetched sources of [GGS09c] (arXiv:0906.0420) and [BGKKN25].

usage: python3 -I check_quotes.py [--mutate=NAME] [--pages] [--where=TERM[,VER]]
Run from any directory. Exit 0 only if every check passes; exit 1 on any miss; exit 3 if all checks passed but the PDF
text could not be read (no pdftotext and no cached pdftext/<ver>.txt).

C1  every kind=tex quote occurs in its version's TeX after whitespace collapse only, and at least one occurrence is not
    inside a `%` comment (comments are not removed from the haystack; the check reports where it found the quote)
C2  the section label computed from the TeX headings at the quote equals the record's `sec`
C3  `num` (Eq. (N), Fig. N, Lemma N) equals the number computed from the TeX environments for `label`, the quote has the
    stated relation `rel` to that environment, and the number occurs on the stored PDF pages (GGS09c only)
C4  every TeX-free run of >= 18 characters of the quote (squashed to lower-case alphanumerics) occurs on the stored PDF
    pages `pages` (GGS09c only)
C5  every word in `words` (the paper's status words) occurs in the quote
C6  every kind=pdf record occurs on its PDF page and does not occur in the TeX of that version
C7  every kind=absent record: each `terms` entry has no hit in the TeX of each listed version, in the stated sections
    (scope `paper` = everywhere, and also not in the PDF text before its reference list); each `controls` entry has a hit in its stated section
C8  sha256 of every file in sha256sums.txt equals the file on disk, every file of src/ and meta/ is listed, and the
    external TeX of [BGKKN25] has the pinned sha256
Mutations (each must exit 1): alter comment sec num words pages pdfnum pdf lacks control sha unlisted external
"""
import hashlib
import json
import re
import shutil
import subprocess
import sys
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = {
    "v1": {"tex": "src/0906.0420v1/phantom_charged.tex", "pdf": "src/0906.0420v1.pdf", "style": "sections"},
    "v2": {"tex": "src/0906.0420v2/phantom_charged.tex", "pdf": "src/0906.0420v2.pdf", "style": "sections"},
    "bg25": {"tex": "../I164-rpi5/src/2510.11406v2/main.tex", "pdf": None, "style": "prlsec"},
}
MIN_RUN = 18
WINDOW = 700  # characters between a quote and the environment it is tied to


def collapse_map(s):
    """Whitespace-collapsed copy of s and, per output character, its offset in s."""
    out, idx, prev_space = [], [], True
    for i, ch in enumerate(s):
        if ch.isspace():
            if not prev_space:
                out.append(" ")
                idx.append(i)
                prev_space = True
        else:
            out.append(ch)
            idx.append(i)
            prev_space = False
    if out and out[-1] == " ":
        out.pop()
        idx.pop()
    return "".join(out), idx


def collapse(s):
    return re.sub(r"\s+", " ", s).strip()


def squash(s):
    s = unicodedata.normalize("NFKD", s).lower()
    return "".join(c for c in s if c.isascii() and c.isalnum())


def comment_mask(text):
    """mask[i] is True when text[i] lies in a `%` comment (a `%` not preceded by an odd number of backslashes)."""
    mask = [False] * len(text)
    pos = 0
    for line in text.split("\n"):
        j = 0
        while j < len(line):
            if line[j] == "%":
                k, n = j - 1, 0
                while k >= 0 and line[k] == "\\":
                    n += 1
                    k -= 1
                if n % 2 == 0:
                    for t in range(pos + j, pos + len(line)):
                        mask[t] = True
                    break
            j += 1
        pos += len(line) + 1
    return mask


def blank_comments(text, mask):
    return "".join(" " if m and c != "\n" else c for c, m in zip(text, mask))


def roman(n):
    return ["", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"][n]


def headings(masked, style):
    """[(pos, label)] of the section labels, in order. Also returns the abstract span."""
    out = []
    if style == "prlsec":
        for m in re.finditer(r"\\prlsec\{([^}]*)\}", masked):
            out.append((m.start(), m.group(1)))
    else:
        sec = sub = 0
        app = False
        base = ""
        for m in re.finditer(r"\\(appendix)\b|\\(section|subsection)\*?\s*\{", masked):
            if m.group(1):
                app, sec, sub = True, 0, 0
                continue
            if m.group(2) == "section":
                sec += 1
                sub = 0
                base = "App." + chr(64 + sec) if app else roman(sec)
                out.append((m.start(), base))
            else:
                sub += 1
                out.append((m.start(), base + "." + chr(64 + sub)))
    a = re.search(r"\\begin\{abstract\}", masked)
    b = re.search(r"\\end\{abstract\}", masked)
    span = (a.start(), b.end()) if a and b else None
    return out, span


def sec_at(pos, heads, abstract):
    if abstract and abstract[0] <= pos < abstract[1]:
        return "Abstract"
    label = "Front"
    for p, lab in heads:
        if p <= pos:
            label = lab
        else:
            break
    return label


TOK = re.compile(
    r"\\begin\{(equation|eqnarray|figure|lemma|array)(\*?)\}|\\end\{(equation|eqnarray|figure|lemma|array)(\*?)\}"
    r"|\\\\|\\nonumber|\\notag|\\label\{([^}]*)\}"
)


def env_numbers(m):
    """label -> {kind, n, start, end}; equations counted per row of eqnarray (array-depth aware, \\nonumber skipped)."""
    out = {}
    eq = fig = lem = 0
    cur = None
    arr = 0
    for t in TOK.finditer(m):
        if t.group(1):
            name, star = t.group(1), t.group(2)
            if name == "array":
                arr += 1
                continue
            cur = {"name": name, "star": bool(star), "start": t.start(), "labels": [], "row_start": t.end(),
                   "nonum": False, "bound": [], "n": None}
            if name == "figure":
                fig += 1
                cur["n"] = fig
            if name == "lemma":
                lem += 1
                cur["n"] = lem
            continue
        if t.group(3):
            name = t.group(3)
            if name == "array":
                arr -= 1
                continue
            if cur is None:
                continue
            if name == "eqnarray":
                body = re.sub(r"\\label\{[^}]*\}|\\nonumber|\\notag", "", m[cur["row_start"]:t.start()])
                if body.strip():
                    if not cur["star"] and not cur["nonum"]:
                        eq += 1
                        cur["bound"] += [(lab, eq) for lab in cur["labels"]]
                    cur["labels"], cur["nonum"] = [], False
            elif name == "equation":
                if not cur["star"] and not cur["nonum"]:
                    eq += 1
                    cur["bound"] += [(lab, eq) for lab in cur["labels"]]
            elif name in ("figure", "lemma"):
                cur["bound"] += [(lab, cur["n"]) for lab in cur["labels"]]
            kind = {"equation": "eq", "eqnarray": "eq", "figure": "fig", "lemma": "lemma"}[name]
            for lab, n in cur["bound"]:
                out[lab] = {"kind": kind, "n": n, "start": cur["start"], "end": t.end()}
            cur = None
            continue
        if cur is None:
            continue
        s = t.group(0)
        if s == "\\\\":
            if cur["name"] == "eqnarray" and arr == 0:
                if not cur["star"] and not cur["nonum"]:
                    eq += 1
                    cur["bound"] += [(lab, eq) for lab in cur["labels"]]
                cur["labels"], cur["nonum"] = [], False
                cur["row_start"] = t.end()
        elif s in ("\\nonumber", "\\notag"):
            cur["nonum"] = True
        elif t.group(5) is not None:
            cur["labels"].append(t.group(5))
    return out


def printed(info):
    return {"eq": "Eq. ({})", "fig": "Fig. {}", "lemma": "Lemma {}"}[info["kind"]].format(info["n"])


def tex_free_runs(q):
    q = re.sub(r"\\(?:ref|cite|label|footnote)\{[^{}]*\}", "\x00", q)
    parts = re.split(r"\x00|\$[^$]*\$|\\[A-Za-z]+\*?|\\.|[{}~&]", q)
    return [p for p in parts if len(squash(p)) >= MIN_RUN]


def norm_map(masked):
    """Lower-case text with TeX commands, braces, `$` and `~` turned into spaces; whitespace collapsed; offset map."""
    out, idx = [], []
    prev_space = True
    for t in re.finditer(r"\\[A-Za-z]+\*?|\\.|[{}~$]|\s+|.", masked, flags=re.S):
        s = t.group(0)
        if s[0] == "\\" or s in "{}~$" or s.isspace():
            chunk = " "
        else:
            chunk = s.lower()
        if chunk == " ":
            if not prev_space:
                out.append(" ")
                idx.append(t.start())
                prev_space = True
        else:
            out.append(chunk)
            idx.append(t.start())
            prev_space = False
    return "".join(out), idx


class Source:
    def __init__(self, ver):
        cfg = SRC[ver]
        self.ver = ver
        self.cfg = cfg
        self.raw = (HERE / cfg["tex"]).read_text(encoding="utf-8", errors="replace")
        self.mask = comment_mask(self.raw)
        self.masked = blank_comments(self.raw, self.mask)
        self.col, self.col_idx = collapse_map(self.raw)
        self.heads, self.abstract = headings(self.masked, cfg["style"])
        self.envs = env_numbers(self.masked)
        self.norm, self.norm_idx = norm_map(self.masked)
        self._pdf = None

    def pdf_pages(self):
        if self._pdf is not None:
            return self._pdf
        cache = HERE / "pdftext" / (self.ver + ".txt")
        txt = None
        if self.cfg["pdf"] and shutil.which("pdftotext"):
            r = subprocess.run(["pdftotext", str(HERE / self.cfg["pdf"]), "-"], capture_output=True, check=True)
            txt = r.stdout.decode("utf-8", errors="replace")
        elif cache.exists():
            txt = cache.read_text(encoding="utf-8")
        if txt is None:
            self._pdf = False
            return False
        pages = txt.split("\f")
        if pages and not pages[-1].strip():
            pages.pop()
        self._pdf = pages
        return pages


def sha_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for blk in iter(lambda: f.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()


class Report:
    def __init__(self):
        self.n = 0
        self.fail = 0
        self.skipped_pdf = False

    def check(self, ok, tag, rid, msg=""):
        self.n += 1
        if not ok:
            self.fail += 1
        print(f"{'PASS' if ok else 'FAIL'} {tag:3s} {rid:22s} {msg}")


def mutate(name, data, expected_list):
    """Apply one deliberate break. Unconditional: raises if there is nothing to break."""
    recs = data["records"]
    tex = [r for r in recs if r["kind"] == "tex"]
    if name == "alter":
        r = tex[0]
        q = r["quote"]
        i = len(q) // 2
        r["quote"] = q[:i] + ("Q" if q[i] != "Q" else "R") + q[i + 1:]
    elif name == "comment":
        r = tex[0]
        r["quote"] = "Approximation methods; equations of motion"  # sits only in a `%` comment of the v2 TeX
        r["ver"] = "v2"
    elif name == "sec":
        r = next(x for x in tex if x["sec"] == "IV.C")
        r["sec"] = "IV.D"
    elif name == "num":
        r = next(x for x in tex if x.get("num"))
        r["num"] = r["num"].replace("1", "2") if "1" in r["num"] else r["num"] + "0"
    elif name == "words":
        r = next(x for x in tex if x.get("words"))
        r["words"] = r["words"] + ["unstable in exactly two modes"]
    elif name == "pages":
        r = next(x for x in tex if x["ver"] == "v2" and x["sec"] == "IV.C")
        r["pages"] = [1, 1]
    elif name == "pdf":
        r = next(x for x in recs if x["kind"] == "pdf")
        q = r["quote"]
        r["quote"] = q[:3] + ("Q" if q[3] != "Q" else "R") + q[4:]
    elif name == "lacks":
        a = next(x for x in recs if x["kind"] == "absent" and x["scope"] == "paper")
        a["terms"] = a["terms"] + ["unique unstable mode"]  # present in IV.A
    elif name == "control":
        a = next(x for x in recs if x["kind"] == "absent")
        a["controls"] = a["controls"] + [{"term": "a phrase that the paper does not contain", "sec": "IV.A"}]
    elif name == "pdfnum":
        r = next(x for x in tex if x.get("num", "").startswith("Eq.") and x["ver"] == "v2" and x["rel"] == "after")
        r["pages"] = [1, 1]  # the printed equation number is not on page 1
    elif name == "unlisted":
        expected_list.pop()  # a file of src/ or meta/ is no longer listed
    elif name == "external":
        data["external"]["bg25_tex"]["sha256"] = "0" * 64
    elif name == "sha":
        h, p = expected_list[0]
        expected_list[0] = (("0" if h[0] != "0" else "1") + h[1:], p)
    else:
        sys.exit(f"unknown mutation {name}")


def main(argv):
    mut = None
    show_pages = False
    where = None
    for a in argv:
        if a.startswith("--mutate="):
            mut = a.split("=", 1)[1]
        elif a == "--pages":
            show_pages = True
        elif a.startswith("--where="):
            where = a.split("=", 1)[1]
        else:
            sys.exit(f"unknown argument {a}")
    data = json.loads((HERE / "quotes.json").read_text(encoding="utf-8"))
    rep = Report()
    srcs = {}

    def S(ver):
        if ver not in srcs:
            srcs[ver] = Source(ver)
        return srcs[ver]

    if where:
        term, _, ver = where.partition(",")
        s = S(ver or "v2")
        t = collapse(term.lower())
        i = s.norm.find(t)
        while i >= 0:
            print(sec_at(s.norm_idx[i], s.heads, s.abstract), repr(s.norm[max(0, i - 40):i + len(t) + 40]))
            i = s.norm.find(t, i + 1)
        return 0

    # sha table
    expected_list = []
    for line in (HERE / "sha256sums.txt").read_text().splitlines():
        h, p = line.split(None, 1)
        expected_list.append((h, p.strip()))
    if mut:
        mutate(mut, data, expected_list)

    if show_pages:
        out = {}
        for r in data["records"]:
            if r["kind"] not in ("tex", "pdf") or not SRC[r["ver"]]["pdf"]:
                continue
            pages = S(r["ver"]).pdf_pages()
            win = None
            if r["kind"] == "pdf":
                q = unicodedata.normalize("NFC", collapse(r["quote"]))
                hit = [i + 1 for i, pg in enumerate(pages) if q in unicodedata.normalize("NFC", collapse(pg))]
                win = [hit[0], hit[0]] if hit else None
            else:
                runs = tex_free_runs(r["quote"])
                for span in (0, 1):  # shortest window first
                    for a in range(len(pages) - span):
                        hay = squash("\n".join(pages[a:a + span + 1]))
                        if win is None and runs and all(squash(x) in hay for x in runs):
                            win = [a + 1, a + span + 1]
            print(r["id"], r["ver"], "pages", win)
            if win and r["kind"] == "tex":
                out[r["id"]] = win
        (HERE / "pages.json").write_text(json.dumps(out, indent=0) + "\n")
        return 0

    # C1-C6
    for r in data["records"]:
        kind = r["kind"]
        if kind == "tex":
            s = S(r["ver"])
            q = collapse(r["quote"])
            occ = []
            i = s.col.find(q)
            while i >= 0:
                occ.append(i)
                i = s.col.find(q, i + 1)
            live = []
            for i in occ:
                span = [s.col_idx[j] for j in range(i, i + len(q))]
                in_comment = any(s.mask[p] for p in span)
                live.append((i, span[0], span[-1], in_comment))
            good = [o for o in live if not o[3]]
            ok = bool(good)
            where_txt = "text" if good else ("only in % comment" if live else "not found")
            rep.check(ok, "C1", r["id"], f"{r['ver']} occurrences {len(live)} ({where_txt})")
            if not ok:
                continue
            _, p0, p1, _ = good[0]
            got = sec_at(p0, s.heads, s.abstract)
            rep.check(got == r["sec"], "C2", r["id"], f"sec computed {got!r} stated {r['sec']!r}")
            if r.get("words") is not None:
                miss = [w for w in r["words"] if w not in r["quote"]]
                rep.check(not miss, "C5", r["id"], f"status words {r['words']} missing {miss}")
            if r.get("label"):
                info = s.envs.get(r["label"])
                if info is None:
                    rep.check(False, "C3", r["id"], f"label {r['label']} not found in TeX")
                else:
                    num = printed(info)
                    rel = r["rel"]
                    if rel == "after":
                        rel_ok = info["end"] <= p0 and p0 - info["end"] <= WINDOW
                    elif rel == "before":
                        rel_ok = p1 <= info["start"] and info["start"] - p1 <= WINDOW
                    elif rel == "in":
                        rel_ok = info["start"] <= p0 and p1 <= info["end"]
                    elif rel == "ref":
                        rel_ok = re.search(r"\\ref\{[^}]*\b" + re.escape(r["label"]) + r"\b[^}]*\}", r["quote"]) is not None
                    elif rel == "text":
                        rel_ok = num in r["quote"]
                    else:
                        rel_ok = False
                    rep.check(num == r["num"] and rel_ok, "C3", r["id"],
                              f"{r['label']} computed {num!r} stated {r['num']!r} rel {rel} {'ok' if rel_ok else 'FAILS'}")
                    pages = S(r["ver"]).pdf_pages() if SRC[r["ver"]]["pdf"] else None
                    if pages is False:
                        rep.skipped_pdf = True
                    elif pages:
                        a, b = r["pages"]
                        hay = "\n".join(pages[a - 1:b])
                        strict = rel in ("before", "after", "in")
                        if info["kind"] == "eq":
                            pat = (r"\(%d\)\s*(\n|$)" if strict else r"\(%d\)") % info["n"]
                        elif info["kind"] == "fig":
                            pat = r"(FIG|Fig)\. %d\b" % info["n"]
                        else:
                            pat = r"Lemma %d\b" % info["n"]
                        rep.check(re.search(pat, hay) is not None, "C3", r["id"], f"{num} printed on pages {a}-{b}")
            if r.get("pdf") is False:
                print(f"SKIP C4  {r['id']:22s} math only, no TeX-free run to look for in the PDF text")
            elif SRC[r["ver"]]["pdf"]:
                pages = S(r["ver"]).pdf_pages()
                if pages is False:
                    rep.skipped_pdf = True
                else:
                    a, b = r["pages"]
                    hay = squash("\n".join(pages[a - 1:b]))
                    runs = tex_free_runs(r["quote"])
                    miss = [x for x in runs if squash(x) not in hay]
                    rep.check(bool(runs) and not miss, "C4", r["id"],
                              f"{len(runs)} runs on pages {a}-{b}, missing {len(miss)}" + (f": {miss[0][:50]!r}" if miss else ""))
        elif kind == "pdf":
            s = S(r["ver"])
            pages = s.pdf_pages()
            if pages is False:
                rep.skipped_pdf = True
                continue
            pg = unicodedata.normalize("NFC", collapse(pages[r["page"] - 1]))
            q = unicodedata.normalize("NFC", collapse(r["quote"]))
            in_pdf = q in pg
            in_tex = q in s.col
            rep.check(in_pdf and not in_tex, "C6", r["id"], f"{r['ver']} p.{r['page']} in PDF {in_pdf}, in TeX {in_tex}")
        elif kind == "absent":
            for ver in r["vers"]:
                s = S(ver)
                secs = None if r["scope"] == "paper" else r["secs"]
                for term in r["terms"]:
                    t = collapse(term.lower())
                    hits = []
                    i = s.norm.find(t)
                    while i >= 0:
                        sc = sec_at(s.norm_idx[i], s.heads, s.abstract)
                        if secs is None or sc in secs:
                            hits.append(sc)
                        i = s.norm.find(t, i + 1)
                    pdf_hits = None
                    if r["scope"] == "paper" and SRC[ver]["pdf"]:
                        pages = s.pdf_pages()
                        if pages is False:
                            rep.skipped_pdf = True
                        else:
                            joined = "\n".join(pages)
                            cut = [m.start() for m in re.finditer(r"(?m)^\[1\] ", joined)]
                            body = joined[:cut[-1]] if cut else joined  # the reference list is not the paper's claims
                            pdf_hits = squash(body).count(squash(term))
                            if not cut:
                                rep.check(False, "C7", r["id"], "reference list start '[1] ' not found in PDF text")
                    ok = not hits and not pdf_hits
                    rep.check(ok, "C7", r["id"], f"{ver} lacks {term!r}: TeX hits {hits or 0}" +
                              ("" if pdf_hits is None else f", PDF body hits {pdf_hits}"))
                for c in r["controls"]:
                    t = collapse(c["term"].lower())
                    hits = []
                    i = s.norm.find(t)
                    while i >= 0:
                        hits.append(sec_at(s.norm_idx[i], s.heads, s.abstract))
                        i = s.norm.find(t, i + 1)
                    rep.check(c["sec"] in hits, "C7", r["id"], f"{ver} control {c['term']!r} in {c['sec']}: sections {hits}")
        else:
            rep.check(False, "C0", r.get("id", "?"), f"unknown kind {kind}")

    # C8 hashes
    listed = set()
    for h, p in expected_list:
        f = HERE / p
        listed.add(str(Path(p)))
        got = sha_file(f) if f.exists() else "missing"
        rep.check(got == h, "C8", p, f"sha256 {h[:12]}... {'ok' if got == h else 'got ' + got[:12]}")
    on_disk = {str(p.relative_to(HERE)) for d in ("src", "meta") for p in (HERE / d).rglob("*") if p.is_file()}
    extra = sorted(on_disk - listed)
    rep.check(not extra, "C8", "files listed", f"unlisted files {extra[:3]}")
    for key, ext in data["external"].items():
        f = HERE / ext["path"]
        got = sha_file(f) if f.exists() else "missing"
        rep.check(got == ext["sha256"], "C8", key, f"external sha256 {ext['sha256'][:12]}... {'ok' if got == ext['sha256'] else 'got ' + got[:12]}")

    print(f"RESULT {rep.n} checks, {rep.fail} failed" + (" (mutation " + mut + ")" if mut else ""))
    if rep.fail:
        return 1
    if rep.skipped_pdf:
        print("PDF text unavailable: C3/C4/C6 PDF parts skipped")
        return 3
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
