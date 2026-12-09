# CP-049: cyclotomic boundary and anisotropic integral Tate lattices

Scope: D/main; local arithmetic comparison, not the independent global lower bound. Use the actual CB16 determinant lines and the normalization of AP19, AP29 and AP42. We distinguish identities in Galois cohomology from higher filtered-coordinate formulas. In particular C11/AP47 identifies an unclosed source dependency in AP38: the comparison-preserving identification of the Tsuji/Faltings relative period ring with the logarithmic PD stalk used at the vertical point. Every use below of AP38's higher evaluated coordinates is conditional on that identification. The first projected Kummer logarithm (AP35), and the class-level identities AP34b and AP42a, are separate inputs.

## CB24. Dyadic cyclotomic boundary primitivity and an actual depth-independent local comparison

Fix even k>=2 and write n=k+1. Use the actual cyclotomic trace class in Kings's normalization (Definitions 3.2.2–3.2.3 and Corollary 6.3.5, arXiv:1304.7161v2). At p=2 let c'_k be the inverse-limit trace moment over Z^(2^r)=-1, with coefficient (Z^2)^{tensor k} rather than (Z^4)^{tensor k}, and unit Kummer class of 1-Z. Here Z is a root in the finite étale root scheme, and Z^2 is a 2^r-th root of unity. This is an integral class in H^1(Q_2,Z_2(n)): norm compatibility follows by grouping the square roots of Z at the next level, using the product of their 1-minus-root factors equal to 1-Z and the compatible torsion coefficient. Passing to the inverse limit is legitimate since the finite coefficient H^0 groups satisfy Mittag-Leffler. Thus the modified class \tilde c_n(-1) of AP42a is precisely 2^k c'_k. No logarithmic-period evaluation is used.

**Claim.** The image of c'_k generates the rank-one integral cohomology lattice
\[
 L_b=\operatorname{im}\big(H^1(\mathbb Q_2,\mathbb Z_2(n))\to
 H^1(\mathbb Q_2,\mathbb Q_2(n))\big).
\]

Indeed the rank is one by the local Euler characteristic and Tate duality (n>1). At r=1 the root scheme is the two roots of -1, with field Q_2(i). Both Z^2=-1 give the nonzero basis in \mu_2; the coefficient twist is canonically identified with \mu_2. Corestriction of the unit class is the class of Norm(1-i)=2. The reduction of c'_k is therefore the Kummer class of 2. The torsion subgroup of the integral H^1 is the invariant subgroup of (Q_2/Z_2)(n), via the connecting map, since H^0(Q_2,Q_2(n))=0. As n is odd, the element of the cyclotomic image -1 forces the invariants to have order at most 2, and the element of order 2 is invariant. Its connecting cocycle reduces to (\chi^n-1)/2 mod 2, equal to (\chi-1)/2 mod 2, namely the Kummer class of -1. This is independent of the class of 2 by the valuation modulo 2. The coefficient exact sequence injects H^1(Z_2(n))/2 into the finite-coefficient H^1. Consequently c'_k is not in 2H^1 plus torsion, which proves the claim. In particular the actual AP42 boundary constant, as a rational bottom Tate class, is
\[
 C_{2,k}=-\frac{2^{k-2}}{k!}c'_k,\qquad
 \operatorname{ord}_{L_b}(C_{2,k})=k-2-v_2(k!)=s_2(k)-2
\]
where s_2 counts binary digits. The sign convention has no effect on primitivity.

Now consider an **unselected active dyadic cusp**, all three channels active, with q=t^2, d=v_2(t)=d'_2>=1. Let \Lambda_{q,0} be the image of integral H^1 of T_q=Sym^k H_q(1) intersected with the zero projected valuation subspace of its rational H^1. For a nonzero vector in this subspace use ord_\Lambda to mean the largest integer r with vector in 2^r\Lambda_{q,0}. This is the intrinsic integral cohomology lattice, not a prescribed cube of filtered parameters. Let \iota be bottom inclusion on rational H^1; it is injective because the quotient has positive Tate weights and hence no rational invariants.

