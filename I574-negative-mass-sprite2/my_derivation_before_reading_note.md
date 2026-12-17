# Reviewer's own derivation, written before opening overlap109.md (2026-12-17)

Setup. psi = unit-normalised mode, psi'' = (Vh + w0^2) psi (w0 = omega_l), psi > 0 on (0,inf) (Psi-hat = 2^k e^{-wx} r^4 Pi/chi,
Pi, chi > 0), psi(0)=0, psi in L2. Vh = V-hat. By Thm 4 + Thm 3: Vh>0 on (0,x_low), <0 on (x_low,x_neg), >0 on (x_neg,inf).

(a) Shape. On (0,x_low): psi convex, psi>0, psi(0)=0 => psi increasing. On (x_neg,inf): psi convex, ->0 => psi decreasing.
    Global max at x_m has psi'=0, psi''<=0 => Vh(x_m)+w0^2<=0 => Vh(x_m)<0 => x_m in (x_low,x_neg).

(b) Riccati. w=-psi'/psi, w' = w^2 - w0^2 - Vh. For any z>0 let S(z)=sup_{[z,inf)} Vh (>=0, finite) and q=sqrt(w0^2+S(z)).
    If w(z)>q then on [z, .) while w>q: w' >= w^2-q^2 >= (1-q^2/w(z)^2) w^2 >0 so w stays >q, increases, and
    w' >= delta w^2 forces blow-up at finite x*. But w is continuous on (0,inf) (psi smooth, >0). Contradiction.
    So w(z) <= sqrt(w0^2 + sup_{[z,inf)} Vh) for EVERY z>0 (x_m not needed for this).
    Integrating: ln psi(x_m) - ln psi(x1) = int_{x_m}^{x1} w <= int sqrt(w0^2+S(z)) dz.
    Beyond x1: psi(x) >= psi(x1) exp(-Q1 (x-x1)) with Q1 = sqrt(w0^2+sup_{[x1,inf)}Vh).
    (Needs sup over [x,inf), not the sup over [x1,x], for z in [x1,inf): same S monotone, fine.)

(c) psi_max^2 >= 1/(x_e + 1/(2 w0)) for any x_e >= x_neg.
    On [x_neg,inf): psi'' >= w0^2 psi. u = psi'+w0 psi has u' = psi''+w0 psi' >= w0 u. If u(a)>0 then u>=u(a)e^{w0(x-a)}->inf,
    so psi'+w0 psi->inf while psi->0 (psi convex, so psi' increasing, psi'>0 eventually, psi increasing to inf or const>0, contradiction with psi->0).
    So u<=0: psi' <= -w0 psi, psi(x) <= psi(x_e) e^{-w0(x-x_e)} <= psi_max e^{-w0(x-x_e)}.
    1 = int psi^2 <= psi_max^2 (x_e + int_{x_e}^inf e^{-2 w0 (x-x_e)}dx) = psi_max^2 (x_e + 1/(2 w0)).
    Only hypotheses: Thm 4 and 3 (sign of Vh beyond x_neg), psi>0, psi in L2.

(d) Consequence (my reading of what the combination gives, before reading the note):
    ln a >= ln psi(x1) + ln int h e^{-Q1(x-x1)}, ln psi(x1) >= -1/2 ln(x_e+1/(2w0)) - int_{x_m}^{x1} sqrt(w0^2+S(z))dz.
    Open question I flagged: int_{x_m}^{x1}(sqrt(w0^2+S)-w0) dz must be compared with w0 x_m, and for it to be
    uniform in x1 >= x_e the integrand beyond x_e must be integrable; S(z) ~ L/z^2 would be, an envelope ~ 8L/x would not.
    The claimed K bounded in l also needs 1/2 ln(w0 x_e + 1/2) (grows like 1/2 ln c) to be paid by w0 x_m - int(sqrt-w0).
