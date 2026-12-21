# Varying the Witt parameter in a residue class

Fix an odd prime \(p\), an integer \(n\ge1\), and a nonzero residue class of \(q\) in \(\mathbb F_p\) of multiplicative order \(e\). At \(p=2\) take instead \(q\in 1+4\mathbb Z_2\) and \(e=1\). This result concerns the original forward map \(B_n(q)\) between the fibers at \(q^n\) and \(q\) in the given trivialization. It extends the [fixed-root calculation](all-weight-smith.md) by giving an integral normal form over the entire indicated parameter set, with exact information about which sectors degenerate.

Write \(\eta=q^e-1\). In the \(p\)-typical sector indexed by \(k\), \(p\nmid k\), the map is the following operation followed by a continuously varying integral automorphism of that sector:
\[
\begin{array}{c|c}
\text{sector}&\text{operation in ghosts }j\ge0\\ \hline
e\mid k & n \text{ in every degree}\\
e\nmid k,\ e\nmid nk & 1 \text{ in every degree}\\
e\nmid k,\ e\mid nk & n\eta p^j\text{ in degree }j .
\end{array}
\]
The automorphisms respect all weight cutoffs. In particular, if \((n,e)=1\), the weight-\(D\) cokernel is isomorphic over the condensed parameter set to the constant family with the [Smith profile at the Teichmüller root](all-weight-smith.md). The last row, when present, isolates a genuine varying operator and is not an assertion that the Smith profile is constant across the collision \(\eta=0\).

## A criterion for a unit in the \(p\)-typical Witt ring

A sequence \(u_j\in\mathbb Z_p\) is the ghost sequence of a \(p\)-typical Witt vector over \(\mathbb Z_p\) if and only if \(u_j-u_{j-1}\in p^j\mathbb Z_p\) for \(j\ge1\). For clarity, this follows directly from \(\sum_{i\le j}p^i x_i^{p^{j-i}}\): one has \(x^{p^a}-x^{p^{a-1}}\in p^a\mathbb Z_p\) by Fermat and induction. This gives necessity; the same congruence against the already chosen coordinates gives the unique next coordinate by division by \(p^j\). If the ghost sequence varies continuously in a parameter, these recursive divisions on \(p^j\mathbb Z_p\) are continuous too. The vector is a unit if \(u_0\) is a unit, since the congruence then makes all ghosts units and the inverse ghosts satisfy the same conditions. Multiplication by this vector acts integrally on the entire graded coordinate sector, one polynomial of the original weight at a time; it is not diagonalized by rationalizing the lattice.

For \(x\) near 1 set \(L(x)=\log(x)/(x-1)\) with \(L(1)=1\). The series \(\sum_{a\ge0}(-1)^a(x-1)^a/(a+1)\) shows it is unit-valued on \(1+p\mathbb Z_p\) for odd \(p\), and on \(1+4\mathbb Z_2\). It is 1-Lipschitz in the \(p\)-adic norm on the former, and loses at most one power of 2 on the latter. Indeed the difference of the \(a\)-th powers contains \(x-y\) and has an additional valuation at least \(a-1\) (odd \(p\)) or \(2(a-1)\) (at 2). Subtract \(v_p(a+1)\); the bounds are respectively nonnegative and at least \(-1\). The power series converges uniformly on these sets.

## Applying the criterion to the literal multipliers

Put \(x_j=q^{kp^j}\), so the true ghost multiplier is \([n]_{x_j}\). For odd \(p\), \(x_j-x_{j-1}\) is divisible by \(p^j\), since \(q^{p-1}\in1+p\mathbb Z_p\) and raising a principal unit to \(p\) increases the precision by one. In the stated dyadic region the difference is divisible by \(2^{j+1}\) by the same binomial argument on \(1+4\mathbb Z_2\).

* **Active sector.** The unit ghosts that remain after extracting \(n\) are \(L(x_j)/L(x_j^n)\). This identity is just \(\log(x_j^n)=n\log(x_j)\), extended at \(x_j=1\). The stated precision and Lipschitz bounds give the ghost congruences, including at the dyadic boundary.
* **Noncolliding inactive sector.** Both \(x_j-1\) and \(x_j^n-1\) are units. The polynomial \([n]_{x_j}\) gives a continuous unit ghost sequence by the congruence for \(x_j\).
* **Colliding inactive sector.** Here \(z=q^e\) is a principal unit, \(d=kn/e\) is an integer, and \(x_j-1\) is a unit. The residual unit ghosts are
\[
 u_j=\frac{k}{e}\,
       \frac{L(z)}{L(z^{d p^j})}\,
       \frac1{x_j-1}.
\]
The formula follows by factoring \(z^{dp^j}-1\), initially for \(z\ne1\) and then by continuity. The same Lipschitz bound and \(p^j\) congruences apply to all its factors. The extracted ghosts \(n\eta p^j\) themselves satisfy the Witt congruences because \(\eta\in p\mathbb Z_p\). Thus the formula extends through \(\eta=0\), where all ghosts of the extracted operator vanish. This case occurs only for odd \(p\).

Rational ghost equality certifies these exact equalities of integral polynomial operators. They apply pointwise to continuous parameters \(S\to \mathbb Z_p^\times\). The unit coordinate changes and their inverses vary continuously, and commute with restriction to any profinite test space. Hence this is a family isomorphism of the finite-weight comparisons rather than only a statement about Smith forms at each point. For \((n,e)=1\) the resulting constant family has the ordinary and derived reductions of the fixed-root calculation. No compatible choice of Smith basis for the other marked maps is implied. At \(p=2,q\equiv3\pmod4\) this normal form cannot hold as stated: \(n=2,k=1,j=0\) has multiplier \(1+q\) of valuation at least two, not the valuation one of the model.

## A consequence at collision

If \(\eta\ne0\), the map is injective with finite cokernel in each finite weight. Its length is the sum, over all labeled monomials in the \(p\)-typical variables of that weight, of the contributions of their factors: \(v_p(n)\) for an active factor, zero for a noncolliding inactive factor, and \(v_p(n)+v_p(\eta)+j\) for the factor \(Y_{k,j}\) in a colliding sector. This is the determinant in the rational ghost monomial basis, computed on the integral comparison. It gives the coefficient of \(v_p(\eta)\) exactly, with no claimed Smith list across collision. At \(\eta=0\) the rank drops by the number of such monomials containing at least one colliding factor; that is the zero-entry rule in the fixed-root calculation.

The [native replay](check-varying-parameter.js) adds 660 checks at integral parameters not assumed to be roots of unity on the noncollision locus, and verifies the dyadic counterexample. It also verifies 680 exact colliding-sector unit congruences by integer cross multiplication. The uniform family result is proved by the congruence argument, not extrapolated from those checks.

For a common coordinate change that preserves all compositions and also covers \(q\equiv3\pmod4\) at \(p=2\), see the [simultaneous comparison of the two marked maps](coherent-marked-comparison.md).
