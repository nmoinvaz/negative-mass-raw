#!/usr/bin/env python3
"""Equation numbers of an arXiv article-style TeX source (no amsmath, continuous numbering): one per equation and per eqnarray row without \\nonumber.
usage: eqnum.py file.tex [label ...]  -> label<TAB>number"""
import re, sys
src = open(sys.argv[1], errors="replace").read()
src = re.sub(r"(?<!\\)%.*", "", src)
macros = dict(re.findall(r"\\newcommand\{\\(be|ee|bea|eea)\}\{(\\begin\{[a-z]+\}|\\end\{[a-z]+\}) ?\}", src))
for k, v in macros.items():
    src = src.replace("\\" + k + " ", v + " ").replace("\\" + k + "\n", v + "\n")
n, lab = 0, {}
for m in re.finditer(r"\\begin\{(equation|eqnarray)\}(.*?)\\end\{\1\}", src, re.S):
    kind, body = m.groups()
    rows = [body] if kind == "equation" else re.split(r"\\\\(?!\[)", body)
    for row in rows:
        if kind == "eqnarray" and not row.strip():
            continue
        if "\\nonumber" in row and "\\label" not in row:
            continue
        n += 1
        for l in re.findall(r"\\label\{([^}]*)\}", row):
            lab[l] = n
print("total", n, file=sys.stderr)
for l in (sys.argv[2:] or lab):
    print(f"{l}\t{lab.get(l)}")
