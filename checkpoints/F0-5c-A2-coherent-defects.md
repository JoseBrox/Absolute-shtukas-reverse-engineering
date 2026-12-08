# F0.5c-A2 — Coherent additive-defect complex, bounded transport, and the relative slope obstruction

**Track:** F0.5c-A / S001, issue #4, PR #6. Continues [A1–A9](F0-5c-A-kummer-frobenius.md); depends on CP-010 Kummer saturation on the stacked branch. **Initial A2 base:** f72cc7f3138b13169342faa856d16253b5828246. **Status:** explicit integral graph complex with genuine commuting scheme-level Frobenius lifts, polynomial cyclotomic transition maps, an independent height-free Archimedean bound for those maps, and exact obstructions to transferring the bound to the transverse quotient. The latter bound, GP and abc remain OPEN. The arguments here are elementary; no priority claim. All degrees/norms below concern the stated model, not an already constructed absolute shtuka.

## A10. A polynomial graph with coherent nonzero additive defects

Let D(A,B,C)=A+B-C. In affine four-space with coordinates A,B,C,Z, introduce the alternative fourth coordinate S=C+Z-D(A,B,C). The change (A,B,C,Z) ↔ (A,B,C,S) is an integral polynomial automorphism; Z=D is equivalent to S=C. Define, for every integer n≥1,

$$\mathcal F_n(A,B,C,Z)=(A^n,B^n,C^n,D(A^n,B^n,C^n)+S^n-C^n).$$

**Proposition.** The maps are integral, satisfy $\mathcal F_k\circ\mathcal F_n=\mathcal F_{nk}$, preserve the augmented graph Z=D, and $\mathcal F_p$ reduces to absolute Frobenius modulo every rational prime p.

**Proof.** In the alternative coordinates A,B,C,S they are exactly coordinate-wise powers. The equation S=C is preserved. Modulo p the last coordinate becomes $D(A,B,C)^p+S^p-C^p=Z^p$. All claims follow without divisions or choosing prime-local maps.

Fix a positive primitive triple a+b=c, c>2, with rad factors $R_a,R_b,R_c$ and $R=R_aR_bR_c$. The initial point $(a,b,c,0)$ lies on the graph. Its m-th image is $(a^m,b^m,c^m,D_m)$, where $D_m=a^m+b^m-c^m$ need not vanish. We retain these genuine nonzero defects, rather than normalizing the power triple and introducing the new primes of A7. The graph records the additive equation only at the initial point.

## A11. Integral logarithmic linearization and polynomial cyclotomic transport

Work in the reduced-denominator logarithmic lattice

$$L=R_a^{-1}\mathbb Z\oplus R_b^{-1}\mathbb Z\oplus R_c^{-1}\mathbb Z,\qquad
\delta_m(l)=a^m l_a+b^m l_b-c^m l_c.$$

This is the relaxed logarithmic lattice of A2/A4 and Chapter 18, not a derivation on a number field. For every m≥1, $\delta_m:L\to\mathbb Z$ is integral and surjective: in the indicated lattice basis its row consists of $a^m/R_a,b^m/R_b,-c^m/R_c$, whose gcd is 1. Put $D^{\mathrm{lin}}_m=\mathbb Z$ (a linear defect coordinate; not the scalar D_m) and define

$$C_m^0=L\oplus D^{\mathrm{lin}}_m,\quad C_m^1=D^{\mathrm{lin}}_m,\qquad
\partial_m(l,z)=z-\delta_m(l).$$

At the graph point in A10, $l_i$ are logarithmic tangent values on A,B,C and z is the ordinary derivative of Z. Linearization of $\mathcal F_n$ gives the degree-zero map below with $\alpha=n$, $\beta=n c^{m(n-1)}$. Indeed $d(S^n-C^n)=n(c^m)^{n-1}(dS-dC)$ since S=C on the graph, and $dS-dC=z-\delta_m(l)$.

For an exact cyclotomic lift of these *linear* maps, tensor the lattices with $\mathbb Z[q,q^{-1}]$, and put

$$\alpha_{m,n}=[n]_{q^m}=\sum_{j=0}^{n-1}q^{mj},\qquad \beta_{m,n}=\alpha_{m,n}c^{m(n-1)}.$$

Define chain maps $F_{m,n}:C_m\to C_{mn}$ by

$$F^0_{m,n}(l,z)=(\alpha_{m,n}l,\;\alpha_{m,n}\delta_{mn}(l)+\beta_{m,n}(z-\delta_m(l))),\qquad F^1_{m,n}(z)=\beta_{m,n}z.$$

