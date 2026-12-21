# The maximal cubic lattice at 3 and the parameter −1

The [varying multiplication](varying-cubic-multiplication.md) gives integral cubic-algebra maps on a Laurent family. At 3, the cubic power basis is not maximal. On the original maximal lattice, diagonal scaling in the fixed ambient power coordinates exists only when the parameter reduces to 1. In particular it cannot give the chart at \(q=-1\). Varying the endpoint and taking its normalization repairs this in the explicit cubic coefficient model, without identifying that model with the condensed overlap.

## The fixed maximal lattice

Put \(A=\mathbb Z_3[\zeta_3]\), \(\pi=\zeta_3-1\), and \(a^3=2\). Write \(B\) for the integral closure of \(A\) in \(\operatorname{Frac}(A)(a)\). In the [labelled cubic model](../intrinsic-comparison/labelled-frobenius-and-inertia.md), \(u=a+1\) and \(\tau=\pi/u\) have valuations 2 and 1, respectively, and \(\pi\) has valuation 3. Thus \(1,u,\tau\) are a basis of \(B\): the three summands in an expansion over \(\operatorname{Frac}(A)\) have valuations in distinct classes modulo 3, so their sum is integral exactly when all three coefficients are integral. We can equally use \(1,a,\tau\).

Since \(u(a^2-a+1)=3\), one has \(\tau=(\pi/3)(a^2-a+1)\). For an \(A\)-flat algebra \(R\) and \(q\in R^\times\), define \(S_q(a^j)=q^j a^j\) for \(0\le j\le 2\) after inverting \(\pi\). This is a linear map, not a purported automorphism of the fixed multiplication. Its last column in the maximal basis is given by
\[
S_q(\tau)=q^2\tau+\frac{\pi}{3}\big((q^2-q)a+1-q^2\big).
\]
Here \(\pi^2=-3\zeta_3\). Integrality of the coefficient of \(a\) is equivalent to \(q-1\in\pi R\), because \(q\) and \(\zeta_3\) are units. That condition also makes the constant term integral, and it holds for \(q^{-1}\) as well. Hence \(S_q\) preserves the fixed lattice exactly on the parameter scheme \(q=1+\pi s\), with coordinate ring \(A[s,(1+\pi s)^{-1}]\) on flat \(A\)-algebras. In particular \(q=-1\) fails already in the image of \(\tau\).

Even on this restricted scheme, the coefficient transport retains more than the residue parameter: modulo \(\pi\) it fixes \(a\) and sends \(\tau\) to \(\tau-s(a+1)\). In fact \(u^3=3(u^2-u+1)\) gives \(\tau^2=-\zeta_3 u/(u^2-u+1)\), so \(u=-\tau^2\) modulo \(\pi\), since the quotient is \(\mathbb F_3[\tau]/(\tau^3)\). The reduced action is \(\tau\mapsto\tau+s\tau^2\). In contrast both residue Witt maps see \(q=1\) for every \(s\). This gives a test for losing the ramified coefficient action even when both Witt operations agree.

## A varying maximal endpoint

Retain the base \(C=A[q,q^{-1}]\), the marked generator \(z\), and the algebra \(C[z]/(z^3-2q^3)\). Its normalization in its generic field is \(B[q,q^{-1}]\) via \(z\mapsto qa\). Indeed \(z/q\mapsto a\) identifies the power algebras over \(C\); the proposed normalization is finite integral over the power algebra, has the same fraction field, and is normal since \(B\) is a discrete valuation ring and Laurent polynomial extension preserves normality. In the actual \(z\)-coordinates the normalized lattice has basis
\[
1,\quad z,\quad \frac{\pi}{3}\big(q^{-2}z^2-q^{-1}z+1\big).
\]
Its comparison to the constant target is integral, with basis matrix \(\operatorname{diag}(1,q,1)\) relative to \(1,a,\tau\). This explains why keeping the old maximal lattice in the fixed power coordinates and normalizing the varying algebra are different procedures. It does not assert that normalization commutes with arbitrary base change. The displayed finite free lattice and its comparison do commute with base change, including reduction.

The two marked Witt maps in this explicit model still use the same relative scalar \(q\) on the coefficient line, by the [trace and norm formulas](trace-norm-overlap.md). At \(q=-1\) over \(\mathbb F_3\), the index-two Witt algebra has polynomial \((T-1)(T+1)\) and is split, whereas at \(q=1\) it has polynomial \((T-1)^2\) and is not reduced. The normalized cubic coefficient endpoint has nonreduced special fiber in both cases. The splitting test concerns the Witt algebra, not the coefficient order.

## Fixed endpoints retain only the original three transports

