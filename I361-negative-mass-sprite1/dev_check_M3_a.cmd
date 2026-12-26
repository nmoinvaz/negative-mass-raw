CLD /home/sprite/cld360 at 4a0f3829b; cmd check M 3 r1 0.2 rtol 1e-12 mutate []
zero refinement: corrected residual norms [4.6560141962322064e-07, 1.9618861952630626e-07, 3.6095206542450087e-07] [20 s]
omega1 -23.708935; dx [15.421331 -6.203059  4.771474 -0.793836]; deflation history [892913.757568543, 7.734518679088973e-08, 1.7980870905311774e-08, 8.230209974719085e-10] [47 s]
PASS  K1 omega_1 (CLD's -23.709 / -24.1485)  omega1 -23.708935, target -23.709, tol 0.0005
   root it 0: 2.000000000000 step +6.97e-03 [52 s]
   root it 1: 2.006973736087 step -1.69e-04 [58 s]
   root it 2: 2.006804561573 step -1.02e-07 [63 s]
   root it 3: 2.006804459387 step +2.88e-10 [69 s]
PASS  K2 lambda* and lambda_1 (CLD's 2.006804 / 3.0797)  lambda* 2.006804460 (target 2.006804, tol 1e-05); lambda_1 3.079668 (target 3.0797, tol 0.001); ell.J_e -1.72e-05 vs ell.J_el -6.53e+04
PASS  K3 theta-shift mode lambda_1(0) = 0  lambda_1(0) -5.616e-07 (tolerance 1e-3); Schur singular values [5010.229914876983, 1.51052772284217e-06]
   root it 0: 0.000000000000 step +5.47e-10 [165 s]
PASS  P1 boost: zero at 0 and mu_1 = 0  mu_0 5.474e-10, mu_1 1.231e-07 (tolerance 1e-4); ell.J_e 1.40e-06 vs ell.J_el 2.40e+03
   root it 0: -0.950000000000 step -1.43e-02 [244 s]
   root it 1: -0.964312175849 step -8.40e-04 [250 s]
   root it 2: -0.965151738384 step -2.76e-06 [255 s]
   root it 3: -0.965154501398 step -2.55e-09 [261 s]
   root it 4: -0.965154503950 step -2.92e-09 [266 s]
PASS  K0 test field at eps = 0 against #34  #34 code zeros ['-0.9651545']; jets zero -0.9651545; boost zero 5.47e-10
check wall time 252 s, 52 jet passes (240 s) [272 s]
exit 0
