# AP21–AP23 — Wild stable residues, intrinsic monodromy multiplicity and independent-column saturation

**Status:** exact normalized residue-divisor calculation on semistable models, rational local filtered (phi,N) parameters and a restricted multiplicity construction/obstruction. Integral Hyodo–Kato-to-filtered comparison and the real Hodge metric for the higher extensions remain open. No all-place AP4 inequality. Independent review and priority verification pending.

Notation as in [AP19–20](09-eisenstein-arithmetic-lattice.md). In particular $d'_p=\max(0,v_p(abc)-4{\bf1}_{p=2})$. The doubled Asakura class of AP11 is $\beta=2\{f,g\}$ with
$$
f=\frac{y+z(z-1)}{y-z(z-1)},\qquad g=\frac{(z-1)^2}{x-1}.
$$
The doubling removes the horizontal tame symbols, by AP11. All valuations in the statements below are normalized by $v_p(p)=1$, also after a local field extension.

## AP21. The entire stable residue cycle, including wild 2

**Proposition.** On a split semistable model after local extension, the normalized residue-divisor cochain of $\beta$ is zero in channels $a,c$ and at all potentially good places. At a potentially multiplicative prime in channel $b$ it has absolute value $2d'_p$ on each oriented edge of the Tate cycle (orientation may be chosen so the value is positive). Equivalently, on each normalized component of the split minimal semistable model the vertical residue divisor has two terms at the two branches of the nodes, with opposite coefficients of magnitude $2d'_p$. With integer rather than normalized valuation multiply these coefficients by the ramification degree. At 2 this is the stable correction $2\max(0,v_2(b)-4)$, not the uncorrected contact depth $2v_2(b)$.

This concerns the stable model; it does not assert equality with the individual residue functions on every component of the original additive minimal regular model. One may extend locally further to separate torsion positions and obtain a cycle of length at least four. No such extension is imposed globally. The residue-divisor cochain is unchanged by subdivision and zero on attached trees.

**Proof.** At potentially good reduction use a smooth proper model after extension. On its special fiber the vertical tame symbol has divisor zero: the Gersten residue differential squares to zero and the horizontal residues of $\beta$ are trivial. Thus its function is a constant, in a finite residue field and hence torsion. Further regular blowups yield a tree, on which a harmonic cochain is zero.

