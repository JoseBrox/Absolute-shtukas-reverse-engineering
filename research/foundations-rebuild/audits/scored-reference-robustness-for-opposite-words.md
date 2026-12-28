# Robustness when the actual reference is present at a lower score

This concerns the multi-group supply bound of
[AP-007.34m](../print/the-supply-of-opposite-words-and-relative-heights.tex#L483).
Keep the same equations, paired columns, and observed data. Suppose
the competing block \(W^0\) carries all the **actual** prescribed
reference columns, but each reference group is uniformly down-shifted
by \(0\le\eta_g\le\eta\). Let \(W^+\) restore those scores and keep
all other columns fixed. Write \(\nu^0,\nu^+\) for their original
equation-defined target volumes. Write \(P^0,P^+\) for their
centered ordered prices before subtracting \(\sum_g\rho_g f_g\).
The \(F_g\) and their centers are identical.

At every word length, at most one competing column occurs in each
upper position of a term. Raising reference scores adds at most
\(\eta\) per upper slot. The same monotonicity and uniform score
shift bound apply to the ordinary equation-defined output, with
unchanged equation rows. Dividing by the respective upper rank and
taking the stated limits gives
\[
  0\le P^+-P^0\le\eta,\qquad
  0\le\nu^+-\nu^0\le\eta .
\]
At every supply certified by the restored reference, the author's
equality gives \(P^+-\sum_g\rho_g f_g=\nu^+\). The upper bound
does not require exact reference inclusion and applies to \(W^0\),
so
\[
  \nu^+-\eta
  \le P^0-\sum_g\rho_g f_g \le \nu^0.
\]
Thus the shortage relative to the original target is at most
\(\eta-(\nu^+-\nu^0)\), and in particular at most \(\eta\).
This is a robustness result for actual columns and a uniform
score correction, not an assertion that up to that error one
can replace the reference by anything of equal volume.

The bound is attained in a stationary rank-one test with
\(H=Z=A=A_{\rm ref}\) of height zero on the appropriate registers,
and \(W^0\) the reference at score \(-\eta\).
Here the certified supply is zero, the target \(\nu^0\) is still
zero because the paired-choice ordinary column is present with
zero height, while \(P^0(0)=-\eta\).

For a separate scalar counterexample, take \(H,Z,A,A_{\rm ref}\)
stationary of height zero, and instead put in \(W\) one rank-one
ordinary test of centered nonconstant normal height, with no
literal prescribed reference. Its scalar volume equals the
reference's zero, but at zero supply the output is \(W\) alone
at volume zero while the ordinary sum with the stationary
column has strictly positive volume \(\mathbb E\max(X,0)\).
This uses the centered Gaussian physical score law and the
relative-height sum formula. It shows why just matching a
reference's scalar number is not enough. This comparison does
not extend to masks that may simultaneously require several
groups at one upper position, to noisy changes of observations,
or to native cap maps.

## Certifying the selected count before the final height limit

For the single comparison used in the two-list extraction, set
\(\psi(x)=v(H\vee Z[x])\) and
\(e_x(h)=z_{H\vee Z[x]}(h)-\psi(x)\ge0\), with the ordinary
centered finite-height value \(z\) in the paper. At a fixed \(h\)
resolve the selected number in \(u\) upper positions and take a
trial of fraction \(a=k/u\) within
\(\varepsilon=h\log(u+1)/u\) of the optimal value per position,
after the word limit. Test the **same** trial at \(x\) and \(-x\).
Its score changes by \(k x\) and \(-k x\), respectively. Thus for
each \(x>0\),
\[
 \frac{\psi(0)-\psi(-x)-e_{-x}(h)-\varepsilon}{x}
       \ \le a\le\
 \frac{\psi(x)-\psi(0)+e_x(h)+\varepsilon}{x}.
\]
The term \(e_0(h)\ge0\) can be dropped in each weakened direction.
If the law of \(G\) has density at most \(M\) near zero, both
difference quotients differ from \(\Pr(G>0)\) by at most \(Mx/2\),
for \(x\) in that neighborhood. This gives
\[
 |a-\Pr(G>0)|\le Mx/2+
           \big(\max(e_x(h),e_{-x}(h))+\varepsilon\big)/x.
\]
There is no uniform error rate in \(h\) assumed for the ordinary
height excess. It converges locally uniformly in \(x\) from
pointwise monotonic convergence and the common Lipschitz bounds.
The conclusion works with the actual largest trial, without requiring
a separately readable activation event at a hub.

In contrast, for identical stationary comparisons \(H=Z\) at
identical score, \(G=0\) surely and every selected count gives
the same word-limit value. Fixing or relabeling these identical
cloud choices costs at most a constant at fixed \(u\) times the
vanishing cloud width; every nonzero count is possible. Thus an
optimizer need not select the strict survival count at an atom.
The downward-shift argument of AP34m cannot be replaced by an
assumption about which tied optimizer was returned.

**A tradeoff with supply.** Choose partial repairs \(0\le u_g\le\eta_g\).
The resulting competing block contains the exact references for
\(H_g[-(\eta_g-u_g)]\); this changes the comparison heights to
\(G_g+\eta_g-u_g\) without changing \(Z_g\) or any lower center.
The preceding argument now guarantees loss at most \(\max_g u_g\)
at supplies
\(\rho_g\ge(l_g/m)\Pr(G_g>u_g-\eta_g)\).
In particular no score repair is required if the increased supply
threshold using \(\Pr(G_g>-\eta_g)\) is allowed. At \(u_g=\eta_g\)
one recovers the original robustness bound. This uses actual
reference copies at their stated shifts, not arbitrary substitution
of a competing block.
