# Finite-height control at and above the opposite-word ratio

This is a quantitative consequence of [AP-007.34l](../print/how-many-opposite-words-are-needed.tex#L381)
in its original common-price construction. All centered quantities below
are **after** the word limit at fixed slot counts and heights, then the
slot-power limit. The conclusion does not exchange these limits.

For an ordinary \(a_G\)-row test \(G\), write \(z_G(h)\) for its
word-limit value centered by \(h\log(a_GD)\), and
\(z_G(\infty)=V(G)/a_G\). Put \(f_b=z_F(b)\), \(f_\infty=V(F)/r\),
\(T=(V(\mathcal E)-V(Q))/m\), \(\rho_*=r/m\), and use zero for
\(qz_Q\) if \(q=0\). As in the paper, \(\ell=q+m\). For any
admissible finite heights and every rational \(\rho\ge\rho_*\),
\[
 -\rho_*(f_b-f_\infty)
 \ \le\ g_\rho(h,b)-\rho f_b-T
 \ \le\ \frac{\ell[z_{\mathcal E}(h)-z_{\mathcal E}(\infty)]
          -q[z_Q(h)-z_Q(\infty)]}{m}
 \ \le\ \frac{\ell}{m}[z_{\mathcal E}(h)-z_{\mathcal E}(\infty)].
\]
The lower bound holds because the **unsubtracted** critical
\(g_{\rho_*}\) is nonincreasing separately in both heights, and
its limiting value is \(T+\rho_* f_\infty\). Append unused lower
slots at their finite-height centered value \(f_b\). After
subtracting \(\rho f_b\), only the critical \(\rho_*\) multiplies the
remaining \(F\) error. The upper bound is the paper's upper
inequality after division by upper slot count, using
\(z_Q(h)\ge z_Q(\infty)\) for its weaker last form. In particular
this error is uniform over surplus ratios, including ratios that
vary with the two heights. The centered value after subtraction
of \(\rho f_b\) is nondecreasing and concave in rational \(\rho\)
by appending and concatenating at fixed heights. No monotonicity
in \(b\) for that twice-centered expression is used. Sample-wise
bounds give the same estimates after averaging as in §18.

**An upper row change at positive height.** Let \(A\) be invertible
and act on each upper row block. At the individual finite place
let \(\ell_i\) be its Smith log moduli (zero in the geometric
comparison), and denote the transformed centered value by \(g_A\)
at the same ratio. For \(0<\Delta<h\) with both shifted heights
admissible, put
\[
 L_\Delta(\ell)=\Delta\log\left(m^{-1}\sum_{i=1}^m e^{\ell_i/\Delta}\right).
\]
Then
\[
 g(h+\Delta,b)-L_\Delta(-\ell)
       \le g_A(h,b)\le
 g(h-\Delta,b)+L_\Delta(\ell).
\]
Integral-invertible factors are free at the upper hub. Before
applying the diagonal, resolve upper-row counts in slot powers.
The number of possible counts is polynomial at fixed word slot
format; its logarithmic cost disappears after the word limit and
division by the power. For a count vector of frequencies \(\theta\),
the change in height costs at most
\(\Delta(\log D+H(\theta))\) per upper slot to transmit the upper
symbols. Centering changes this to \(-\Delta D_{\rm KL}(\theta\|
\mathrm{Unif}_m)\). The diagonal adds \(\langle\theta,\ell\rangle\);
maximizing their sum gives \(L_\Delta\). Apply the upper estimate
to \(A^{-1}\) at \(h+\Delta\) for the other direction. In particular
\(L_\Delta(\pm\ell)=\pm m^{-1}\log|\det A|+O(\Delta^{-1})\) for
fixed row scales. Taking \(\Delta=h/2\) recovers the endpoint's
determinant correction whenever the centered height drops vanish.
There is no claim of a general rate for the ordinary height drops
or an identification of any native cap image.

**The two error terms are necessary.** For the lower side, take the
stationary \(m=r=2\) invertible identity data with no equations or
competitor and shifts \((z,-z)\). Every upper slot is paired at the
critical ratio. The stationary Latin pair is the row wire together
with two independent full-word wires, so \(g_1=0\) exactly and
\(T=0\); the ordinary reflected factor has
\(f_b=b\log\cosh(z/b)\), \(f_\infty=0\). The lower side is attained.

For the upper side take Proposition 8 with \(m=r=2\) and \(d_1=1\).
Here \(f_b=0\), \(T=-z/2\), and the stationary dual gives the excess
\((h+b)\log\cosh(z/(2(h+b)))\) at \(\rho=1\).
The ordinary upper excess is \(h\log\cosh(z/(2h))\).
Their ratio tends to one with \(b=o(h)\), including choices where
both heights diverge. Thus the coefficient of the ordinary upper
error cannot uniformly be reduced.
