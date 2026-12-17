"""Compare the four bibitems added to Paper III (#24) with the stored arXiv, INSPIRE and Crossref records.

    python3 -I compare_refs.py [--tex PATH] [--mutate=volume|title|author|year]

Reads lookup/ (written by lookup.sh) and the \\bibitem entries of Paper III's main.tex. For each key it compares
volume, article number, year, title (case, hyphens and accents ignored) and author family names. A reference passes
when INSPIRE and Crossref agree with the entry; for the title the publisher's (Crossref) is the authority, and an
INSPIRE title that is the arXiv title is reported, not failed (the rule of #49). The thesis has no DOI: its title, author and year are compared with
INSPIRE and with the Milan repository's handle page.
Exit 1 if any comparison fails. With --mutate the entry is broken first and exit 1 means the check fired.
"""
import argparse
import json
import re
import sys
import unicodedata
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
LK = HERE / "lookup"
DEFAULT_TEX = Path.home() / "Source/negative-mass-i24/paper/3-wormhole-largeD/main.tex"

# key -> (arXiv id, Crossref file, INSPIRE file)
WORKS = {
    "GGS2009c": ("0906.0420", "crossref_GGS09c.json", "inspire_0906.0420.json"),
    "CPS2020": ("1911.13103", "crossref_CPS20.json", "inspire_1911.13103.json"),
    "DFKKR2013": ("1309.2448", "crossref_Dz13.json", "inspire_1309.2448.json"),
}


def norm(s):
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = s.replace("\\'", "").replace("\\", "").replace("{", "").replace("}", "")
    return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()


def bibitem(tex, key):
    m = re.search(r"\\bibitem\{%s\}(.*?)(?=\\bibitem|\\end\{thebibliography\})" % key, tex, flags=re.S)
    return " ".join(m.group(1).split()) if m else None


def parse_entry(text):
    """authors, title, volume, article, year from a Phys. Rev. D style entry"""
    au, rest = text.split(", ``", 1)
    title, rest = rest.split(",''", 1)
    vol = re.search(r"\\textbf\{(\d+)\}", rest)
    art = re.search(r"\\textbf\{\d+\}, (\d+)", rest)
    year = re.search(r"\((\d{4})\)", rest)
    families = [a.strip().split()[-1] for a in re.split(r",| and ", au) if a.strip()]
    return dict(families=families, title=title, vol=vol.group(1) if vol else None,
                art=art.group(1) if art else None, year=year.group(1) if year else None)


def mutate(e, how):
    e = dict(e)
    if how == "volume":
        e["vol"] = str(int(e["vol"]) + 1)
    elif how == "title":
        e["title"] = e["title"].replace("wormholes", "black holes", 1)
    elif how == "author":
        e["families"] = e["families"][:-1] + ["Smith"]
    elif how == "year":
        e["year"] = str(int(e["year"]) + 1)
    return e


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tex", default=str(DEFAULT_TEX))
    ap.add_argument("--mutate", default=None)
    args = ap.parse_args()
    tex = Path(args.tex).read_text(encoding="utf-8")
    fail = 0
    print(f"# compare_refs.py, tex {args.tex}, mutation {args.mutate}")
    for key, (aid, cr_f, in_f) in WORKS.items():
        raw = bibitem(tex, key)
        if raw is None:
            print(f"{key}: no bibitem"); fail += 1; continue
        e = parse_entry(raw)
        if args.mutate:
            e = mutate(e, args.mutate)
        cr = json.loads((LK / cr_f).read_text())["message"]
        ins = json.loads((LK / in_f).read_text())["metadata"]
        pi = ins["publication_info"][0]
        ns = {"a": "http://www.w3.org/2005/Atom"}
        ax = ET.parse(LK / f"arxiv_{aid}.xml").getroot().find("a:entry", ns)
        ax_title = " ".join(ax.find("a:title", ns).text.split())
        rows = {
            "volume": (e["vol"], cr["volume"], pi["journal_volume"]),
            "article": (e["art"], cr.get("article-number") or cr.get("page"), pi["artid"]),
            "year": (e["year"], str(cr["issued"]["date-parts"][0][0]), str(pi["year"])),
            "title": (norm(e["title"]), norm(cr["title"][0]), norm(ins["titles"][0]["title"])),
            "authors": (" ".join(map(norm, e["families"])), " ".join(norm(a["family"]) for a in cr["author"]),
                        " ".join(norm(a["full_name"].split(",")[0]) for a in ins["authors"])),
        }
        print(f"{key}  arXiv:{aid}  INSPIRE {ins['control_number']}  Crossref {cr['DOI']}")
        for what, (mine, c, i) in rows.items():
            ok = mine == c == i
            note = ""
            if what == "title" and mine == c and mine != i:
                ok, note = True, "  (publisher's title; INSPIRE holds the arXiv title)"
            print(f"  {what:8s} {'ok  ' if ok else 'FAIL'} entry={mine!r} crossref={c!r} inspire={i!r}{note}")
            fail += 0 if ok else 1
        print(f"  arXiv title: {ax_title!r} ({'same as entry' if norm(ax_title) == norm(e['title']) else 'differs from entry'})")
    # the thesis: no DOI
    raw = bibitem(tex, "Cremona2021")
    if raw is None:
        print("Cremona2021: no bibitem"); fail += 1
    else:
        m = re.match(r"F\. (\w+), ``(.*?),''.*?\((\d{4})\)", raw)
        fam, title, year = m.group(1), m.group(2), m.group(3)
        if args.mutate == "title":
            title = title.replace("linear", "nonlinear")
        if args.mutate == "year":
            year = str(int(year) + 1)
        if args.mutate == "author":
            fam = "Smith"
        ins = json.loads((LK / "inspire_thesis_1852143.json").read_text())["metadata"]
        page = (LK / "unimi_handle_2434_820071.html").read_text(errors="replace")
        pt = re.search(r'DC.title" content="([^"]*)"', page).group(1)
        pa = re.search(r'citation_author" content="([^"]*)"', page).group(1)
        pd = re.search(r'citation_date" content="(\d{4})', page).group(1)
        print(f"Cremona2021  INSPIRE {ins['control_number']}  handle 2434/820071  type {ins['document_type']}"
              f"  institution {ins['thesis_info']['institutions'][0]['name']}")
        for what, mine, i, h in [("title", norm(title), norm(ins["titles"][0]["title"]), norm(pt)),
                                 ("author", norm(fam), norm(ins["authors"][0]["full_name"].split(",")[0]), norm(pa.split(",")[0])),
                                 ("year", year, ins["thesis_info"]["date"], pd)]:
            ok = mine == i == h
            print(f"  {what:8s} {'ok  ' if ok else 'FAIL'} entry={mine!r} inspire={i!r} handle={h!r}")
            fail += 0 if ok else 1
    print("RESULT", "FAIL" if fail else "PASS", f"({fail} failed comparisons)")
    return 1 if fail else 0


if __name__ == "__main__":
    sys.exit(main())
