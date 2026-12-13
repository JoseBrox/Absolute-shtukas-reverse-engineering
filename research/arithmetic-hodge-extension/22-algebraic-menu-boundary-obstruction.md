# AHE37 — Incompatible boundary points of algebraic shape–lift families

CP-H07 / H-005. Dependencies: AHE12/14 (the actual reduced residue connection and integral Frey grid), AHE19 (cusp asymptotics), AHE28 (metric normalization). This gives a finiteness obstruction to fixed rational algebraic menus of exceptional lifts and local separation near algebraic zeros. It is not a classification of all minimizing lifts.

Use a fixed nonconstant rational map \(t=T(z)\in\mathbf Q(z)\) of degree \(d\), and a fixed rational lift function \(s_0=P(z)\in\mathbf Q(z)\). Here \(s_0\) denotes the shadow ratio \(u/H\), not the logarithmic size. Restrict to rational parameters \(z\in\mathbf P^1(\mathbf Q)\) for which \(t=L/H\in(0,1)\) with \(L,R=H-L\) positive coprime integers, the Frey curve is in the high-dyadic semistable family of AHE14, and \(s_0=u/H\) with \(0<u<H\) an actual integral lift. Thus at every odd prime
\[
p\mid L\Rightarrow p\mid u,\quad
p\mid R\Rightarrow p\mid H-u,\quad
p\mid H\Rightarrow p\mid u.
\]
We retain the full dyadic restrictions on admissibility, although ignoring those finitely many local conditions can only enlarge the set in the finiteness argument.

Define a finite, Galois-invariant subset \(B\subset\mathbf P^1(\overline{\mathbf Q})\) by the following incompatible boundary points:
* \(T=0\) and \(P\ne0\) (including a pole of \(P\));
* \(T=1\) and \(P\ne1\) (including a pole of \(P\));
* \(T=\infty\) and \(P/T\ne0\) (including a pole of \(P/T\));
* \(T\) finite and not 0 or 1, but \(P\) has a pole.

The values are interpreted in \(\mathbf P^1\), or equivalently by the orders of the indicated rational functions. In particular a finite nonzero value of \(P/T\) at a pole of \(T\) is incompatible. The last condition records the actual integral numerator even at good primes, not just at bad primes.

## 1. Boundary incompatibility forces S-integrality

Fix a number field splitting these finitely many points. Outside a fixed finite set of places, all rational maps involved have good reduction as maps of projective lines; the relevant special values, including the values at the points in \(B\), retain their required equalities or inequalities. Enlarge the set for 2, any chosen coordinate transformations, and denominators. If an admissible rational parameter specializes to a point of \(B\) at a remaining place, we get a contradiction:

* If \(T\) reduces to 0, the rational denominator \(H\) is a unit at the underlying rational prime and \(P=u/H\) must reduce to 0.
* At \(T=1\) the same reasoning gives \(P=1\) in the residue field.
* If \(T=\infty\) on reduction, \(p\mid H\) and \(L\) is a unit, so \(P/T=u/L\) must reduce to 0.
* At any other finite \(T\), \(H\) is a unit and \(P\) has finite reduction since \(u\) is integral.

Thus the admissible parameters are S-integral in the complement of \(B\), for one fixed set \(S\) of places. This argument uses actual divisibility of \(u,H-u\), and the fixed field here is merely a coordinate field for this proof of finiteness, not a replacement arithmetic lattice or a free stabilization cost.

## 2. At least one incompatible point is compulsory

In the two standard frames of \(\mathcal O(1)\) on the shape line, the splitting connection of AHE12 (sign convention \(P=u/H\)) has forms
\[
(P-T)\frac{dT}{T(T-1)},\qquad (P-1)\frac{dT}{T(T-1)} .
\]
They differ by \(d\log T\) and hence define the connection on the pulled-back line \(T^*\mathcal O(1)\). If \(B\) were empty, these forms would be regular at every geometric point of the parameter line. At a zero of \(T\), \(dT/T\) has at most a simple pole, canceled by \(P-T\); at a point \(T=1\) the same holds using \(T-1\). At a pole of \(T\) of order \(e>0\), \(dT/(T(T-1))\) vanishes to order \(e-1\); the condition \(P/T=0\) means \(P-1\) has pole order at most \(e-1\), so the second form is regular. Elsewhere no pole of \(P\) is allowed. A line with a regular connection on a smooth complete characteristic-zero curve has degree zero (express in a meromorphic section; the residues are its divisor coefficients up to the common convention, whose sum vanishes by the residue theorem). But \(\deg T^*\mathcal O(1)=d>0\). Hence \(B\ne\varnothing\).