**Proposition.** The polynomial maps are integral chain maps. They satisfy $F_{mn,k} F_{m,n}=F_{m,nk}$ including every cyclotomic specialization and every finite thickening of it. At q=1 they are the actual differentials just described. This is a polynomial system of maps along the multiplicative indexing monoid; it is not asserted to be a full semilinear absolute shtuka category.

**Proof.** The chain-map identity is $\partial_{mn}F^0=\beta\partial_m$. Both $\alpha_{m,n}\alpha_{mn,k}=\alpha_{m,nk}$ (C1) and $\beta_{m,n}\beta_{mn,k}=\beta_{m,nk}$ hold. In coordinates $(l,w=z-\delta_m(l))$ the map is $(l,w)\mapsto(\alpha l,\beta w)$, proving the composition identity. Since the matrices are global Laurent polynomials in the actual lattice bases, their reductions on any finite collection of cyclotomic layers already come from a single polynomial; no independent choices are glued and no C3 overlap index is omitted. They become isomorphisms after inverting c and $\alpha$; at roots where $\alpha=0$ they are not claimed invertible.

### Kummer realization of the target coefficients

At level m use the torus Kummer algebra $A_m=F[X,Y]/(X^\ell-u^m,Y^\ell-v^m)$, with $u=a/c,v=b/c$, the actual saturated character lines, and the normalized trace metrics of A1/A6. Restrict the comparison of these coefficients to $m,n$ coprime to $\ell$; then the contravariant map $A_{mn}\to A_m$ by $X\mapsto X^n,Y\mapsto Y^n$ (with the variables on the right those at level m) is a genuine integral-closure and trace isometry, with coherent composition. For a character label $\chi$ at level 1 use the label $m^{-1}\chi\bmod\ell$ at level m. Tensor the displayed complexes with these actual lines and use the inverse isometry in the covariant transition. The finite lattices and the Archimedean bounds below are unchanged on tensoring with this isometric line transport. One may also tensor with the entire normalized etale algebra with its product lattice. No Kummer independence is needed. The coefficient transport at n divisible by $\ell$ is not full rank; the untensored graph complex is nevertheless defined for all n.

The surviving comparison on the original Fermat cotangent fiber is the contraction A2, parametrized by an initial horizontal logarithmic value $l\in L$ with $\delta_1(l)=0$:
$$x^iy^j\theta\mapsto (l_a-l_b)x^{i+1}y^{j+1}/\ell^2.$$
It has the finite-place estimate A3. We must not confuse existence of the complex with existence of a small nonzero such horizontal value.

## A12. An independent Archimedean estimate on the actual transport

Use the Euclidean norm $\|l\|_2$ in the rational logarithmic coordinates (not in the lattice basis), give the defect line at level m the norm $|z|/c^m$, and use the maximum of the two norms on $C_m^0$. At finite primes use the indicated integral lattices. These auxiliary norms are fixed by the graph and its projective scale; the intrinsic cotangent metric is unchanged.

**Proposition.** At q=1, and indeed at every complex q with |q|≤1, the graph differentials and transition maps satisfy

$$\|\delta_m\|\le\sqrt3,\qquad \|\partial_m\|\le1+\sqrt3,\qquad
\|F^0_{m,n}\|\le(2\sqrt3+1)n,\qquad \|F^1_{m,n}\|\le n.$$

At every finite place where q is integral the transition maps and differentials have norm ≤1. In particular at q=1 their normalized log upper norms are $O(\log n)$, independently of h=log c and of the support. The same Archimedean operator estimates hold on tensoring with an isometrically transported Kummer character line.

**Proof.** The coefficients of $\delta_m/c^m$ are $(u^m,v^m,-1)$ with absolute values ≤1. Also $|\alpha|\le n$ by the geometric series and $|\beta|/c^{mn-m}\le n$. Therefore for $B=\max(\|l\|_2,|z|/c^m)$ the second component of $F^0$ divided by $c^{mn}$ has absolute value at most
$$n\sqrt3 B+n(B+\sqrt3 B)=(2\sqrt3+1)nB.$$
The first component is bounded by nB. The degree-one estimate is immediate. The finite estimates follow from integrality in the actual lattice bases, not from changing the finite norms. Tensoring by an isometry does not change any norm bound.

Thus a height-free Archimedean estimate is proved for a genuine coherent comparison complex, including the additive defect direction. This is a different statement from a subpower upper bound for the scalar of a nonzero transverse contraction A2.

## A13. The contractible summand and the exact missing transverse slope

