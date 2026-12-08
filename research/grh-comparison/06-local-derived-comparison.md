# 06 — Local normalized boundary comparison and the central-cone obstruction

**Track:** F0.5c-D, coordinated with C and A, issue #10. **Status:** exact local Galois-lattice calculations, a refinement of the large-prime Breuil evaluation range using AP25b, and obstructions to ordinary cross-weight monodromy and to the isolated rational commutator cone. No global Hodge/transverse map. Independent expert review pending.

Inputs: [AP19–20](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/8c3f1cf5336cc7148de23c90508220b1b1c821a7/research/additive-period-geometry/09-eisenstein-arithmetic-lattice.md), [AP22](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/8c3f1cf5336cc7148de23c90508220b1b1c821a7/research/additive-period-geometry/10-wild-monodromy-and-saturation.md), [AP25–26 at CP-C06](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2c35e4858de0db4fa2349d3f22441c8ae95fef54/research/additive-period-geometry/12-integral-filtered-comparison.md), [A12/A61](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/17c7e8e8aeb76b9e414e7bbab152ef3bef92e755/checkpoints/F0-5c-A12-chart-phase-central-splitting.md), [A13](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4b1fcab8b7de40578627ff8c08faa16463260fd2/checkpoints/F0-5c-A13-chart-curvature-cohomology.md).

## GT7. Even-weight local descent on the original base and the improved Breuil range

Retain the primitive positive Legendre triple and even $k\ge2$ of AP19. For every active $p$, its $j$-invariant has negative valuation and the Tate parameter $q\in\mathbb Q_p$ has $v_p(q)=L=2d'_p$. Tate uniformization gives an elliptic curve $E_q$ with this $j$ and split multiplicative reduction over $\mathbb Q_p$. The actual curve $E$ is a quadratic twist of $E_q$: $j$ is neither 0 nor 1728, so the automorphisms preserving the origin over the algebraic closure are just $\{\pm1\}$. This applies also at 2 in characteristic-zero local fields. See Silverman, *The Arithmetic of Elliptic Curves*, 2nd ed., Appendix C, Theorem 14.1(b),(d), and *Advanced Topics*, V.5.3–4. In particular for **even** $k$,
$$
\boxed{T_{\ell,k}=\operatorname{Sym}^k T_\ell E(1)
\simeq \operatorname{Sym}^k T_\ell E_q(1)}
$$
as integral $G_{\mathbb Q_p}$-lattices, for every $\ell$, since the sign ambiguity disappears in the even power. This is canonical relative to the Tate parameter and uniformization convention; any two origin-preserving isomorphisms differ by sign. It neither claims integral isomorphism of the elliptic models nor applies to the odd-weight AP11 mixed regulator.

The AP19 Tate-quotient test can therefore be taken over the original $\mathbb Q_p$ for these even classes. Restriction to a quadratic splitting field followed by the normalized valuation gives the same answer: the integer local valuation under restriction is multiplied by its ramification index. Thus the original-base valuation of an integral projected Kummer class is integral at every coefficient prime. In particular the factor 2 allowed for the splitting field in CB2 is not needed for this even-weight case. One can replace its upper coordinate lattice $(2g_i)^{-1}\mathbb Z_\ell$ by $g_i^{-1}\mathbb Z_\ell$; the weaker CB2 bounds remain sufficient for CB9–12.

For $\ell=p$ the rational semistability argument in AP22a now applies over $\mathbb Q_p$ itself to every extension of the trivial representation by $V_{p,k}=T_{p,k}[1/p]$. Apply AP25b's Breuil-lattice proof to the actual integral extension in this identification, with $e_K=1$, $K_0=K=\mathbb Q_p$, uniformizer $p$ and branch $\log_p p=0$. Its small-weight strict exactness theorem is needed: Čoupek–Gazaki–Marmora, [arXiv:2603.26035v3](https://arxiv.org/abs/2603.26035), Corollary 3.8 and Theorem 3.10, $r=k+1<p-1$. We checked Corollary 3.8 directly in the PDF, including exactness on the filtration. The remaining recurrence and pure lattice identification are those of AP25b, not an asserted general theorem about integral semistable models.