The linear transformations \(S_{1+\pi s}\) need not respect the multiplication. Over any flat \(A\)-algebra, \(S_q\) is a ring automorphism of the fixed maximal order exactly when \(q^3=1\) and \(q=1+\pi s\). Necessity of \(q^3=1\) follows by applying \(S_q\) to \(a^3=2\), since 2 is a unit. Conversely, on the generic power basis this condition makes \(S_q\) an algebra map, and the lattice calculation extends it and its inverse integrally. Because the lattice is finite free, equality of the products after inverting \(\pi\) implies equality before inverting it.

The ring equation in the regular coordinate \(s\) must first be divided by \(\pi^3\) on flat bases. Its flat closure in that coordinate has equation
\[
  \frac{(1+\pi s)^3-1}{\pi^3}
  =s^3-\pi\zeta_3^{-1}s^2-\zeta_3^{-1}s
  =s(s-1)(s-1-\zeta_3).
\]
The three factors are pairwise comaximal over \(A\): their differences are units. Thus the closure is the constant cyclic group of order three, with the original transports \(1,r,r^2\) read by \(q=1,\zeta_3,\zeta_3^2\), respectively. In the special fiber the equation is \(s^3-s=0\). Reducing the undivided equation first would instead admit every \(s\) and lose the liftability condition. The three closed points have distinct actions \(\tau\mapsto\tau+s\tau^2\) on the coefficient order even though all three give \(q=1\) in the two residue Witt maps. This is a calculation of the flat closure of the prescribed diagonal transports, not a classification of all special-fiber automorphisms.

There is also a restriction on using the varying normalized model for an ordered pair. If two algebra isomorphisms have the same endpoints and take the source marked generator to \(v_1a\) and \(v_2a\) for units \(v_1,v_2\), then both cubes are its one prescribed cube in the source. Since \(a^3=2\), the relative scalar \(v_2/v_1\) has cube one. In particular \(-1\) cannot be such a relative scalar at 3. The displayed normalization compares different presentations via one map; it is not a construction of two common-endpoint algebra transports with arbitrary Laurent ratio. A comparison that recovers the full ratio must supply a different geometry or explain why its two maps need preserve only the marked line and not this cubic multiplication.

The [exact replay](check-cubic-automorphisms.js) checks the saturated polynomial over \(\mathbb Z[\zeta_3]\) and the residual group law and distinct actions on \(\mathbb F_3[\tau]/(\tau^3)\).

## The smallest lattice changes that allow the sign action

One can quantify the failure of the sign scaling without using Smith lengths alone. Put \(P=A[a]\), the power order, and let \(S=S_{-1}\), which acts on \(1,a,a^2\) by \(1,-1,1\). With \(k=\pi/3\), the difference \(S(\tau)-\tau=2ka\) is a unit multiple of \(\pi^{-1}a\). Hence
\[
  B\cap S(B)=P,\qquad
  B+S(B)=B+A\,\pi^{-1}a .
\]
Indeed for \(b=x+ya+z\tau\) with \(x,y,z\in A\), \(S(b)\) is integral precisely when \(z\in\pi A\). Replacing \(\tau\) by \(\pi\tau=-\zeta_3(a^2-a+1)\) gives \(P\). The intersection and sum are respectively the largest sign-stable sublattice of \(B\) and the smallest sign-stable overlattice containing \(B\), since \(S^2=1\). The two successive quotients over \(P\subset B\subset B+S(B)\) each have length one. The enlargement adds the actual pole on the marked degree-one line \(Aa\), whereas shrinking to the power order retains that line and loses one residue direction of the maximal order. No finite \(A\)-subalgebra of the coefficient field can contain both \(B\) and \(S(B)\): such an algebra would be integral over \(A\), but \(\pi^{-1}a\) has negative valuation.

For all Laurent scalings at once, use the generic grading by \(1,a,a^2\). An integral lattice on which the universal diagonal action is defined must be the sum of its intersections with the three eigenspaces: the Laurent coaction makes each homogeneous projection integral by comparison of coefficients. The largest such sublattice of \(B\) is still \(P\); the smallest graded overlattice containing \(B\) is \(\pi^{-1}P\), since the three projections of \(\tau\) each have a simple pole. Their indices are respectively one below and two above \(B\), measured in \(A\)-length. Thus even the optimal fixed-lattice adjustments in these coordinates cannot retain the original maximal order unchanged. These statements compare actual sublattices in the same generic coefficient space; they do not impose a grading or a constant lattice on the unknown condensed overlap.

The [residue replay](check-cubic-lattices.js) checks the intersections and sums after identifying \(\pi^{-1}P/P\) with \(\mathbb F_3^3\); the analytic or geometric identification is not part of this check.

**Scope.** This rules out the fixed-lattice extension in the stated charts and constructs a varying normalized endpoint in the supplied cubic model. It does not construct the character, the endpoints, or the named CP103-W comparison on an independently specified condensed overlap.
