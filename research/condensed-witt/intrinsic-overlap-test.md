# Intrinsic-overlap test and a quadratic nonuniqueness obstruction

The primary test is to start from the proposed condensed object and construct an actual overlap and its integral lattice, with both original markings preserved. The construction must then explain what distinguishes the split and nonsplit specializations. A model that supplies the geometric progression or the lattice in its definition is a benchmark, not an intrinsic bridge to the Witt part of absolute shtukas.

## The two marked operations do not determine the lattice on their own

Let \(V\) be a complete discrete valuation ring with uniformizer \(\pi\), fraction field \(K\), and residue field \(\kappa\). Take \(q\in V^\times\), \(q\ne1\), and write \(a=v_\pi(q-1)\). In the split generic algebra \(K\times K\) mark \(x=(1,q)\). Between the evaluation image \(V[x]\) and the split order \(V\times V\) there are exactly \(a+1\) intermediate \(V\)-orders:
\[
 B_j=\{(b,c)\in V^2:c-b\in\pi^jV\},\qquad 0\le j\le a .
\]
Indeed the orders contain the diagonal, and subtraction of \((b,b)\) shows that the difference \(c-b\) belongs to an ideal that determines the whole order. Conversely each such ideal gives a subalgebra. Here \(B_a=V[x]\), since \(x-1=(0,q-1)\).

In the basis \(1,y_j\) with \(y_j=(0,\pi^j)\) one has \(y_j^2=\pi^j y_j\). Hence \(B_0/\pi=\kappa\times\kappa\), whereas \(B_j/\pi=\kappa[\epsilon]/(\epsilon^2)\) for \(j>0\). The orders are pairwise nonisomorphic even if one forgets \(x\): their trace-pairing determinant ideals are \((\pi^{2j})\), as is seen directly from that basis.

Nevertheless all \(B_j\), with the same marked \(x\), give **identical** trace dilation and norm product operations on the series functor. In each basis multiplication by \(x\) is triangular with diagonal \(1,q\); the same is true of \(H(xt)\), with diagonal \(H(t),H(qt)\). Thus both operations agree integrally before reduction, and their formulas remain identical after arbitrary base change. Passing to the associated condensed finite free modules does not remove this ambiguity if the retained data are only the two operations on the series functor. For \(V=\mathbb Z_2\) and \(q=-1\), the two orders give the same markings but one special fiber is split and the other is the dual numbers.

## A datum that would select the correct order

Within this specified generic overlap, recovering the property that \(x\) **generates the special-fiber algebra** is enough. In the basis above, \(x=1+(q-1)\pi^{-j}y_j\). It generates after reduction exactly when \(j=a\); that criterion also handles \(a=0\). Equivalently, if a proposed construction first recovers a degree-two finite free order and its marked endomorphism, the section \(1\) must be cyclic for multiplication by \(x\) after reduction. This is stronger than the equality of trace, norm, or their induced maps at every depth. It picks out the known order in this quadratic benchmark, not yet from condensed geometry.

A positive next step is therefore to identify a section or intrinsic generation condition on the **proposed object** and prove that it transports to this cyclicity condition. The obstruction above rules out using only the two induced operations as the input; it does not rule out a richer condensed object, a construction in larger rank, or the foundational target itself.

The [exact replay](check-quadratic-orders.js) checks the marked multiplication matrices, the order discriminants, and special-fiber cyclicity for sample parameters.

The [marked-probe construction](marked-probe-algebra.md) gives an initial presentation when the named test is supplied intrinsically. It does not require all other presentations with the same marks to be isomorphic.

The [cyclic quadratic construction](quadratic-orbit.md) proves that a single independently constructed rank-two cyclic object suffices for all higher marked lattices on the Laurent overlap.

The [reciprocal parameter test](reciprocal-parameter.md) isolates a separate ambiguity after Laurent descent: both abstract families allow inversion of the parameter, but the fixed weight-one probe does not.