This is the function-field residue-degree obstruction with an arithmetic consequence for **all** rational parameters satisfying the residue conditions, including thin sequences. It is not an application of an arithmetic residue theorem on \(\operatorname{Spec}\mathbf Z\).

## 3. Finiteness and local separation theorems

If \(|B|\ge3\), choose a projective transformation over the fixed splitting field sending three distinct points to \(0,1,\infty\). Write \(x\) for the transformed parameter. Then \(x\) and \(1-x\) are units outside the fixed set of places. The classical S-unit equation theorem (Beukers–Schlickewei, Theorem 1.1) gives finiteness. Injectivity of the projective transformation gives finiteness of the original rational parameters. In particular every *fixed rational parametrized family* that carries infinitely many actual admissible Frey lifts has only one or two incompatible points. This is stronger than excluding polynomial lifts required to work on a full arithmetic progression: the rational parameters here can be arbitrarily thin.

For local archimedean separation, let \(z_*\) be a fixed **algebraic real** parameter, not in \(B\), with \(T(z_*)\) in a compact subset of \((0,1)\) and \(f(T(z_*))=P(z_*)\). Set
\[
F(z)=f(T(z))-P(z).
\]
In a local parameter it is real analytic and not identically zero. Indeed \(f\) is not algebraic over \(\mathbf C(t)\): the AHE19 asymptotic \(f(t)\sim1/\log(16/t)\) at 0 implies that in any nonzero polynomial relation in \(t,f(t)\) the term with least \(t\)-degree and, among those, least \(f\)-degree asymptotically dominates all other terms. A polynomial relation valid on an interior interval would extend by real analyticity to \((0,1)\). An identity \(F=0\) would give such a relation by eliminating \(z\) between the two rational functions. Hence the zero has finite multiplicity \(r\ge1\). The actual physical lift size near it is comparable to the \(r\)-th power of local distance to \(z_*\); the factor \(4KK_c/\pi\) is bounded above and below on the specified compact shape interval.

