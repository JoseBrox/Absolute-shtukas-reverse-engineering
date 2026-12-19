# Five cuts give the exact quintic metric gap

Keep an actual three-word one-bit cut of the placed sixteen-letter
atlas and the all-embedding metric of
[CP381](discrete-all-embedding-cut-metric.md). Unlike the
[one-line inputs of CP382](cyclotomic-cut-probe-gluing.md), allow
arbitrary coefficients in \(\mathbb Z[\zeta_5]\) on each observed
slot, in all seven monic lanes. We first analyze the old common
total \(E\). In the generated algebra \(F\), even the individually
optimal common *residues* can fail to glue, before one chooses lifts
of any omitted coordinate.

## Exact minimum and sharp excess for the old total

In a fixed monic lane \(j\) each observed word has short or long
weight \(w_4=u^{-8},w_5=u^{-10}\), where \(u=6^{1/7}\).
Every pair has exactly one observed word. Write the desired common
total as \(6b\), scale the energy by \(36\cdot7u^{2j}\), and put
\(C=3(w_4+w_5)\).
For physical observed coefficients \(x_i\) the unconstrained center
is \(z=\sum_i w_i x_i/(6C)\); apart from a fixed term the \(E\)
score is \(C\|b-z\|^2\).
The full cyclotomic norm decomposes into three quintic quadratics
\(\|x\|_5^2+\|y\|_5^2+\|x-y\|_5^2\) on \(x+\zeta_3 y\).
For quintic observations the first and third problems have the
same data, and the middle has zero observations. Both are attained
by a single quintic minimum with \(y=0\). Conversely equality forces
\(y=0\) in each omitted slot. Thus the quintic problem, counted
twice, is exact for both \(E\) and \(F\), not just an upper bound.

Identify \(\mathbb Z[\zeta_5]\) with
\(\mathbb Z^5/\mathbb Z\mathbf1\) and write
\(N_5(v)=\sum_{i<j}(v_i-v_j)^2\).
If \(b\) minimizes \(N_5(b-z)\), shifting a single error coordinate
by \(1\) changes the energy by \(10(v_i-\bar v)+4\), and shifting
it by \(-1\) changes it by \(4-10(v_i-\bar v)\).
Thus every minimizer has \(|v_i-\bar v|\le2/5\) and span at most
\(4/5\). It is one of the cyclic cuts of the five fractional error
coordinates (up to common translation). Repeated fractions are
not split across the cut. In particular there are at most five
geometric cuts, with no search over general integer lattices.

Let \(g_0,\dots,g_4\) be the cyclic gaps between these fractions,
with sum one. For each unordered pair use its shorter circle arc
of length \(s\); antipodal choices have weight zero.
Independent probes choose the corresponding smaller squared error.
A genuine cut replacing a shorter arc by its complement pays exactly
\((1-s)^2-s^2=1-2s\). Hence the exact extra \(N_5\) score
\(G\) is the smallest total weight of shorter arcs through a
positive gap. It is zero exactly when the fractions fit a closed
semicircle. Indeed a cut through a gap of length at least \(1/2\)
does not cross any positive shorter arc. Conversely at a zero-load
cut even the first and last points in its unwrapping have separation
at most \(1/2\), with the antipodal equality allowed.

**Sharp bound.** \(G\le1\), with equality only at the regular
pentagon. It suffices to assume all gaps are less than \(1/2\).
Before correcting them to shorter arcs, the ten oriented arcs
consist of the five one-gap arcs and the five two-gap arcs.
The load at gap \(i\) is
\[
 3-2(g_{i-1}+3g_i+g_{i+1})+H,\qquad
 H=\sum_j (2(g_j+g_{j+1})-1)_+ .
\]
In fact reversing an arc initially longer than \(1/2\) increases
the load on *every* gap by the same correction: remove its negative
contribution where it passed and add the positive contribution on
its complement. Two long two-gap arcs must overlap, so there are at
most two and, if two, they are adjacent. If there are none the
mean load is 1, and all loads equal forces all gaps equal by strict
diagonal dominance of \(3I+\mathrm{Adj}(C_5)\).
A formal zero-gap load is at least 1, so a strict improvement occurs
on a genuine positive gap. With one long two-gap arc of length
\(s>1/2\), one of its two gaps has
\(g_{i-1}+3g_i+g_{i+1}\ge2s>1+H/2\).
With two such arcs of lengths \(s_1,s_2\), the common gap \(b>0\)
has \(g_{i-1}+3g_i+g_{i+1}=s_1+s_2+b>1+H/2\).
Both cases give a positive gap of load less than 1.