The integral change $w=z-\delta_m(l)$ identifies the graph complex with
$$L[0]\oplus[D_m^{\mathrm{lin}}\xrightarrow{1}D_m^{\mathrm{lin}}].$$
The change and inverse have Archimedean operator norms at most $1+\sqrt3$ and are integral isometries at finite primes. The transition maps in these coordinates are diagonal. The second summand is contractible with the displayed metrics, and $H^0(C_m)=L$ via the graph projection.

This is why the excellent transition estimates do not establish the desired slope. At q=1 a compatible horizontal family on the graph has $l_m=m l_1$ and $z_m=\delta_m(m l_1)$. It is integral at every level if and only if $l_1\in L$; requiring initial additivity $z_1=0$ imposes just $\delta_1(l_1)=0$. Thus the horizontal lattice with initial additivity is exactly $K=\ker\delta_1$, not a new supply of small elements. This remains true if one restricts to indices prime to $\ell$ for Kummer transport. In particular, adding all these coherently transported defects imposes no extra arithmetic relation on K.

There is also a homotopy version of this obstruction. Allow any alternative chain transition whose action on $H^0=L$ is the same scalar $\alpha$ and whose degree-one map is $\beta$, with the same source and target complexes. In the split coordinates it necessarily has the shape $(l,w)\mapsto(\alpha l+B(w),\beta w)$ with degree one $\beta$. The difference from the diagonal map is null-homotopic via the degree-minus-one map $w\mapsto(B(w),0)$ from the source degree-one term to the target degree-zero term. If the alternative maps are integral then so is this homotopy. This rules out hidden *individual derived transition* information in such a graph extension; it does not assert that every higher coherent diagram, metric filtration, or different complex is trivial.

To obtain the actual transverse comparison, quotient K by the radial line $\mathbb Z(1,1,1)$ (which is primitive in L since $\gcd(R_a,R_b,R_c)=1$). The functional $W(l)=l_a-l_b$ vanishes precisely on the rational radial line inside K; its integral kernel is that primitive line. For every $l\in K$, the denominator restrictions at p|a,b imply $v_p(W)\ge-1$, while at p|c the identity $aW=c(l_c-l_b)$ implies $v_p(W)\ge v_p(c)-1$. Hence $W\in(c/R)\mathbb Z$. Conversely Bezout on $R_a,R_b$ gives $l_a=m/R_a,l_b=n/R_b$ with $mR_b-nR_a=c/R_c$; then $W=c/R$ and $l_c=(a l_a+b l_b)/c\in R_c^{-1}\mathbb Z$ by the same divisibility at primes over c. Thus

$$\boxed{W(K)=(c/R)\mathbb Z.}$$

This is exactly the earlier arithmetic quotient/CRT benchmark (A4, Chapter 18), now computed for the horizontal sections of an actual coherent Frobenius complex. Tensoring K with $\mathcal O_F$ gives image $(c/R)\mathcal O_F$ by flatness; for nonzero W there the mean log absolute value over all embeddings is at least $\log(c/R)$ by the nonzero integer norm of an algebraic integer. Independent copies do not improve the normalized determinant: a full-rank matrix of rank s of such values has determinant in $(c/R)^s\mathbb Z$ and absolute value at least $(c/R)^s$. This is an exact lattice statement, not an impossibility theorem for nonlinear or higher coupled constructions.

The independent bound in A12 therefore lives on the ambient graph. Imposing additivity and selecting a nonzero quotient generator is still precisely where the target inequality is hidden. In particular a proof using the mere boundedness of these chain maps, or the contractibility of the auxiliary summand, would be circular.

## A14. Two attempted splittings fail for independent reasons

We tried to pass A12 to the additive kernel by a bounded retraction. The following explicit obstructions locate the cost; neither assumes abc.

### Integral splittings can have a power-size Archimedean cost

Any integral right inverse $s:\mathbb Z\to L$ to $\delta_1$ has nonzero $s(1)$ and therefore $\|s(1)\|_2\ge 1/\max(R_a,R_b,R_c)$. Giving the target the norm $|z|/c$ as in A12 yields

$$\|s\|_\infty\ge c/\max(R_a,R_b,R_c).$$

This can be at least $\sqrt c$ on infinitely many primitive triples: take the squares of the legs and hypotenuse of a primitive Pythagorean triple, for example $a=(m^2-1)^2,b=(2m)^2,c=(m^2+1)^2$ for even positive m≥2. Each radical is at most the corresponding square root, and the family is primitive. Thus a height-independent, or arbitrarily small subpower, **integral** right inverse cannot exist for this additive quotient on all triples. In particular a chain homotopy contraction of the two-term complex $[L\xrightarrow{\delta_1}D_1^{\mathrm{lin}}]$ onto its kernel, integral on these lattices, must pay this norm in its degree-minus-one homotopy: the homotopy equation at degree one supplies a right inverse. This argument concerns integral splittings, not all rational maps with bounded poles.

