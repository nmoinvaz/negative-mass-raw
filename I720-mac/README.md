# I720-mac: the 24 realizations at (5, 1000) and (6, 1000), base, on Accelerate (floor-run, one thread each)

Machine: macbook-air-m5.lan, Darwin arm64. Issue: https://github.com/nmoinvaz/negative-mass/issues/720.
Code: branch wip/i720-floor-blas, commit 4545d8e, script phase2/nonradial/taylor_drift_i720_mac.sh.
Crate binary taylor_polar sha256 b8ee924f186ab6d8a28fe687fac4f22912c92555737d19c98c50585461ee2bf3. Inputs: I271-negative-mass-sprite2/{crate_star_steps.jsonl,crate_jtable_l5.jsonl,crate_jtable_l6.jsonl}.
Folders: acc_l5/ and acc_l6/ hold cplanes_l{l}_g1000_base.json, floor_l{l}_g1000_base_e0..23.jsonl and the sidecar floor_..._e<e>.blas.json of each;
logs/ the per-job logs; blas_info.json the BLAS this process loaded.
