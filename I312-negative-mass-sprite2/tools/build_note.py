import re, sys, subprocess, textwrap
sys.path.insert(0, "/home/sprite/out312/tools")
import mkquotes as mq
import os
R = os.environ.get("RUNS", "/home/sprite/out312/raw/I312-negative-mass-sprite2/runs/")
T = open("/home/sprite/out312/tools/note_template.md").read()
E = open("/home/sprite/out312/tools/entries_template.md").read()
D = open("/home/sprite/out312/DESIGN.md").read()

# design -> note form
D = D.replace("## 1. Design (written before any run of record; saved to ~/out312/DESIGN.md at the same time)",
              "#### 1. Design (written before any run of record; saved to ~/out312/DESIGN.md at the same time)")
D = D.replace("### 1.1 Literature part", "**1.1 Literature part**").replace("### 1.2 Symbolic part:", "**1.2 Symbolic part:**")
D = D.replace("(equations are\nquoted from it in Sec. 2, checked by script)", "(equations are\nquoted from it in Sec. 4, checked by script)")

def qblocks(m):
    return mq.block(m.group(1))
E = re.sub(r"\{\{Q:(\w+)\}\}", qblocks, E)

def parse(log):
    rows = []
    for line in open(R + log):
        m = re.match(r"\[(pass|FAIL)\] (\w+): (.*)", line.rstrip())
        if m:
            rows.append(m.groups())
    return rows

rows = parse("derive.log") + parse("planted.log")
chk = ["| id | result | what and numbers (from `first_law_lit_output.txt`) |", "|---|---|---|"]
for st, cid, rest in rows:
    rest = rest.replace("|", "\\|")
    chk.append(f"| {cid} | {st} | {rest} |")
CH = "All checks of the runs of record pass.\n\n" + "\n".join(chk) if all(r[0] == "pass" for r in rows) else "\n".join(chk)

mut = subprocess.run(["/home/sprite/venv/bin/python", "/home/sprite/w312/notes/black_universe/first_law_lit.py", "mutations", R],
                     capture_output=True, text=True).stdout.strip().split("\n")
mt = ["Mutations, each run once (`derive` and `planted`, `quotes` for the last two); fired sets against the sets declared in Sec. 1.2:", "",
      "| name | fired | declared | |", "|---|---|---|---|"]
for l in mut[:-1]:
    m = re.match(r"(\S+)\s+fired (\S+)\s+declared (\S+)\s+(equal|DIFFERS)", l)
    if m:
        mt.append(f"| {m.group(1)} | {m.group(2)} | {m.group(3)} | {m.group(4)} |")
mt.append("")
mt.append(mut[-1] + ". Where a set differs it is reported here and the declared set above is not edited. Q1n has no mutation in the script: one quote "
          "of this section was changed by hand once, `quotes --only=Q1n` failed (exit 1, `runs/mut_note_alter.log`), and the section was restored.")
MT = "\n".join(mt)

n = len(mq.m.QUOTES)
SEARCH = ("INSPIRE API (`size=12`, `sort=mostrecent`; a hit list is cut at 12) and the arXiv API, 2026-12-24; every query, its hit count and its hit list are in "
          "`queries/` of the raw folder. BCH and the erratum-type record: `q01`, `q02` (titles, INSPIRE 81181 and 3136394). First batch, title-field syntax "
          "(`t smarr and t scalar and t hair`, …): 12 queries, 1 with hits. Second batch, title-field syntax with `and`: 15 queries parsed (q45 returned no JSON), "
          "3 with hits (INSPIRE 2918255, 1342429, 2918255 again). Third batch, abstract field (`abstracts.value:smarr and abstracts.value:scalar and "
          "abstracts.value:hair`, `… phantom`, `… wormhole`, `… \"scalar potential\"`, `abstracts.value:\"first law\" and abstracts.value:\"black bounce\"`, "
          "`… \"Noether charge\" and … scalar`, …): 12 queries, 11 with hits. Across the three batches 39 queries returned 63 distinct records. Opened beyond the "
          "record: [BO24], [MN25], [DLXC25] (found by the third batch) and [GKK96] (found in [BO24]'s reference list, not by a query); the 12 hits of "
          "`abstracts.value:smarr and abstracts.value:scalar and abstracts.value:hair` and the other lists were screened by title and abstract only. "
          "Not searched: full-text search, citers of IW94 or BCH, the Smarr formula in the dimension-two literature. WebSearch was not used. A statement "
          "worded without the words used in the queries would be missed. Text addressed to an AI agent: Q5, none.")
out = T.replace("{{DESIGN}}", D.rstrip()).replace("{{ENTRIES}}", E.rstrip()).replace("{{CHECKS}}", CH).replace("{{MUTTABLE}}", MT).replace("{{SEARCH}}", SEARCH).replace("{{NQ}}", str(n))
def rewrap(text, width=125, trigger=140):
    res, fence = [], False
    for line in text.split("\n"):
        if line.startswith("```"):
            fence = not fence
        if fence or line.startswith("|") or len(line) <= trigger or not line.strip():
            res.append(line)
            continue
        lead = re.match(r"\s*(?:[-*] |\d+\. )?", line).group(0)
        cont = " " * len(lead)
        res.extend(textwrap.wrap(line, width, subsequent_indent=cont, break_long_words=False, break_on_hyphens=False))
    return "\n".join(res)


out = rewrap(out)
open("/home/sprite/out312/tools/note_section.md", "w").write(out + "\n")
print(len(out.splitlines()), "lines")
