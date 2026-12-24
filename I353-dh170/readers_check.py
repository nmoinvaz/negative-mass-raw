"""#353: the readers of convergence_l{2,4,5,6}_output.txt in phase2/nonradial (taylor_polar.py stored_rows and
stored_block, l456_graph.py conv) give the same rows on the new outputs as on the old ones, the time T aside.
Usage: python3 -I readers_check.py NONRADIAL_DIR OLD_DIR NEW_DIR   (exit 1 on any difference or exception)"""
import ast, os, re, sys

NR, OLD, NEW = sys.argv[1:4]
sys.path.insert(0, NR)
import taylor_polar as t

src = open(os.path.join(NR, 'l456_graph.py')).read()
fn = next(n for n in ast.parse(src).body if isinstance(n, ast.FunctionDef) and n.name == 'conv')
ns = {'os': os, 're': re}
exec(ast.get_source_segment(src, fn), ns)


def read(d, l):
    t.HERE = ns['HERE'] = d
    hdr, rows = t.stored_block(l)
    rows = {g: {k: v for k, v in r.items() if k != 'T'} for g, r in rows.items()}
    return {'stored_rows': t.stored_rows(l), 'stored_block': (hdr, rows), 'conv': ns['conv'](l)}


bad = 0
for l in (2, 4, 5, 6):
    for label, d in (('old', OLD), ('new', NEW)):
        try:
            r = read(d, l)
        except Exception as e:
            print(f"l={l} {label}: {type(e).__name__}: {str(e)[:90]}")
            bad += 1
            break
        if label == 'old':
            ref = r
    else:
        for k in ref:
            same = ref[k] == r[k]
            bad += not same
            n = len(ref[k][1]) if k == 'stored_block' else len(ref[k])
            print(f"l={l} {k}: {n} rows, new == old: {same}" + ('' if same else '  DIFFERS'))
print(f"{bad} reader result(s) differ or failed")
sys.exit(1 if bad else 0)
