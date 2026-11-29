"""Writes the check/control table of the #428 note from the script's MUTATIONS table and dev/check_table.md.
Usage: python3 make_note_tables.py <script.py> <check_table.md>"""
import ast, re, sys

script, table = sys.argv[1:3]
tree = ast.parse(open(script).read())
muts = None
for node in tree.body:
    if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", "") == "MUTATIONS":
        muts = ast.literal_eval(node.value)
assert muts and len(muts) == 30, len(muts)

rows = []
for line in open(table):
    m = re.match(r"\| (.*?) \| (.*) \|$", line.rstrip("\n"))
    if m:
        names = re.findall(r"`(\w+)`", m.group(1))
        rows.append((names, m.group(1), m.group(2)))

covered = {n for names, _, _ in rows for n in names}
fired = {c for v in muts.values() for c in v[0]}
assert fired <= covered, fired - covered
print("| check | what it tests | controls (`--mutate=`) that fire it |")
print("|---|---|---|")
for names, label, desc in rows:
    ctl = [k for k, v in muts.items() if set(v[0]) & set(names)]
    print(f"| {label} | {desc} | {', '.join('`' + c + '`' for c in ctl) or 'none'} |")
print()
print("| control | the change | checks that fail |")
print("|---|---|---|")
for k, v in muts.items():
    print(f"| `{k}` | {v[1]} | {', '.join('`' + c + '`' for c in v[0])} |")