The full score excess in this lane is
\(2\cdot36\cdot7u^{2j} C G\).
For integral placed data it is **strictly** below the bound,
although the bound is sharp as a supremum.
Indeed with \(t=u^2\) each center difference is
\((tA+B)/(18(1+t))\), \(A,B\in\mathbb Z\).
If rational, it belongs to \((1/18)\mathbb Z\), since \(t\)
is irrational. The regular fifths cannot occur. Conversely by
varying the two actual typed \(b\) slots, one short and one long,
with coefficient arrays in multiples of 6, the four independent
center coordinates are dense: \(\mathbb Z+t\mathbb Z\) is dense.
Thus the regular gaps are approached by actual observations.
For example in the constant lane of the site-3 cut, in units of 6
take \(b_{\rm short}=-35c,\ b_{\rm long}=60c\), with
\(c=1+2\zeta_5-2\zeta_5^2-\zeta_5^3\).
Five residues are \(0,\alpha,2\alpha,1-2\alpha,1-\alpha\) where
\(\alpha=(60-35t)/(3(1+t))\).
Exact seventh-power comparison gives \(1/5<\alpha<1001/5000\),
so the minimum load \(3-10\alpha\) is strictly greater than 0.998.

## A distinct obstruction in the generated algebra

On the constant lane divide physical coordinates by 6.
\(F\) ties the six totals modulo 6. Write \(n_i\) for the observed
quintic arrays and \(d_6\) for least distance modulo 6.
For each edge \(e=(j,k)\), define
\(\phi_e(r)=\sum_i w_i d_6(r-n_{ij}+n_{ik})^2\).
The free-probe hidden score is the sum of the minima of these
ten functions. For an actual common vertex residue
\(b\in(\mathbb Z/6)^5/(\mathbb Z/6)\mathbf1\),
the six hidden slots are independent **after** \(b\) is fixed.
Their constraints are the cosets \(b-n_i+6\mathbb Z[\zeta_5]\).
Thus the true excess over the independent hidden score, in quintic
units, is the minimum over the \(6^4\) actual residues of
\[
 \sum_{e=(j,k)}
       [\phi_e(b_j-b_k)-\min_r\phi_e(r)]
       +36\sum_i w_iG((b-n_i)/6).
\]
The two nonnegative terms distinguish two obstructions.
Excess zero requires a genuine vertex residue with all its edges
individually minimizing, and then each of the six shifted residue
arrays must fit a semicircle. This criterion includes ties.

For a concrete first-stage failure use the site-3 cut and two
short observations \(b=-2e_0,\ d=e_1\) in units of 6, all
other observed values zero. Normalize the quintic hidden score
by taking the long weight as one and the short weight as \(t\).
On \(0\) and \(1\) versus any of the three zero columns the
unique optimal scalar common residue is zero; on edge \(0,1\)
it is \(-1\), giving a triangle inconsistency before any lifts.
The free-probe minimum is \(17t+3\), from three costs \(4t\),
three costs \(t\), and the edge cost \(2t+3\).
The true minimum is \(20t\), uniquely at common residue zero.
To see this let \(d(r)\) be the smallest norm of its actual quintic
representatives. The true cost at \(r\) is
\(t[d(r+2e_0)+d(r-e_1)]+(t+3)d(r)\).
The class \(2e_0+e_1\) has minimum squared norm 16: the three
zero-residue entries must agree below that bound, and then five
entries with differences \(2,1,1\) on the three types give
at least 16, attained as written. Parallelogram gives a sum
of the two norms at least 8. Equality would require two norm-four
representatives, which are signed individual coordinate vectors;
their difference cannot have the stated residue \(2e_0+e_1\).
The norm is even, so the sum is at least 10. A nonzero
residue of norm 4 now costs at least \(14t+12>20t\);
one of norm at least 6 costs at least \(14t+18>20t\) even
using only the weaker sum bound. Directly \(r=0\) gives \(20t\).
The exact quintic gap is therefore \(3t-3\).
This is an actual two-mark congruence obstruction distinct from
the one-slot rounding obstruction of CP382.

[The exact controls](../../computations/check_cp383.py) check finite instances of the relevant formulas; the full identity and density claims are proved above.