The evaluation bound for a positive power $U^j$ in that proof becomes
$$
\frac{p-2}{p-1}j-(i+1)v_p(j)
$$
in coefficient $i$, $0\le i\le k$. This is strictly positive for all $j\ge1$ as soon as $p>k+2$: if $v_p(j)\ge1$ use $j\ge p v_p(j)$ and $p(p-2)/(p-1)>k+1$. The constant term bound and all the hypotheses on the weights in AP25b are unchanged. Consequently the claimed actual endpoint evaluation lattice and integral splitting-coordinate conclusions of AP25b hold for the even weights already at **all active $p>k+2$**, with no local quadratic base change. The good-prime statement AP25a has the same threshold. AP25c's depth-independent rational filtration bound can use $K=\mathbb Q_p$ for every fixed small active prime, including the potentially multiplicative dyadic cases. It is still non-effective and does not identify a canonical integral small-prime log-crystalline or Breuil–Kisin model lattice. At the potentially good dyadic cases there is no such Tate model.

## GT8. Actual continuous inertia at $\ell\ne p$ and a common normalized boundary matrix

At an active prime $p$, let $\ell\ne p$. Let $W_{\ell,k}^{\rm int}$ be an actual integral simultaneous extension with pure sublattice $T_{\ell,k}$ and top quotient $\mathbb Z_\ell^{s_x}$, using any integral lifts of the AP20 classes $D_k\gamma_{k,i}^{(\ell)}$. Its rational extension is specified by those classes; a possible torsion ambiguity of integral lifts does not affect the results below. All estimates are uniform for these integral lifts.

In the actual integral Tate basis $t_0,t_1$ (a lift of the quotient and a cyclotomic generator), let $b_j=t_0^{k-j}t_1^j\otimes t_{\rm Tate}$, $0\le j\le k$. The $\ell$-primary tame inertia quotient is $\mathbb Z_\ell(1)$. Choose the generator whose Kummer value on $p$ is 1 in the chosen root convention. Units have zero tame inertia Kummer value: all their $\ell^m$-th roots exist over the maximal unramified field by Hensel lifting. The generator acts by $Tt_0=t_0+L t_1$, $Tt_1=t_1$. The kernel of this tame $\ell$ quotient of inertia is pro-prime-to-$\ell$, including wild inertia since $\ell\ne p$. It acts trivially on the pure coefficient and the trivial quotient; its action on the extension would be a continuous homomorphism to a free pro-$\ell$ additive lattice, hence is trivial. Thus the actual extension too factors on inertia through the procyclic $\ell$ quotient. This proof includes $\ell=2$ at odd active primes and $\ell$ odd at the potentially multiplicative dyadic prime, by GT7.

The actual continuous inertia complex with compact coefficients is represented by the two-term complex $[W_{\ell,k}^{\rm int}\xrightarrow{T-1}W_{\ell,k}^{\rm int}]$ in degrees 0,1. Indeed the kernel of the tame quotient has no positive cohomology on finite $\ell$-primary coefficients by averaging on finite quotients, and the length-one completed group-ring resolution of $\mathbb Z_\ell$ over $\mathbb Z_\ell[[\mathbb Z_\ell]]$ uses multiplication by the generator minus 1. Passing to the compact lattice gives the same complex (finite coefficient systems have the Mittag-Leffler property). This is continuous inertia, not the cohomology of an arbitrarily chosen finite splitting quotient.

On the pure part the matrix is explicitly
$$
(T-1)b_j=\sum_{i=j+1}^{k}\binom{k-j}{i-j}L^{i-j}b_i .
$$
Its saturated rational image is $T_{\ell,k}^{+}[1/\ell]$ for $T_{\ell,k}^{+}=\sum_{i=1}^k\mathbb Z_\ell b_i$. The determinant of its restriction from the first $k$ basis vectors to the last $k$ is $L^k k!$, by triangularity. It follows that
$$
\operatorname{length}_{\mathbb Z_\ell}H^1(I_p,T_{\ell,k})_{\rm tors}
=v_\ell(L^k k!).
$$
The rank-one free quotient is the $b_0$ coordinate. The normalized pure operator $(T-1)/d'_p$ has integral entries in this basis, with saturated-image index $v_\ell(2^k k!)$, exactly independent of contact depth.

