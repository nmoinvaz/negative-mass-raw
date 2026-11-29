# I299-win: [ST17]'s own pulse through #246's settled-mass chain at D = 5, 6 (#299)

Machine: surface-laptop-4 (Windows), runner `negative-mass-win-i285` (continuing), the i300 worktree
(`C:\Users\nathan\Source\negative-mass-i300`, `wip/i300-d5-finer` 71a543a; script by the coordinator). Issue:
https://github.com/nmoinvaz/negative-mass/issues/299.

## Method (coordinator, 2026-11-29, before the runs of record)

- [ST17] (arXiv:1706.02070, its Table I and (3.5)): the static Ellis wormhole (a0 = 1) plus a pulse in the *normal* field's momentum
  on Σ₊, δπ₊ = c₁ exp(−c₂(x⁺ − c₃)²), π₊ = r∂₊ψ, c₂ = 16, c₃ = 0.7, c₁ = 0.25 and 0.5; their ΔE/a0 = 0.15, 0.61 (n = 3), 0.38, 1.50
  (n = 4), and x⁻_H/a0 = 2.26, 1.66 (n = 3), 1.92, 1.46 (n = 4).
- : dψ/dx = k sx c₁ exp(−c₂(sx x − c₃)²)/r on this code's '+' ray (x⁺_ST = sx x, ψ_this = k ψ_ST), the ghost
  static as in dn, r by RK4 with both fields; #246's chain (K = 28) with level 1 W1 = 0.8 wide, not #246's 2.4: [ST17]'s horizons
  lie near x⁻ = 1 to 2, and 2.4 did not fit (Mac pilot).
- **Calibration ().** ΔE = c_D(M(x⁺_ST = 5) − M_static) on the data row, c_D = (D − 2)V_(D−2). No discrete (sx, k) in
  {1, 1/√2, √2} × {1, √2, 1/√2, 2, 1/2} reproduces all four ΔE within 5 % (the best is 34 % off at n = 4). Their ΔE grows faster
  with D than this code's for one k. So for each sx, k is fitted per n to their two ΔE (least squares in k²), and x⁻_H is the test.
  On the Mac, the fitted k are 1.52 and 1.84 (sx = 1), 1.67 and 1.90 (1/√2), 1.38 and 1.74 (√2). [ST17]'s printed A₄ is twice V₄
  (#246), so an n-dependent normalization in their (2.47) is plausible; it is not resolved here.
-  runs the calibration and then 36 chains: three sx, n = 3, 4, c₁ = 0.25, 0.5, h = 0.01, 0.005, 0.0025, into .
   prints the results. The Mac ran  once as a pilot, about 4 min, all at the chain's limit; its results were not read
  before this README.

## Criteria (declared now)

- Every chain ends with status cputime         unlimited
filesize        unlimited
datasize        unlimited
stacksize       7MB
coredumpsize    0kB
addressspace    unlimited
memorylocked    unlimited
maxproc         5333
descriptors     1048576 (or its error is reported).
- The issue's test: at the finest h, x⁻_H × sx within 5 % of [ST17]'s for all four cases, for some sx (with its fitted k). Report
  which sx, if any.
- E = c_D M at x⁺_ST = 5, at formation (the first trapped cell) and settled (plateau over the last 1.0 of x⁺), against [ST17]'s E_f
  = 6.28, 9.87 (#246: their E_f is the static throat's value).
- Control: #246's planted Tangherlini through the same chain code at n = 3, 4 (, ),
  as #246 ran it.
