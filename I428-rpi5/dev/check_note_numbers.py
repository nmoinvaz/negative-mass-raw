"""Every number quoted in conical_closure_eta0_ind2.md sec. 1-4 must occur in the stdout of record. Usage: output.txt"""
import sys
out = open(sys.argv[1]).read()
need = """-388/3|10625/27|-5924111/3888|1284356971/209952|-10932424882493/453496320|61163115475464761/653034700800
-4/3|47/27|-45401/3888|18248879/209952|-44/9|-1/27|-3/4|-220/3|-154/3|-25/48
-3712/125|3641344/53125|-327076448/3453125|-288/3125|172672/1328125|-46361672/431640625
a_2 = 1/36|11/1296|-349/93312|-10307/11197440|a_2 = -23/12|9757/2592|-10534603/1119744|7029969277/268738560
1024/25, 8704/125, 13312/125, 18944/125, 1024/5, 6656/25|{2/5: 1, 0: 3}|64*B**3*(5*B - 2)|-8192*C**3
(6, eta**2*(2 - 5*eta))|(30*eta**2, 2*eta**6)|a_1 = 3/2|a_1 = -2/3|a_2 = 3/7
at #349's m = 3|at #349's m = 5|at #349's m = 6|at #349's m = 10|first known here at m = 3|first known here at m = 6
below eta^10 (K = 12) and eta^13 (K = 15)|below eta^12 (K = 12) and eta^15 (K = 15)|below eta^14 (K = 12) and eta^17 (K = 15)
below eta^11 (K = 14) and eta^15 (K = 18)|below eta^15 (K = 14) and eta^19 (K = 18)|below eta^17 (K = 14) and eta^21 (K = 18)
2.33e-7|3.57e-19|1.53e-12|6.25e-18|9.47e-11|9.47e-23|1.0e-12|9.99e-21|checks: 23 passed, 0 failed []|controls: 30 of 30 fired as declared
Op eta^2..8: True|Om eta^0..8: True|h eta^2..12: True|S11 eta^-2..8: True|Op eta^6..10: True|Om eta^2..10: True|h eta^4..16: True""".replace("\n", "|").split("|")
miss = [n for n in need if n not in out]
print(f"{len(need) - len(miss)} of {len(need)} quoted strings found")
for m in miss: print("MISSING:", m)
sys.exit(1 if miss else 0)