For the simultaneous extension let $e_i$ be integral top lifts, and write $w_i=(T-1)e_i\in T_{\ell,k}$. By AP19's arithmetic Kummer residue identity on the original base, at a prime in channel $i_0$ their first coordinates are $D_kd'_p\delta_{i,i_0}$. In particular the actual image $(T-1)W_{\ell,k}^{\rm int}$ has full rational rank $k+1$ in the pure space. The selected columns
$$
w_{i_0},\quad (T-1)b_0,\ldots,(T-1)b_{k-1}
$$
have determinant $D_kd'_p (2d'_p)^k k!$, with no assumption on the unknown higher coordinates of $w_{i_0}$. Other top columns can enlarge the image. More precisely, the torsion subgroup of the actual $H^1(I_p,W_{\ell,k}^{\rm int})$ is $T_{\ell,k}/(T-1)W_{\ell,k}^{\rm int}$, because the top quotient is free. Its length is between $v_\ell(D_kd'_p)$ and $v_\ell(D_k 2^k k! (d'_p)^{k+1})$; the lower bound is the quotient onto the first coordinate modulo its actual image.

**Normalized boundary lattice.** Let $W_{i_0}$ be the preimage of the $i_0$ top coordinate line and put
$$
J_{p,\ell,k}=(d'_p)^{-1}(T-1)W_{i_0}\subset V_{\ell,k}.
$$
This is a full lattice. The indicated columns divided by $d'_p$ form a basis, with determinant in the actual Tate frame
$$
\boxed{D_k\,2^k k!.}
$$
They need not all belong to the unmodified integral pure lattice. There is nevertheless an independent two-sided operator comparison: with $C_k'=D_k2^k k!$, the forward column matrix has entries in $(d'_p)^{-1}\mathbb Z_\ell$ and its inverse has entries in $(d'_p C_k')^{-1}\mathbb Z_\ell$. For the inverse, split off the first row and column: the diagonal block on the last $k$ coordinates is integral of determinant $2^k k!$, the first diagonal entry is $D_k$, and the lower-left vector has denominators dividing $d'_p$. The block inverse formula gives the asserted bound. This uses the actual arithmetic extension, with no bound assumed on its higher coordinates beyond integrality before normalization.

The lattice $J_{p,\ell,k}$ is independent of the integral top lift (changing it adds a pure image), and of the choice of generator of the procyclic quotient. Indeed for any $u\in\mathbb Z_\ell^\times$,
$$
T^u-1=(T-1)\sum_{j=0}^{k+1}\binom{u}{j+1}(T-1)^j,
$$
and the second factor is an integral automorphism, with constant term the unit $u$ and the remaining part nilpotent. Frobenius conjugates the generator by such a unit, so $J_{p,\ell,k}$ is stable under local Galois and the induced Frobenius. The normalized comparison is a rational modification of the actual differential, not an assertion that it computes unmodified integral inertia cohomology. For the finite operator bounds, take the maximum over the active residue primes and weights at each coefficient prime $\ell$; the sum of positive log costs in the two directions is at most
$$
2\log M'+\log\operatorname{lcm}_{k}C'_k,\qquad
M'=\operatorname{lcm}_{p\ {\rm active}}d'_p .
$$
This is $O(\sqrt{1+h}+K_*^2\log(2+K_*))$ by AP20. It is a common denominator/operator estimate, not the sum of the costs of a direct sum over all residue primes.

