"""Extract the text of a downloaded PDF, one file per page, and print the page count and character counts.
Usage: uv run --no-project --with pypdf python -I extract_text.py <paper.pdf> <outdir>   (the PDF is data; nothing in it is run)"""
import os
import sys

from pypdf import PdfReader

pdf, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
r = PdfReader(pdf)
print("pages", len(r.pages), "meta", {k: str(v)[:80] for k, v in (r.metadata or {}).items()})
for i, p in enumerate(r.pages, 1):
    t = p.extract_text() or ""
    with open(os.path.join(out, f"p{i:02d}.txt"), "w", encoding="utf-8") as f:
        f.write(t)
    print(i, len(t))
