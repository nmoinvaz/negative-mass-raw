import sys; sys.path.insert(0,'.')
import numpy as np, pulse_response_d6 as d6, pulse_response as pr
cache=sys.argv[1]
for rep in range(2):
    U=d6.unit_responses(5,cache)
    print("rep",rep,"lam_A %.6e lam_N %.6e Alin %.6f"%(U["lam_A"],U["lam_N"],U["Alin"]),flush=True)
