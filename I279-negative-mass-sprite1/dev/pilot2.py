import sys, os, time
sys.dont_write_bytecode=True
sys.path.insert(0, os.path.expanduser('~/w279/notes/black_universe'))
import numpy as np
sys.argv=[sys.argv[0], "--cache="+os.path.expanduser("~/out279/dev/cache_pilot")]+sys.argv[1:]
import late_growth as lg
name=sys.argv[2]; hl=[float(x) for x in sys.argv[3:]]
for h in hl:
    t0=time.time()
    c=lg.run_case(name,h)
    print(name,h,"total",time.time()-t0,flush=True)