### Fixed rational orthogonal splittings instead create large new prime costs

Take any fixed symmetric positive definite rational inverse metric matrix H on the three logarithmic coordinates. The least-norm real section of $\delta_1$ is
$$s(1)=\frac{Hw}{w^{\mathsf T}Hw},\quad w=(a,b,-c)^{\mathsf T}.$$
Its Archimedean norm as a map from the line of norm $1/c$ to the fixed H-inverse metric is bounded by a constant depending only on H, since $w^{\mathsf T}Hw\ge\lambda_{\min}(H)c^2$. Multiplying H by a positive integer does not change the section, so assume H integral.

**Proposition.** For infinitely many primitive positive triples with a=1, this rational section has a local pole at a prime $p\nmid abc$ with $\log p\ge h-\log4$. The same holds for the orthogonal projection $1-s\delta_1$ onto K. Thus this natural uniformly Archimedean-bounded splitting cannot be uniformly integral outside the reduced conductor, or have a sublinear additional finite positive log-norm loss.

**Proof.** The polynomial $f(B)=(1,B,-1-B)H(1,B,-1-B)^{\mathsf T}$ is a positive definite quadratic with nonzero discriminant (its two linear-vector directions are independent, so its real minimum is positive). Infinitely many primes divide its nonzero values: if they belonged to a finite set with product M, then $f(f(0)Mn)/f(0)$ would be an integer congruent to 1 modulo each of them, yet unbounded. Exclude primes dividing $2\det H$, the leading coefficient, the discriminant, $f(0)f(-1)$, or any fixed exceptional set. Choose a simple root $b_0\bmod p$ of f, with $b_0\ne0,-1$. Among $b_0+p,b_0+2p$ (taking $0\le b_0<p$), choose b with $v_p(f(b))=1$, possible since the root is simple. Put c=b+1. Then $p\nmid abc$, $c<3p+1\le4p$. Since H is invertible modulo p and w is nonzero, at least one entry of Hw is a unit. The section has local norm exactly p in the standard lattices at this good prime. Since every coordinate of w is a unit, some entry of the projection matrix also has denominator exactly p (the integral identity matrix cannot cancel a valuation -1 term). This proves the claimed new-prime loss. The argument includes the Euclidean metric H=I.

For a simple alternative rational splitting $s(1)=(0,0,-1/c)$ the Archimedean operator norm is exactly 1, but at p|c the logarithmic lattice already allowed $1/p$, and the remaining pole has order $v_p(c)-1$. Thus avoiding new primes by this direct section restores the original thickness loss.

## A15. Refined research task

The graph complex gives a true algebraic Frobenius system allowing additive defects, its integral cyclotomic compatibility, and a height-independent Archimedean operator estimate. However, the defect direction is contractible and the actual transverse quotient retains the full known minimum c/R. The attempted integral and rational orthogonal transfers are provably inadequate.

1. Construct a *noncontractible* correction complex (or a geometric norm on the relative transverse quotient) in which primes genuinely interact. A useful candidate must not be a graph of an unconstrained defect variable with an identity differential. If using cyclotomic thickening, track the actual integral lattices and overlap indices, not only the generic diagram.
2. Seek a mechanism selecting a nonzero quotient class with Archimedean log norm $\le\delta h+C_\delta$ for every $\delta>0$, not merely a bounded linear operator on the ambient complex. Any use of Hodge-theoretic projections must independently control denominators at good primes; A14 gives an adversarial family.
3. Test the construction against the horizontal lattice calculation, its extension/tensor versions, and the previous A7/A8 power-orbit obstructions. If the remaining proposed theorem is just $c/R\le c^\delta e^{C_\delta}$, identify the genuinely independent geometric input before claiming progress on abc.
4. Keep route S021 independent. The user-facing GP, stable-metric effectivity, and spectral foundations remain open.

## Verification

Run the accompanying standard-library script [check_coherent_defects.py](../computations/check_coherent_defects.py). Actual local run with Python 3.13.5: 398 primitive ordered triples (1≤a,b≤25, excluding (1,1)), 19,104 chain/cocycle evaluations (q=-2,0,1,2), 5,000 scheme composition/Frobenius evaluations, 20 primitive Pythagorean-square tests, and 140 new-prime orthogonal-splitting examples; all passed. These checks complement the written identities; they do not prove an asymptotic norm estimate. No Lean verification or independent proof review yet.
