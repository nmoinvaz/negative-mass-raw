#!/usr/bin/env python3
"""crude text layer of an arXiv PDF (flate streams, TJ/Tj operators); prints the text with spaces removed so printed equation numbers read as \\(NN\\).
usage: pdftext.py file.pdf > out.txt   (used to read the printed equation numbers of #312's sources; the numbers are searched for as \\((\\d+)\\\\))"""
import re, sys, zlib
d = open(sys.argv[1], 'rb').read(); txt = []
for m in re.finditer(rb'stream\r?\n(.*?)endstream', d, re.S):
    try: x = zlib.decompress(m.group(1))
    except Exception: continue
    out = []
    for t in re.findall(rb'\[(.*?)\]\s*TJ|\((.*?)\)\s*Tj', x, re.S):
        s = t[0] or t[1]
        out.append(b''.join(re.findall(rb'\(((?:\\.|[^\\)])*)\)', s)) if t[0] else s)
    txt.append(b' '.join(out))
print(b'\n'.join(txt).decode('latin1').replace(' ', ''))