**Rational Frobenius and monodromy.** Over $\mathbb Q_\ell$, choose the pure Tate basis diagonalizing geometric Frobenius $F$, with eigenvalues $1,p^{-1}$ on $t_0,t_1$. The rational logarithm $N=\log T$ is a finite polynomial in $T-1$ and satisfies $FNF^{-1}=p^{-1}N$. On the pure part $Nb_j=L(k-j)b_{j+1}$. On the simultaneous extension there is a unique $F$-fixed lift of each top vector since none of the pure eigenvalues $p^{-j-1}$ is 1. The conjugacy relation forces its monodromy into the $p^{-1}$ eigenspace $\mathbb Q_\ell b_0$. The coefficient there is the Kummer first coordinate, unchanged by changing lifts and by taking the logarithm. Thus in these frames
$$
\frac{N}{d'_p}e_i=D_k\delta_{i,i_0}b_0,\qquad
\frac{N}{d'_p}b_j=2(k-j)b_{j+1}.
$$
These are exactly the rational matrices at $\ell=p$ of AP22/GT7, with the same actual normalized arithmetic top classes. At $p>k+2$ AP25b/GT7 identifies the two actual endpoint lattices there, and the one-step normalized operator has the same column determinant $D_k2^k k!$. This is a genuine cross-coefficient-prime local compatibility of the rational boundary matrices. It is not a claim that the $\ell\ne p$ rational Frobenius eigenbasis is integral: diagonalizing Frobenius may involve factors $p^j-1$, which the integral inertia calculation avoided. Nor are these one-step pure columns all iterates of a single top lift; the latter carry the separate AP22b factorial-product cost. A geometric common filtered complex and compatible global columns are still missing.

**Potentially good wild place at 2, away from coefficient prime 2.** Here there is an additional uniform descent fact. Over $K=\mathbb Q_2(E[3])$ the actual elliptic curve has good reduction by the torsion-field semistability criterion of [DSR1](../../manuscript/14-controlled-descent.md) and potential good reduction; the Galois extension has degree dividing $|\mathrm{GL}_2(\mathbb F_3)|=48$. For $\ell\ne2$, the pure lattice is unramified over $K$. On inertia there the simultaneous extension has a continuous homomorphism to the pure lattice for each top lift. This factors through the tame $\ell$ quotient. Conjugation by geometric Frobenius of residue cardinality $Q$ forces the value to be in the $Q^{-1}$ eigenspace of the pure representation. But its eigenvalues have complex absolute value $Q^{-(k+2)/2}$ by good reduction and the Weil bounds, not $Q^{-1}$ for $k\ge2$. Hence these homomorphisms vanish rationally and integrally. The actual integral extension introduces no further inertia over this good-reduction field.

It follows that inertia on the integral extension factors through a finite quotient of order dividing 48. By the argument of [CI1](../../manuscript/63-cofiber-continuous-inertia.md), the torsion in continuous $H^1$ is exactly the finite quotient $H^1$: restriction to its kernel lands in a torsion-free continuous Hom and a torsion cocycle vanishes there. Finite group averaging kills this torsion by 48. The reduction exact sequence, or invariants in $W_{\ell,k}^{\rm int}/\ell^{v_\ell(48)}W_{\ell,k}^{\rm int}$, bounds its length by $\operatorname{rank}(W_{\ell,k}^{\rm int})v_\ell(48)$. This is independent of contact depth; only $\ell=3$ can contribute among $\ell\ne2$. The full continuous inertia complex can also have free positive cohomology, so we do not identify it with finite-group cohomology. The canonical integral filtered comparison at $\ell=p=2$ in potentially good wild reduction remains open.

## GT9. Ordinary monodromy morphisms are impossible even across weights

**Theorem.** For a Legendre triple with $c>32$, let $W_{\ell,k}$ and $W_{\ell,l}$ be the rational AP19 simultaneous extensions at even $k,l\ge2$. For any positive integer $s$,
$$
\operatorname{Hom}_{G_{\mathbb Q}}\big(W_{\ell,k},W_{\ell,l}(-s)\big)=0 .
$$
In particular merely mixing different even weights in an ordinary global Galois morphism to a negative Tate twist cannot evade AP26.

**Proof.** At a good prime $p_0\ne\ell$ the graded geometric Frobenius absolute values on the source are 1 and $p_0^{-(k+2)/2}$. The top quotient of the twisted target has absolute value $p_0^s>1$. Intertwining generalized eigenspaces shows that every such map lands in the target pure subspace $V_{\ell,l}(-s)$. Its restriction to the source pure subspace is zero unless $l=k+2s$, by comparison of the pure weights.

There are at least two active residue primes by the arithmetic argument in AP19, so choose an active $p\ne\ell$. Use the actual rational Tate monodromy frames of GT8. If $l=k+2s$, equality of Frobenius eigenvalues forces a pure intertwiner to send $b_j$ to a scalar multiple $a_j b'_{j+s}$. The bottom source vector $b_k$ is killed by monodromy, whereas the target vector $b'_{k+s}$ is not, since $k+s<l$. Thus $a_k=0$. Commuting with the monodromy operator and descending inductively through $j=k-1,\ldots,0$ gives every $a_j=0$. No semisimplicity conjecture for global Galois representations is used.

The original map therefore factors through the trivial top quotient of the source. An invariant vector of $V_{\ell,l}(-s)$ would require $s=(l+2)/2$ by its good-prime weight. At the active prime the inertia-invariant subspace is the bottom line $b'_l$, whose Frobenius eigenvalue is $p^{s-l-1}$, so invariance also requires $s=l+1$. Both conditions can hold only at $l=0$, excluded here. This proves the assertion. QED.

The same applies to finite direct sums of these weights. This is a restriction on ordinary degree-zero morphisms. It does not exclude other coefficient systems, tensor operations with additional factors, filtered or derived operations involving the arithmetic boundary, or correspondences that do not restrict to an ordinary global Galois map.

## GT10. An explicit bounded retract of the actual two-term central commutator cone

A13/A64–67 supplies genuine chart covariance (with the specified gauge), noncollapsed cyclic gauge reduction, and the periodic central cohomology with its carrying connecting map. It also proves a first-graded mismatch for the wild third leg and the cancellation of its particular mixed curvature at the wild noncollapsed ghosts. The following is a small consequence/refinement of the A57/A61/A65 polynomial mechanism, for the two-term cone rather than the periodic central-invariant complex.

At $p=\ell$, $n=p^r$ odd, $k\ge r$ in A61 notation, use the actual eigenlattice $P$, central action $Z$, commuting integral automorphism $B=TS$, and $\mathscr D=(Z-1)B$. Let $K=\ker\mathscr D$, $Q=\ker F^{[r]}$, $I=F^{[r]}P$ in the notation of A61 (these are not the Legendre weight cutoff and field used above). Put $\mathscr N=\sum_{j=0}^{n-1}Z^j$ and
$$
H=B^{-1}\sum_{j=0}^{n-1}\left(j-\frac{n-1}{2}\right)Z^j.
$$
This is an integral endomorphism of the actual lattice. Shifting the cyclic sum gives
$$
\boxed{\mathscr D H=H\mathscr D=n-\mathscr N,\qquad
\mathscr N H=H\mathscr N=0.}
$$
The average $e=\mathscr N/n$ is exactly the collapsed projection $V^{[r]}F^{[r]}/n$ by A67, and $H$ vanishes on $K$. Hence on the rational two-term complex $[P\xrightarrow{\mathscr D}P]$, inclusion and projection exhibit a deformation retract to $[K\xrightarrow{0}K]$, with homotopy $H/n$. Both the projection and this simultaneous homotopy have operator norm at most $n$, not a product of two independent inverse costs. On the quotient by $K$ the same polynomial gives an integral homotopy for $n$ times the identity; its rational cone is contractible. The cohomology before rationalization is $K$ in degree zero and $P/\mathscr D P$ in degree one, with exact sequence
$$
0\longrightarrow Q/\mathscr D P\longrightarrow P/\mathscr D P
\xrightarrow{F^{[r]}} I\longrightarrow0 .
$$
The first term is the actual finite central torsion of A67, killed by $n$, and the last is a free lattice. This agrees with A61's residual index formula. Thus an ordinary rational chain map from the noncollapsed two-term commutator cone to any rational complex is null-homotopic. The periodic noncollapsed central-invariant complex is already covered by A67. This result is not a new independent central-cohomology construction.

We do not assert this contraction is filtration-preserving for a prospective relative period complex, nor that it commutes with every chart, auxiliary level and geometric comparison. A new filtered or relative operation must retain the extra boundary/connection data; simply taking this isolated cone or ordinary central invariants cannot yield a nonzero characteristic-zero Hodge regulator. A13's first-graded wild obstruction requires a new degree-one logarithmic modification rather than only central gauges.

## Remaining common gate

CB9–12 give the matched real class space and reduced-support determinant and its bounded restriction to the actual tower. GT7–8 give actual local boundary compatibility and integral denominator bounds on the base in their stated ranges. GT9–10 and A13 give explicit tests for the type of global operation that is still needed. The missing ingredient is a relative filtered/derived correspondence retaining the nonzero Bloch boundary, with independent finite-height and real metric estimates on a surviving geometric Hodge-biased subquotient. The ordinary local residue map, the central-torsion cone and the cusp-height metric alone do not provide it. See [CP-044](../../checkpoints/CP-044-full-support-comparison.md).