For \(|B|=2\), send the two points to \(0,\infty\) over the fixed field. The transformed \(x\) is an S-unit, and \(x_*\), the image of \(z_*\), is fixed algebraic, finite and nonzero. Write \(x\) in fixed generators of the S-unit group; exponents are \(O(1+\log H_z)\), where \(H_z\) is the multiplicative projective height of the rational parameter (this follows from the S-unit logarithmic lattice, including the finite valuations). For \(x\ne x_*\) close to \(x_*\), the fixed-base complex linear-forms-in-logarithms bound gives
\[
|x/x_*-1|\gg (1+\log H_z)^{-C}.
\]
In forming the small complex logarithm, the bounded-root-of-unity factor and any multiple of \(2\pi i\) are included among the fixed logarithms; the extra integer coefficient is \(O(1+\log H_z)\). The small logarithm is nonzero. Constants depend on the fixed rational maps, fields, places and target. This is the ordinary fixed algebraic logarithm theorem, not an asserted irrationality measure for an arbitrary quasi-period zero. Height functoriality gives \(\log H=d\log H_z+O(1)\) because \(t=T(z)=L/H\) is reduced. Thus for \(|B|=2\), every sufficiently large admissible lift on this family close to \(z_*\) satisfies
\[
S_{\rm lift}\gg (1+\log H)^{-C'}
\]
for a constant \(C'\) depending on the fixed data.

For \(|B|=1\), the incompatible point is rational by Galois invariance. A fixed rational projective transformation sends it to infinity. The transformed rational parameter \(x\) is an S-integer of \(\mathbf Q\), so its reduced denominator is supported on a fixed finite set of rational primes. The target \(x_*\) is finite. If it is rational, the elementary rational separation bound gives \(|x-x_*|\gg H_z^{-1}\) for \(x\ne x_*\). If \(x_*\) is irrational algebraic, Ridout's p-adic Roth theorem gives \(|x-x_*|\gg_\eta H_z^{-1-\eta}\) for every \(\eta>0\) (apply the product form to the denominator primes, for which the p-adic factor is at most the reciprocal of the denominator). The latter constants need not be effective. Combining with the local multiplicity and height functoriality yields
\[
S_{\rm lift}\gg_\eta H^{-(1+\eta)r/d},
\]
with exponent \(r/d\) in the rational-target case. In particular this gives an exponent \(\delta<2\) in logarithmic Faltings height when \(r<d\), after choosing strict slack in \(\eta\). The rational-map heights are multiplicative and the fixed projective transformations distort them by bounded factors. The parameter near the target stays in a bounded affine chart, so the elementary and Ridout bounds in reduced denominator apply with those height comparisons.

All these local bounds exclude the single exact parameter \(z_*\) if rational, and finitely many bounded-height exceptions where applicable. They are bounds for actual *specified lifts on the fixed parametrized curve*. To infer a bound for the full minimum requires knowing that an actual minimizing lift belongs to that curve and local branch. We have no such general classification, and no assertion that arbitrary real zeros of \(F\) are algebraic. In particular this does not solve the inverse-target obstacle of AHE19 or the unrestricted deficit domain.

## 4. Check against the independent cubic obstruction

In the IR30 family (pinned independent branch at 328e472550620b4750ca10b53ce7845e4556503f), use
\[
T(z)=\frac{(1+z)^3}{2(1+3z^2)},\qquad P(z)=\frac{1+z}{2}.
\]
The only incompatible point is infinity: the finite zeros and ones of \(T\) occur at \(-1,1\) where \(P\) takes the prescribed values, the two nonreal finite poles have finite \(P\), and \(P/T\to3\) at infinity. At \(z_*=0\), \(T=P=1/2\), the symmetry gives \(f(1/2)=1/2\), and
\[
F'(0)=\tfrac32 f'(1/2)-\tfrac12>1/4
\]
by AHE14's derivative identity. Hence \(r=1,d=3\), and the actual specified lift on this graph near the CM point has \(S_{\rm lift}\gg H^{-1/3}\); for the chosen IR30 power parameters this order is attained. This is consistent with the previously proved power-small actual lift and does not imply it is always minimizing. No claim is made that the independent family lies in the strict deficit region.

The finite-menu obstruction explains why simply replacing the actual quasi-period by algebraic functions interpolating the nodes cannot prove uniform positivity. Menus with at least three incompatible points carry only finitely many admissible lifts; the remaining one-/two-point menus still have a real zero multiplicity and approximation problem. Variable menus, arbitrary transcendental targets and all unconstrained minimizing lifts remain outside these statements.

## References

Classical S-unit theorem: F. Beukers and H.P. Schlickewei, *The equation x+y=1 in finitely generated groups*, Acta Arithmetica 78 (1996), 189–199, Theorem 1.1; https://doi.org/10.4064/aa-78-2-189-199 (the authors' posted version, p.1, checked). D. Ridout, *The p-adic generalization of the Thue-Siegel-Roth theorem*, Mathematika 5 (1958), 40–48; the exact product form used here is reproduced in Y. Bugeaud, *Quantitative versions of the Subspace Theorem and applications*, JTNB 23 (2011), 35–57, p.37, https://www.numdam.org/item/10.5802/jtnb.749.pdf (page checked). Use the classical fixed-algebraic-base linear forms bound in Baker–Stewart as in AHE19, with complex logarithms allowed. No recent announced effective generalization is used. Height functoriality here is the elementary projective-line formula for a fixed rational map, obtained by clearing homogeneous coprime polynomials and bounding their common value gcd by a fixed resultant.