At the unselected cusp orient \xi as the normalized isolated-minus-moving difference, with normalized residue 1. Put \zeta=\xi-\eta, so its projected valuation is zero. Reverse orientation if necessary. Write
\[
 \alpha=\frac1{b_k(1-r_k)},\quad \beta=\frac1{b_k(1+2r_k)},\quad
 \psi_0=\alpha-\beta,\quad Q_k=\psi_0\frac{2^{k-2}}{k!}.
\]
The two \alpha,\beta here are scalars, not fields or the collision divisor. In AP42a the positive-order part of \zeta is \psi_0 A_0-(\alpha+\beta)A_\epsilon-\beta A_{-\epsilon}, with the AP42a conventions for the individual local points. (Equivalently it is obtained by subtracting the normalized sum from the normalized isolated-minus-moving difference; the monodromy reference cancels.) The coefficients all have 2-adic valuation at least v_2(\psi_0), since v_2(\alpha)=v_2(\beta)+1. From b_k=-4^k B_{k+2}/(2 k!(k+2)), r_k=2^{-k-1}-1, and v_2(B_{k+2})=-1 by von Staudt–Clausen, direct calculation gives
\[
 v_2(Q_k)=v_2(k+2),\qquad v_2(u_k/2)=v_2(Q_k)+2,\quad
 u_k=2^k\alpha/k!.
\]

In compatible integral Kummer bases the maps \Psi_l in AP34b/AP42a are symmetric powers of the maps with top coefficient 2l and bottom coefficient 4 (and an even off-diagonal entry for the sign root when the parameter is -t^l). To see the latter, take the compatible sign roots \zeta_{2^{r+1}}: their fourth powers have exponent 2 in the compatible \zeta_{2^r} bases. Thus the rank-two map is divisible by 2 as an integral Galois map, and 2^{-k}\Psi_l is integral. Applying the actual moment decomposition gives
\[
 Y:=-\zeta/Q_k=\iota c'_k+2X,\qquad X\in\Lambda_{q,0}.
\]
The projected valuation of each positive-order moment is zero. The finite-level tail estimate of AP34b, applied to all the positive indices l>=1 in AP42a, gives X in 2^r\Lambda_{q,0} whenever d>2^r(r+1). For this estimate, 1-Z has a 2^r-th root in its coefficient field if v_2(Z)=ld/2^r>r+1, by the logarithm/exponential radius bound. Each finite moment then vanishes modulo 2^r, and the exact coefficient sequence gives divisibility in the integral cohomology image. The p-adic convergence and the monomial cancellation are the class-level AP34b/AP42a inputs.

