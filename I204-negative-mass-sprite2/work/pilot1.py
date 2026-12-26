import sys,time,json
sys.path.insert(0,'/home/sprite/out204/work')
import og, select27
recs, main, floor, rising, small = select27.select("/home/sprite/raw204/r/I183-rpi5/dump_run_04a")
pts = rising + small
t=time.time()
for (fi,c) in pts:
    out=[]
    for pr in ("dd","qd"):
        r=og.run(fi,c,pr)[0]
        px=None
        if r["class"]=="FLOOR":
            x=r["deep"]["cpx"]; s=r["floor"]
            px=[(xx, xx*ss[1][0]) for xx,ss in zip(x,s)][-4:]
        sl=r["s_last"]; 
        fp= sl[0][0]/(r["x_last"]*sl[1][0]) if sl[1][0] else None
        out.append((r["class"],r["kind"],r["xstar"],r["bar"],r["steps"],round(fp,3) if fp else None,px))
    print(fi,c,out[0][:6],"|",out[1][:6], flush=True)
print(time.time()-t)
