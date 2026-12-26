"""bitwise comparison of the digest lines (the existing plane tests' `digest <hex>` lines and the new tests' DIGEST lines) of two test logs"""
import re,sys
def lines(p):
    s=set()
    for l in open(p):
        l=l.strip()
        if re.search(r'digest [0-9a-f]{16}',l) or l.startswith('DIGEST '): s.add(l)
    return s
a,b=lines(sys.argv[1]),lines(sys.argv[2])
print(f"{sys.argv[1].split('/')[-1]}: {len(a)} digest lines; {sys.argv[2].split('/')[-1]}: {len(b)}; common {len(a&b)}; only in first {len(a-b)}; only in second {len(b-a)}")
for x in sorted(a-b)[:5]: print(" ONLY1",x[:150])
for x in sorted(b-a)[:5]: print(" ONLY2",x[:150])
sys.exit(1 if (a-b or b-a) else 0)
