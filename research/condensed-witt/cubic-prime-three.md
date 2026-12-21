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

**Scope.** This rules out the fixed-lattice extension in the stated charts and constructs a varying normalized endpoint in the supplied cubic model. It does not construct the character, the endpoints, or the named CP103-W comparison on an independently specified condensed overlap.
