"""check_quotes.py: each quote row of quotes.tsv names a PDF page (or file) and anchors that must occur on it.

Run from the I414-mac folder:
  uv run --no-project --with pypdf python -I scripts/check_quotes.py [--mutate=NAME]
The PDFs and the Data Mine file are data: they are hashed and their text read, nothing in them is run.
They are not in git; downloads.tsv lists URL and sha256 (scripts/fetch.sh downloads them).
Checks: S<n> the sha256 of each downloaded file; Q<id> every anchor of row <id> occurs on the stated page.
Whitespace, combining marks and ligatures are removed from page and anchor before the match (NFKC).
Exit 1 when any check fails.  MUTATE names: wrong_page (every PDF row is looked up one page later),
anchor (every anchor gets a trailing 'Q'), hash (every expected sha256 gets its first digit changed)."""
import hashlib
import os
import sys
import unicodedata

from pypdf import PdfReader

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATHS = {"hoffman1992": "papers/hoffman1992/paper.pdf", "bbbl2001": "papers/bbbl2001/paper.pdf",
         "bbv2009": "papers/bw0907/paper.pdf", "datamine_mzvlow": "papers/datamine/mzvlow.h",
         "datamine_hexc": "papers/datamine/hexc.h"}
mutate = None
for a in sys.argv[1:]:
    if a.startswith("--mutate="):
        mutate = a.split("=", 1)[1]


def norm(s):
    s = unicodedata.normalize("NFKC", s).replace("−", "-").replace("ˆ", "^")
    return "".join(ch for ch in s if not ch.isspace() and not unicodedata.category(ch).startswith("M"))


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


fails, n = [], 0
expected = {}
for ln in open(os.path.join(ROOT, "downloads.tsv")):
    name, url, digest = ln.rstrip("\n").split("\t")
    expected[name] = digest
for name, path in PATHS.items():
    n += 1
    want = expected[name]
    if mutate == "hash":
        want = ("0" if want[0] != "0" else "1") + want[1:]
    ok = sha(os.path.join(ROOT, path)) == want
    print(f"S {name:16s} {'pass' if ok else 'FAIL'}")
    if not ok:
        fails.append("S:" + name)

cache = {}


def page_text(name, p):
    if name not in cache:
        r = PdfReader(os.path.join(ROOT, PATHS[name]))
        cache[name] = [norm(pg.extract_text() or "") for pg in r.pages]
    return cache[name][p - 1]


rows = [ln.rstrip("\n").split("\t") for ln in open(os.path.join(ROOT, "quotes.tsv"))][1:]
for qid, name, page, cite, anchors, via, statement in rows:
    n += 1
    page = int(page)
    if name.startswith("datamine"):
        with open(os.path.join(ROOT, PATHS[name]), encoding="utf-8", errors="replace") as f:
            text = norm(f.read())
    else:
        text = page_text(name, page + 1 if mutate == "wrong_page" else page)
    miss = []
    for a in anchors.split(" || "):
        a = a.strip() + ("Q" if mutate == "anchor" else "")
        if norm(a) not in text:
            miss.append(a)
    print(f"Q {qid:4s} {cite:58s} {'pass' if not miss else 'FAIL ' + repr(miss)}")
    if miss:
        fails.append("Q:" + qid)
print(f"checks {n}  failed {len(fails)}  mutate={mutate}")
if mutate:
    print("fired on:", " ".join(fails) if fails else "(none)")
sys.exit(1 if fails else 0)