At potentially multiplicative reduction use split Tate uniformization with parameter $q$, length $L=v_p(q)=2d'_p$. We use the usual circle skeleton parametrized by $t=v_p(u)\bmod L$; rational function valuations are continuous piecewise linear there with slope jumps from the divisor. This is the annular Laurent-series slope formula, or the slope formula of Baker–Payne–Rabinoff. For the tame regulator's harmonicity and its equality with the normalized valuation of the boundary rigid regulator, see A. Pál, *A rigid analytical regulator for the K2 of Mumford curves*, [Theorem 5.13 and Proposition 4.6](https://ems.press/content/serial-article-files/41102).

The zeros of $f$ are two halves of $T_1$ with $z=1\pm\sqrt{1-x}$ and $y=-z(z-1)$; the poles are their negatives. They are simple and distinct over characteristic zero. In fact substitution into the cubic gives these two roots, addition of $T_0$ maps one zero to the other by $(z,y)\mapsto(x/z,-xy/z^2)$, and doubling either zero gives $T_1$ by the tangent formula. At the points $O,T_0,T_1$ the apparent additional zeros/poles cancel, as is also seen with their local parameters. Thus $\operatorname{div}(g)=4(T_1-O)$ and $f(-P)=1/f(P)$.

AP19 identifies the isolated torsion point as the one represented by $-1$ (identity component), and the other two by the two square roots of $q$ (opposite component). If $T_1$ is the isolated point (channel $a$), its halves are at positions $0,L/2$, and their negatives have the same positions. Hence the tropical valuation of $f$ has no slope jumps. If $T_1$ is not isolated and $T_0$ is also not isolated (channel $c$), the zeros have positions $L/4,3L/4$, since translation by $T_0$ interchanges the positions. Again the poles cancel them on the circle. In both cases the continuous periodic affine function is constant; the identity under negation makes it zero. Thus both valuation and slope of $f$ are zero on every open edge, and the tame cochain vanishes.

In channel $b$, $T_0$ is isolated and $T_1$ is not. Both zeros lie together at $L/4$ or $3L/4$ and both poles at the opposite position. The jumps are of absolute value 2. Antisymmetry under $t\mapsto -t$ gives value 0 at $0,L/2$; consequently the slope of $f$ on $0<t<L/4$ is $+1$ or $-1$, and its valuation is $\pm t$. For generic annular points there, the Tate X-series gives $v_p(X(u))=t$, while $X(T_1)$ has valuation at least $L/2$ and $X(T_1)-X(T_0)$ has valuation $-2v_p(2)$. The Legendre affine change therefore gives $v_p(z-1)=t+2v_p(2)$. Using the exact cross-ratio contact formula $v_p(1-x)=L/2+4v_p(2)$ from AP19 gives
$$
v_p(g)=2t-L/2.
$$
For valuations $F(t),G(t)$ of two functions on an open annulus the order of the tame residue at its node is, up to orientation, $G F'-F G'$. This follows by writing the leading terms at a Gauss component as scalar times a monomial and using the tame-symbol formula; with integer valuations the corresponding coefficient is multiplied by the local ramification degree. Thus on this edge the coefficient for $\{f,g\}$ has magnitude $L/2$, and for $\beta$ it has magnitude $L$. The horizontal residues are trivial, so the tame cochain is harmonic (also Pál Theorem 5.13). A harmonic cochain on the cycle is constant in a coherent orientation; any attached tree has zero cochain. This proves the proposition for all components after semistable reduction, including at the wild prime. QED.

The normalized harmonic coefficients, rather than a list counting arbitrarily many subdivisions of the same edge, are the intrinsic stable residue data. They have common depth denominator dividing $2M'$ after depth normalization; AP13's square-root budget therefore survives wild residue-divisor stabilization. This is a calculation of divisors, not of their unit constants or an integral full syntomic regulator.

## AP22a. Intrinsic rational filtered Frobenius and monodromy

The following uses the standard Tate filtered (phi,N)-module calculation and the Colmez–Fontaine equivalence between semistable representations and weakly admissible filtered (phi,N)-modules; see Brinon–Conrad's notes on p-adic Hodge theory and O. Brinon, *Filtered (phi,N)-modules and semi-stable representations*, §§3.1–3.3, and the local Euler characteristic formula and Tate duality. Fix a finite extension $K/\mathbb Q_p$ where $E$ is split Tate, and write $K_0$ for its maximal unramified subfield. Choose signs of the Tate bases consistently; changing the convention for monodromy changes signs but not the lattice estimates below. With $H=T_p E\otimes\mathbb Q_p$, the standard Tate basis $t_0,t_1$ of $D_{\rm st}(H)$ has Frobenius eigenvalues $1,p^{-1}$ and $Nt_0=L t_1,Nt_1=0$ in normalized valuation convention. Its filtration line is specified by the logarithm of $q$ (with the branch $\log_p p=0$). This normalization of N is the one corresponding to the normalized Kummer valuation.

For $V_k=\operatorname{Sym}^k H(1)$, $k\ge1$, take the basis $b_j=t_0^{k-j}t_1^j\otimes t_{\rm Tate}$, $0\le j\le k$. Then
$$
\phi b_j=p^{-j-1}b_j,\qquad Nb_j=L(k-j)b_{j+1},\qquad \operatorname{Fil}^0 V_{k,K}=0.
$$
Here and below the Frobenius formulas denote a semilinear map, and $Nb_k=0$. Consider any rational Galois extension of $\mathbb Q_p$ by $V_k$. It is semistable over $K$. More explicitly, its filtered module has a unique phi-fixed lift $e$ of 1, and its remaining parameters are
$$
Ne=z b_0,\quad z\in\mathbb Q_p,\qquad \operatorname{Fil}^0=\langle e+u\rangle_K,\quad u\in D_{\rm st}(V_k)\otimes_{K_0}K.
$$
The filtration in other degrees is obtained by adjoining the inherited filtration on $V_k$.

To prove this exhausts extensions, first work in the filtered module category. The lift exists uniquely because $\phi-1$ is invertible on the underlying $\mathbb Q_p$-space of $D_{\rm st}(V_k)$: all its slopes are strictly negative. The relation $N\phi=p\phi N$ forces $Ne$ into the one-dimensional rational $p^{-1}$ eigenspace. Since $\operatorname{Fil}^0 V_{k,K}=0$, the displayed filtration lift is unique. Conversely any such $z,u$ define a nilpotent monodromy and a strict filtered extension; weak admissibility follows from additivity of the Hodge and Newton degrees and the weak admissibility inequalities on the intersection and image of each subobject. Hence the semistable extension space has dimension $1+(k+1)[K:\mathbb Q_p]$ and injects into Galois cohomology. The Tate filtration of $V_k$ has graded characters $\mathbb Q_p(i+1)$ for $0\le i\le k$, so $H^0(V_k)=0$ and $H^0(V_k^*(1))$ is exactly one-dimensional (the dual of its quotient). Local duality and the Euler characteristic formula give the same dimension for $H^1(K,V_k)$. The injection is therefore an isomorphism.

Projection to the Tate quotient $\mathbb Q_p(1)$ identifies $z$ with the normalized valuation of the projected Kummer class, up to the fixed sign convention; the coefficient $u_0$ of $b_0$ is its logarithm with the fixed branch, by the usual Kummer filtered-module calculation. For the AP19 classes with $\ell=p$ this proves that the actual monodromy extension parameter is $d'_p\delta_{ij}$ at channel $i$ (up to a common sign).

For the AP11 class, $H^1(E)(2)\simeq H(1)$ by polarization, so $k=1$. The étale weight-quotient map on its regulator is the map $\tau_\infty^{\rm et}$ of Asakura, *Surjectivity of p-adic regulator on K2 of Tate curves*, [arXiv:math/0502222v3](https://arxiv.org/abs/math/0502222), §4.2, Lemmas 4.2–4.3 and Theorem 4.4. Its valuation is the coefficient of AP21, up to orientation. For clarity, the comparison here uses the common boundary tame-symbol formula: Theorem 4.4 identifies the quotient modulo $p^n$ in the completed Tate Gauss field with the product of ordinary tame symbols inside the boundary disc on rational functions. In that Gauss field approximate the nonzero functions by rational functions to arbitrary precision. Sufficiently close ratios are $p^n$-th powers by Hensel's lemma, so the computation agrees modulo $p^n$. The boundary regulator of Pál is the continuous extension of this same product on rational functions; its valuation equals the vertical residue cochain by his Theorem 5.13. Passing through every $n$ gives the normalized Kummer valuation. This identifies the monodromy coordinate without requiring a good-reduction syntomic comparison at 2. In particular for $\beta$ the absolute value of $z$ is $2d'_p$ at the b cusp and zero at the other two cusps.

For potentially good reduction choose a local field of good reduction. The analogous rational assertion is crystallinity of the extension: the pure crystalline $V_k$ has strictly negative Frobenius slopes and $\operatorname{Fil}^0=0$; its dual twist has no invariants by the Weil weights (also for $k=1$). The filtered crystalline extensions are parametrized by $u$ only, of dimension $(k+1)[K:\mathbb Q_p]$, which again equals the Galois cohomology dimension. This gives rational local comparison parameters also in the potentially good dyadic cases.

These results describe the intrinsic **rational** local Frobenius and monodromy and their extension coordinates. They do not bound all filtration parameters $u_j$. For $\beta$ the quotient logarithm is bounded in a split field of degree at most two: the weight projection of its integral K2 regulator belongs to completed integral Kummer cohomology; the logarithm of a unit is integral there (use the logarithmic series on principal units and $e\le2$), and the logarithm of a uniformizer is integral up to division by $e$. In particular the normalized norm of $u_0$ is bounded independently of depth. There is no corresponding estimate here on the kernel of the quotient, such as $u_1$ for $\beta$. The chosen Tate eigenlattice is not asserted to equal the integral Hyodo–Kato, Breuil or de Rham lattice. These distinctions prevent using the rational classification as an all-place norm theorem.

## AP22b. A new intrinsic local multiplicity mechanism

Use the simultaneous extension of $\mathbb Q_p^{s_x}$ by $V_k$ given by the actual independent classes of AP19. At any active prime $p$ in channel $i$, the phi-fixed lifts $e_j$ satisfy $Ne_j=d'_p\delta_{ij}b_0$, choosing signs coherently. Normalize by $N_0=N/d'_p$. In the eigenbasis,
$$
N_0e_i=b_0,\qquad N_0b_j=2(k-j)b_{j+1}.
$$
The columns consisting of all the top lifts and $N_0^j e_i$ for $1\le j\le k+1$ are full rank $s_x+k+1$. The latter are diagonal multiples of the pure basis with exact factors
$$
C_{k,j}=2^{j-1}k!/(k-j+1)!,\qquad
Q_k=\prod_{j=1}^{k+1}C_{k,j}.
$$
These are nonzero integers dividing $2^k k!$; the local carrying colength in the specified Tate eigenlattice is $v_p(Q_k)\log p$, with **no depth factor**. Individual column divisions by $C_{k,j}$ produce that eigenbasis, with inverse operator cost bounded by the prime factors of $2^k k!$. Summing the original colengths over all active places and even weights through $K$ costs at most $O(K^3\log(2+K))$, which is $o(h)$ at the cutoff of AP20. The common rational depth denominator $M'$ costs only $O(\sqrt{1+h})$ in operator norm.

This is a genuine arithmetic monodromy mechanism, rather than the geometric Higgs contraction of AP17. It avoids AP18's depth-weighted determinant in these local eigenlattices. However it does not yet produce simultaneous rational columns with controlled archimedean or filtered norms: the top phi-fixed lifts and the pure Tate bases are local; their change to the actual global de Rham/filtration metric includes the unknown $u_j$. At good places there is no nonzero N. No condition that each evaluated global section be an exact off-leg Frobenius image is imposed.

## AP23. Independent primitive column saturation of the previous Higgs mechanism

There is a sharper obstruction for AP17 even when every column is independently divided by its primitive content. Retain the AP17 notation, and work at an odd prime with $v_p(k)=d>0$, $l$ a unit in the stable unit frame; $m\ge2$ and $R_m=\binom{m+2}2$. For the column $B_{r,j}$ put $n=m-2r$, $q_j=\lceil j/2\rceil$. Every coefficient has $k$-power at least $q_j$. There is a specific monomial with $w$-degree $j\bmod2$, $v$-degree $r+\lfloor j/2\rfloor$, arising only from the $ev$ term of every invariant seed. Its coefficient, up to a unit, has valuation
$$
d q_j+v_p\binom{n}{n-q_j,\ j\bmod2,\ \lfloor j/2\rfloor}.
$$
The multinomial valuation is at most $2\lfloor\log_p m\rfloor$ by the factorial floor formula. Thus the valuation of the content is between $dq_j$ and $dq_j+2\lfloor\log_p m\rfloor$. The same calculation holds over a local extension, with valuations normalized by its ramification degree.

Set $A_m=\sum_{r=0}^{\lfloor m/2\rfloor}(m-2r)(m-2r+1)=\sum_{r,j}q_j$. AP17's determinant gives the remaining colength after maximal independent primitive scalar saturation:
$$
\log[\Lambda_p:\langle B^{\rm prim}\rangle_p]\ \ge\
\big((E_m-A_m)d-2R_m\lfloor\log_p m\rfloor\big)\log p.
$$
Here the index is normalized if a local extension is used. At $p>2m$ equality holds because both the binomial and $C_m$ are units. Direct summation gives $E_m-A_m=n(n+1)(4n-1)/6$ for $m=2n$, and $n(n+1)(4n+5)/6$ for $m=2n+1$. In particular $E_m-A_m\ge mR_m/12$ for all $m\ge2$. The case $m=1$ has no such positive lower bound and is excluded.

At an odd denominator prime of depth $d_p$, take a stable unit frame $w'=p^{-d_p/2}w$, $v'=p^{d_p/2}v$ (allow the indicated local extension to interpret the scalars). The integral normalization $p^{d_p}N$ has first arrow of valuation $d_p/2$ and second arrow a unit. The invariant seed in this frame differs by a scalar from the same invariant formula. Since the columns are homogeneous in any common scalar normalization of N, primitive scaling cancels that normalization entirely. Therefore for $a=1,c=q^n$ with odd prime $q$, the residual colength divided by $mR_m$ is at least
$$
h/24-2\log(m)/m
$$
for every $m\ge2$, even with independent scalar division of all columns. At the analogous numerator families $a=q^n,b=1$ the lower bound is $h/12-O(1)-2\log(m)/m$. These are restrictions on this family, not on all higher arithmetic correspondences.

Arbitrary mixing, rather than scalar division, can saturate the whole graded lattice; it does not solve the short-family/positive-slope problem in the fixed AP18 metrics. For example take $a=1,c=q^{2n}$, $q$ odd. In the split monomial metric a monomial $e^i w^j v^k$ has weight $u=j-k$. The integral generator in the full rational intersection lattice has scalar $c^{-u/2}2^{-\lfloor u\delta_2\rfloor}$, where $\delta_2$ is the AP16 dyadic stable exponent. Its archimedean length is this scalar times $\|\omega\|_\infty^u$ (use the exact polarization-dual frame). For large $h$, every generator with $u\le0$ has length at least one, because $\|\omega\|_\infty=O(\sqrt{1+h})$. The monomials are orthogonal; every integral vector of length strictly less than one is supported entirely on positive weights. These have rank strictly less than $R_m/2$, uniformly in $m$. In particular arbitrary integral mixing does not give a near-full-rank family of short sections in these fixed metrics. The full saturated split lattice also has the negative Hodge quotient $v^m$, with degree $-m h_F(E)$, so it cannot be declared to have a nonnegative minimum quotient slope without charging that change.

The positive arithmetic lattice of AP20 and the intrinsic local construction of AP22 avoid this specific fixed split construction. But neither yields a comparison with a negative Hodge-height main term and controlled all-place covolume. In AP4 the missing target is the reduced-support line $\mathcal B$ of degree $\log R$, not the geometric line $J$ of degree $h$. The product formula and AP3c still preclude identifying these by a uniformly logarithmic-cost rational isomorphism. The new class lattice has an independent two-sided sublinear coefficient-metric comparison; the real regulator metric, the kernel of the local Kummer projection and the global Hodge-biased twist-volume comparison remain to be established.

See [CP-C05](../../checkpoints/F0-5c-C05-eisenstein-monodromy.md) for precise verification and next obligations.
