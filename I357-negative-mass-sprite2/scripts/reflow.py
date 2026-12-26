import re,sys
W=118
def reflow(path, start_marker=None):
    lines=open(path).read().split('\n')
    out=[]; i=0
    pat=re.compile(r'^(\s*)(//[/!])( ?)(.*)$')
    while i<len(lines):
        m=pat.match(lines[i])
        if not m:
            out.append(lines[i]); i+=1; continue
        ind,mark=m.group(1),m.group(2)
        block=[]
        while i<len(lines):
            mm=pat.match(lines[i])
            if not mm or mm.group(1)!=ind or mm.group(2)!=mark: break
            block.append(mm.group(4)); i+=1
        # paragraphs
        paras=[]; cur=[]
        def flush():
            nonlocal cur
            if cur: paras.append(cur); cur=[]
        for t in block:
            s=t.strip()
            if s.startswith('# '):
                flush(); paras.append([t]); continue
            if s=='' :
                flush(); paras.append(None)
            elif re.match(r'^(\*|-|\d+\.)\s',s) or re.match(r'^\| ',s) or s.startswith('```') or t.startswith('    '):
                flush(); cur=[t]
            elif cur and (re.match(r'^(\*|-)\s',cur[0].strip())) and not t.startswith('  ') and False:
                cur.append(t)
            else:
                cur.append(t)
        flush()
        prefix=ind+mark+' '
        for p in paras:
            if p is None:
                out.append(ind+mark); continue
            first=p[0]
            bullet=re.match(r'^(\s*(?:\*|-|\d+\.)\s+)',first)
            lead=bullet.group(1) if bullet else ''
            code=first.strip().startswith('# ') or bool(re.match(r'^\| ',first.strip())) or first.strip().startswith('```') or first.startswith('    ')
            if code:
                for t in p: out.append((prefix+t).rstrip())
                continue
            text=' '.join(t.strip() for t in p)
            cont=' '*len(lead)
            words=text.split(' ')
            buf=prefix
            n=0
            for w in words:
                if n>0 and len(buf)+1+len(w)>W:
                    out.append(buf.rstrip()); buf=prefix+cont+w
                else:
                    buf=buf+('' if n==0 else ' ')+w
                n+=1
            out.append(buf.rstrip())
    open(path,'w').write('\n'.join(out))
for p in sys.argv[1:]: reflow(p)