We bound the saturation of the bottom lattice uniformly in q. On T_q/T_{q,k}, where T_{q,k} is the bottom copy of Z_2(n), choose a Galois element with cyclotomic character 5. Its action minus identity is triangular with diagonal entries 5^j-1, 1<=j<=k. The determinant valuation is
\[
 B_k=2k+v_2(k!).
\]
Its adjugate bounds the torsion of H^1(T_q/T_{q,k}) by 2^{B_k}, since that torsion comes from invariants of the rational quotient modulo its integral lattice, and the rational quotient has no invariants. The cohomology exact sequence then gives
\[
 \iota L_b \subseteq \Lambda_{q,0}\cap \iota H^1(\mathbb Q_2,\mathbb Q_2(n))
 \subseteq 2^{-B_k}\iota L_b.
\]
Indeed an integral representative of a rational bottom class projects to a torsion class, and multiplying by 2^{B_k} makes it come from the bottom. In particular 0<=ord_\Lambda(\iota c'_k)<=B_k.

Set H_k=2^{B_k}(B_k+1). If d>H_k, take r=B_k above, so that the positive-order contribution to Y is in 2^{B_k+1}\Lambda_{q,0} and cannot cancel the bottom class in the relevant associated grade. If d<=H_k, use the actual first Kummer-logarithm formula AP35: the valuation of the logarithm of \zeta is d+v_2(u_k/2), hence that of Y is d+2. The unit logarithm of an integral projected Kummer class belongs to 4Z_2. It follows that
\[
 0\le \operatorname{ord}_{\Lambda}(Y)\le H_k
\]
for every depth d. This proves nonzero full arithmetic detection and a depth-independent two-sided local norm bound at 2 **without** invoking the uncertified higher vertical period evaluation. Only the class-level AP42a and first-coordinate AP35 formulas, plus the indicated elementary cohomological facts, enter.

Precisely, on the rational CB16 exterior at an unselected active 2 use e_k=\eta\wedge\xi -> (\rho\wedge\mathrm{id})(e_k)/2=\zeta/2, where \rho is the normalized valuation. Give the rank-one image the saturated intersection with \Lambda_{q,0}. The CRT source generator has 2-adic exponent 1 (the isolated collision divisor has no factor 2 here); the actual J_k differs by the two-sided CB16 sandwich. The sum of forward and inverse positive log costs is bounded by
\[
 [\,v_2(k+2)+H_k+2v_2(D_k)+2v_2(G_*)\,]\log 2 .
\]
This is O_k(1)+O(log h), in particular sublinear at any fixed weight. The constant H_k is exponential in k; we do **not** sum it over the original growing cutoff. It does not settle the selected cusp, the potentially good dyadic case, or the common global comparison.

Conditional refinement: if the AP38/AP47 higher comparison-ring dependency is discharged, use the higher positive-order coordinate bound of AP42.4 on Y-\iota c'_k, before adding the constant, with the [corrected GT24 dyadic exponent](16-marked-prismatic-endpoints.md). With \mathcal B=\max(0,\max_{r>=1}((k+1)r-(2^r-1))) one obtains coordinates in 2^{d+2-\mathcal B}Z_2^{k+1}. In particular d>=B_k+C^-_{2,k}+\mathcal B makes the difference divisible by 2^{B_k+2} in actual cohomology. The shallow-depth logarithm bound then gives the same conclusion with H_k replaced by B_k+C^-_{2,k}+\mathcal B=O(k log(k+2)). This refinement, unlike the preceding fixed-weight bound, is conditional on the higher evaluation.

Odd-prime supplement. For p>k+2 away from the finite rational weight-normalization factors, if the AP43 depleted boundary sum is nonzero modulo p, the bottom class C_{p,k} is primitive in its bottom integral lattice: its parameter has valuation k+1, and the rank-one Tate lattice in that grade is p^{k+1}Z_p by Bloch–Kato 4.1(iii). The bottom lattice is saturated in integral H^1 of T_q at these primes (the quotient has torsion-free H^1 by the cyclotomic mod-p character test). The actual \zeta is primitive if d=1, by its first log of valuation 1 and the unit log lattice pZ_p. It is also primitive if d>p(1+1/(p-1)), by the finite-level moment tail estimate with r=1: all positive-order terms are in p\Lambda_{q,0}. This does not control every intermediate depth at all primes, or the primes of vanishing AP43 residue. Conditional on AP38 and GT24 the latter deep threshold can instead be d>=2k+2 at these primes. None of these local comparisons identifies different p-adic targets with a common arithmetic line.

## CB25. Exact transport under powering and the anisotropic Tate cost

Let p>k+2, and use the actual integral local cohomology of T_q=Sym^k H_q(1) for the rank-two Kummer extension H_q. For j=0,...,k, T_{q,j} is the descending filtration by monomials with bottom exponent at least j, with graded representation Z_p(j+1). For j>=1 H^2(T_{q,j})=0 by integral local Tate duality (all the relevant dual cyclotomic characters modulo p are nontrivial). All the positive-weight representations and their filtration quotients have torsion-free integral H^1, because there are no invariants in the rational representation modulo its lattice, tested first modulo p. H^0 of the corresponding rational representations is zero. The integral H^1 filtration is therefore exact and saturated, with graded lattices the rank-one integral cohomology lattices. In grade 0 restrict to the zero valuation unit line. In grades j>=1 use the rank-one crystalline exponential coordinate in the usual Tate frame. Bloch–Kato, L-functions and Tamagawa numbers of motives, Theorem 4.1(iii) (printed p.362), gives lattice p^{j+1}Z_p, in the strongly divisible range j+2<p used here: the Haar volume in this frame is |1-p^{-j-1}|_p^{-1}. Grade 0 has log lattice pZ_p. These statements recover the A97 determinant p^{(k+1)(k+2)/2} for the actual zero-valuation lattice \Lambda_{q,0}. We do not infer a diagonal coordinate description at a general q from that determinant.

For q=q_0^m, m a positive integer, choose compatible Kummer bases. There is an integral equivariant map H_{q_0}->H_q of top coefficient 1 and bottom coefficient m, since the Kummer cocycle of q is m times that of q_0. On T_{q_0,j} divide its symmetric-power map by m^j; this is integral, with monomial multipliers m^{i-j} for i>=j. It acts identically on the indicated grade, and has the same diagonal multipliers in the intrinsic eigenframe and Hodge-adapted frame: the Kummer period and its logarithm both scale by m. Choose one lift of a graded generator in each filtered cohomology lattice of q_0. Its image under the map just described is a lift of the same generator in the q lattice. Exact saturated filtration shows that all these lifts are a basis of the entire zero-valuation lattice for q. In intrinsic coordinates, if U is the lower triangular column matrix of the q_0 lifts, the new column matrix is
\[
 U(q)=D_m U D_m^{-1},\qquad D_m=\operatorname{diag}(1,m,\dots,m^k).
\]
In particular the diagonal and determinant do not change, but off-diagonal entry (i,j) acquires exactly m^{i-j}. This is a statement about the indicated actual lifted bases, not a rank-preserving integral equivalence of the two Kummer representations.

There is an exact sufficiently-high-power case, **independent of AP38's higher evaluated Eisenstein formula**:
\[
 q=q_0^{p^M},\quad M\ge k+1,\quad p>k+2
 \quad\Longrightarrow\quad
 \Lambda_{q,0}=\bigoplus_{j=0}^k p^{j+1}\mathbb Z_p\,b_j
\]
in its intrinsic Hodge-adapted frame, and also in its Frobenius eigenframe. Here b_j denotes the corresponding rational parameter basis; equality refers to the image of actual cohomology in those coordinates.

Proof of the reverse inclusion to the determinant computation. Use the absolute exponential construction of A96, whose period-ring input is independently specified in GT24. Put \tau=\log[\epsilon], L_q=\log_p q, and \ell_q the Kummer period. For a parameter vector u_j in p^{j+1}Z_p, the coefficient numerator on monomial i is
\[
 h_i=\sum_{j=0}^i {k-j\choose i-j}u_j(L_q-\ell_q)^{i-j},
\]
over \tau^{i+1}, in the Hodge-adapted frame. Write q_0=p^D v, v a unit and D an integer, and choose compatible roots. Then
\[
 \ell_q-L_q=p^M\{D\log([p^\flat]/p)+\log([v^\flat]/v)\}.
\]
Modulo Fil^{i+1} B_dR^+, truncate each logarithm/product at total degree i in [p^\flat]-p and [v^\flat]/v-1. These belong to ker theta; the truncated products of divided powers are integral in A_cris after clearing at most p^i. For every j<i the additional coefficient p^{j+1+M(i-j)} pays this loss with at least p^{i+1} left, because j+1+M(i-j)-i>=i+1. The constant term u_i is already in p^{i+1}. Thus h_i has a representative in p^{i+1} A_cris modulo Fil^{i+1}. The p^{i+1}-surjectivity in the absolute fundamental sequence supplies an eigenlift x_i in A_cris^{\varphi=p^{i+1}} congruent to h_i modulo that filtration: correct the representative by an element of Fil^{i+1} A_cris. The corresponding sum of x_i/\tau^{i+1} times integral monomials gives the exponential cocycle. Its rational coefficients lie in \tau^{-(k+1)} A_cris. Since k+1<p-1 the kernel part of the same absolute sequence gives \mathbb Q_p\cap \tau^{-(k+1)}A_cris=\mathbb Z_p. The cocycle is integral. This proves inclusion of the displayed diagonal lattice, whose determinant equals the actual determinant just computed, so inclusion is equality. The binomial change between the two frames uses L_q in pZ_p; its entries in grade difference i-j are divisible by p^{i-j}, so it preserves this anisotropic lattice in both directions. The proof uses the absolute comparison of the Kummer representation and the local Tate cohomology lattice, not a vertical specialization of the relative polylogarithm.

**Conditional obstruction for the actual collision direction.** At a selected active odd cusp, q=t^2, if the AP38 higher coordinate formula is certified, then U_j=u_k(-2)^j(k)_j F_j(t) in the intrinsic Hodge frame, with F_j the odd-index divisor-sum series of AP42. For p>k+2 outside the finitely many rational scalar factors and d=v_p(t)>=1, every coordinate has valuation d+v_p(u_k): the first term t is a unit multiple at that valuation and later odd-index terms have strictly higher valuation (use n d-(j+1)v_p(n)>d for n>=3). If t is a p^M-th power with M>=k+1, the exact integral lattice above gives
\[
 \operatorname{ord}_{\Lambda_{q,0}}(\xi)=d+v_p(u_k)-(k+1),
\]
not the order d+v_p(u_k)-1 seen by the projected unit logarithm. In particular, even after the one reduced carrying factor p, the element p^{1-d}\xi has loss k log p when u_k is a unit. The CB16 lower lattice sandwich supplies the same lower-cost test using D_k^2 p^{1-d}e_k whenever p does not divide D_k. This is a directional conditional obstruction to free division by the collision ideal in ordinary integral cohomology, not a cost theorem for a new relative arithmetic target.

Such high-power local parameters occur on primitive balanced Legendre fibers: take t_*=p^{p^M}, p>=5, d=p^M, and x_*=lambda(t_*), where the integral Tate lambda series is 16T+O(T^2). Approximate x_* modulo p^{d+M+1} by a rational x=a/c in a fixed compact subinterval of (0,1/2), with c prime to p. One may take c=7p^{d+M+1}+1 and choose a congruent to c x_* modulo p^{d+M+1} in [p^{d+M+1},3p^{d+M+1}], then reduce the fraction. The inverse series gives the actual local t with t/t_* in 1+p^{M+1}Z_p; by the principal-unit logarithm it is a p^M-th power, as is t_*. The curve has potentially multiplicative reduction, and the even symmetric-power comparison does not require the quadratic split to be trivial. If necessary use the compatible Tate sign choice. All three channels are active for sufficiently large heights since a has valuation d and the ratios are bounded. The depths in these examples grow at least as p^M; **this does not disprove a global sublinear estimate**. It does show why a purely first-coordinate normalization cannot be assumed to have a free full-integral realization.

## CB26. Exact odd-prime residue test in Bernoulli form

For odd n>=3 and p>n+1 an odd prime, the alternating sum in AP43 satisfies
\[
 \sum_{a=1}^{p-1}(-1)^a a^{-n}
 \equiv -\frac{2(1-2^{1-n})}{n}\, B_{p-n}\pmod p.
\]
Here B_j is the ordinary Bernoulli number and is p-integral for the indicated even p-n. Indeed the full sum is zero modulo p, so the alternating sum is 2^{1-n} times the half-range sum of a^{-n}, 1<=a<=(p-1)/2. Apply the power-sum identity with exponent p-1-n, then B_{p-n}(1/2)=(2^{1-(p-n)}-1)B_{p-n}; the denominator p-n is -n modulo p. This gives the formula including its sign. For n=k+1 it reduces the large-prime AP43 nonvanishing test exactly to (2^k-1) B_{p-k-1} nonzero modulo p (the factors n,2 are units). Thus simultaneous failure for a finite set of retained weights, outside their finite 2^k-1 prime factors, requires corresponding irregular Bernoulli indices. We do not claim a uniform nonvanishing theorem, a density estimate, or that locally adaptive weights give global independent columns. This arithmetic reformulation gives a concrete test for proposed growth of the weight selection.

**Sources and scope:** Kings, arXiv:1304.7161v2, Definitions 3.2.2–3.2.3 (printed p.21) and Corollary 6.3.5 (p.45); Bloch–Kato, L-functions and Tamagawa numbers of motives, Theorem 4.1(iii), printed p.362 (original scan https://virtualmath1.stanford.edu/~conrad/BSDseminar/refs/BKTamagawa.pdf); Colmez–Nizioł, Syntomic complexes and p-adic nearby cycles, 29 May 2016 manuscript, §2.4.3, p.22, https://webusers.imj-prg.fr/~pierre.colmez/logvanishing3.pdf. These passages were checked from page images. AP34b/AP35/AP42a, A96/A97 and the CB16 sandwich are pinned inputs, not blanket certification of all specialist arguments. CB24/CB25's actual integral conclusions are local; CB25's specialization to all higher Eisenstein coordinates and CB24's improved growing-weight cost retain the AP47 dependency. No independent global lower determinant bound, no AP4 and no RAG-P1 promotion follow.
