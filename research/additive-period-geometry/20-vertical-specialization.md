# AP38 — Actual vertical specialization of the multiplicative moments

> **C15 status update.** [AP63](37-monodromy-vertical-specialization.md) gives a new rational specialization proof by horizontal monodromy and actual moment contraction, using modern Guo–Yang/Liu–Zhu theorems. The historical comparison-ring identification described below is still uncertified; the rational explicit formulas now have a separate proof with those stated theorem dependencies, pending independent review. This does not identify the full horizontal integral coefficient or remove its source ideal.

> **CP-C11 structural audit:** AP47 checks the algebra, normalization and Hodge-frame correction but does not independently certify the precise Tsuji/Faltings comparison-ring identification used in AP38's vertical log-PD stalk map. For acceptance purposes the higher actual bad-point filtered formulas (and AP39's application of them) retain that explicit dependency. See [CP-C11](../../checkpoints/F0-5c-C11-higher-boundary-detector.md). The older statements below record the C10 proof argument; this is a source-verification qualification, not a counterexample.

**C-003, CP-C10.** This proves the rational specialization needed in AP34c, with an important correction of frame. We use the actual classical étale polylogarithm comparison of Tsuji, not merely its formal connection, and construct a log-period-ring evaluation at the actual bad point. Independent expert review of the period-ring argument remains pending. The resulting comparison is rational; it is not an integral comparison theorem for an elliptic model.

## AP38a. The log-point evaluation

Let K=Q_p, w in p Z_p nonzero, and d=v_p(w)>0. Write T for the relative coordinate on A=Z_p<T,(1-T)^(-1)> with log divisor T=0. Use the actual logarithm local system L and the actual Pol^(n) of [Tsuji, seminar notes, 20 February 2001](https://swc-math.github.io/dls/DLSTsuji2.pdf), (4.9), Theorems 3.3, 5.8, 6.9. These are rational results without a small-weight restriction. We use the relative filtered comparison in Thm 3.3, i.e. an isomorphism after tensoring with the relative B_cris, compatible with connection, Frobenius, filtration and étale monodromy. Proposition 4.8 identifies the logarithm local system with the Kummer extension. AP34a identifies the injected ordinary symmetric-power moments with Pol^(n).

Here are the evaluation and filtration details which are essential at w reducing to 0. Denote the cyclotomic period by tau. Choose compatible roots of T in the relative integral closure used in Tsuji §3, and a geometric point of the generic fiber over w, which gives their compatible specialized roots w-flat. More explicitly the chosen point on the system of finite étale covers of A[1/(pT)] gives a homomorphism of their decomposition groups from G_K and compatible evaluation maps on the integral normalizations into O_C (C the completed algebraic closure of K); integrality follows from the monic equations. The maps extend to their p-adic completions and the Witt rings of their perfections, and on the absolute crystalline PD envelopes by their universal property. This is the usual stalk restriction, not a homomorphism obtained by specializing the rational function field itself.

Use the completed PD-polynomial ring
$$
 {\cal R}_w=A_{\rm cris}(O_C)\langle u-1\rangle^{\wedge}_p,\qquad
 T_*=[w^\flat]/u .
$$
Here u is a new unit, the map theta sends u to 1, and its PD ideal J is the kernel of theta (with the compatible canonical PD structure on p). The inverse of u exists by the series in (u-1)^m=m!(u-1)^[m]. Frobenius on u is u^p and on A_cris is the usual one. If g([w-flat])/[w-flat]=[\epsilon]^(c_w(g)), let g(u)=[\epsilon]^(c_w(g))u; this respects the PD structure since the ratio reduces to 1. Thus T_* is G_K-fixed and phi(T_*)=T_*^p. Write D_T=-u partial_u, killing A_cris; it sends T_* to T_*. These structures are defined before taking rational invariants.

There is a map from the relative crystalline period ring in the comparison to
$$
 {\cal R}_w[1/p,1/\tau].
$$
For clarity, this follows directly from the one-coordinate log-PD construction: the relative ring is obtained from the Witt ring of the perfection of the integral normalization and the base A by log exactification and the completed PD envelope of the diagonal reduction. In this chart exactification of the two log generators with the same reduction adjoins the unit ratio U=[T-flat]/T, with T U=[T-flat]. Its difference U-1 is in the diagonal PD ideal; the other generators of that ideal come from the absolute theta kernel. This is the one-coordinate version of the log-envelope construction in Andreatta–Iovita, *Semistable sheaves and comparison isomorphisms in the semistable case*, Rend. Sem. Mat. Univ. Padova 128 (2012), [§2.3.3, Lemma 2.16; §3.4.1, Lemmas 3.23 and 3.25](https://www.numdam.org/item/RSMUP_2012__128__131_0.pdf). It is also the ratio used explicitly by Tsuji at Prop. 6.4. The required map on the defining generators is the stalk evaluation on the Witt constants, T -> T_*, U -> u. The relation T_*u=[w-flat] holds, and all diagonal PD generators map to the target PD ideal because theta(T_*)=w. Thus the log PD universal property gives the map, including the p-adic completions; the base localization by 1-T is allowed since T_* is in J+(p), hence topologically nilpotent (use T_*^n=n! gamma_n(T_*)). Inverting p and tau gives the indicated rational map. It is G_K- and Frobenius-equivariant by the formulas on the generators. The relative logarithmic derivative T partial_T on the ring specializes to D_T: it kills Witt constants, sends T_* to T_*, and U to -u. No different Frobenius lift or unproved absolute specialization of an isocrystal is being assumed here.

Compare also Olsson, *A geometric construction of semistable extensions of crystalline representations*, [§6.2–7 and §9.3–4](https://par.nsf.gov/servlets/purl/10229842): the absolute log PD ring has one divided-power unit ratio and stalk evaluations into it arise from log PD universality. We use the w-ratio above instead of a uniformizer-ratio and identify its rational semistable polynomial subring explicitly below. In particular we do not need to assume that w is a uniformizer, or that its map of log structures is strict. The displayed map is into a larger divided-power ring, not an unjustified direct map from the entire relative ring to B_st.

Every element of the completed PD-polynomial ring has a unique restricted expansion sum a_i (u-1)^[i], with a_i in A_cris tending to zero p-adically. Differentiation by partial_u shifts these coefficients, and multiplication by u is invertible. It follows that
$$
 ({\cal R}_w[1/p,1/\tau])^{D_T=0}=B_{\rm cris}.
$$
Indeed clearing the fixed denominators, the derivative zero equation is exactly the vanishing of every a_i for i>=1, since tau is in the constant domain A_cris. The logarithm \(\log u=\sum_{m\ge1}(-1)^{m-1}(m-1)!(u-1)^{[m]}\) converges, D_T log u=-1, phi(log u)=p log u, and g(log u)-log u=c_w(g) tau. It is algebraically independent over B_cris: a polynomial relation of least degree differentiated repeatedly would give a nonzero constant zero. 

Let ell_w be the usual absolute semistable Kummer logarithm in B_st for the branch log_p(p)=0. Thus phi(ell_w)=p ell_w, g ell_w-ell_w=c_w(g)tau, N ell_w=-d, and its image in B_dR has theta equal to lambda=log_p(w). These standard formulas follow by writing w=p^d v and ell_w=d ell_p+ell_v with the unit Kummer period ell_v in B_cris (the log of the Teichmuller lift of the compatible unit roots, normalized by the residue-field Teichmuller unit). See Brinon–Conrad, *CMI Summer School Notes on p-adic Hodge Theory*, §8.3, §9.2, and the same convention in AP25c. Since d is nonzero, ell_w generates B_st as a polynomial algebra over B_cris. Consequently the injection
$$
 B_{\rm st}\longrightarrow {\cal R}_w[1/p,1/\tau],
 \qquad \ell_w\longmapsto\log u
$$
is G_K- and Frobenius-equivariant and intertwines N with d D_T. We use the convention N ell_w=-d; its induced Kummer-module monodromy has positive top-to-bottom coefficient d as in AP22. This proof includes p=2.

The de Rham evaluation is different: send u to [w-flat]/w in B_dR^+, keeping the usual embedding of A_cris. This sends u-1 into the kernel of theta. It is defined on the completed PD ring because in any fixed quotient by a power of the B_dR^+ filtration only finitely many powers of u-1 contribute (coefficients map by the usual crystalline-period embedding). It extends after inverting p and tau. It sends T_* to the actual scalar w and sends the relative diagonal PD ideal to Fil^1, hence preserves the filtration after the usual Tate localization. In the log polynomial subring it sends \(\log u\) to \(\ell_w-\lambda\) in B_dR. The difference lambda is crucial: the embedding of B_st specified above uses the fixed p-logarithm branch; the evaluation of the relative chart uses the actual w. We will not identify these two maps without the shift.

## AP38b. The actual absolute comparison and the frame correction

Take n=k+1. In Tsuji's relative basis write e_0,...,e_n for Log^(n) with \(\nabla e_j=e_{j+1}d\log T\) (e_(n+1)=0) and \(\phi e_j=p^{-j}e_j\). Write e for its Pol top lift in Fil^0. Thm 5.8 gives
$$
 \nabla e=-d\operatorname{Li}_1(T)e_1,\qquad
 \phi(e)=e+\sum_{j=1}^n(-1)^{j-1}\operatorname{Li}^{(p)}_j(T)e_j .
$$
Here Li_j(T)=sum_{m>=1} T^m/m^j on the small disk and Li_j^(p)=Li_j(T)-p^(-j)Li_j(T^p), as follows from the differential equations and zero constants. The latter is the convergent relative coefficient. In the actual target R_w the undepleted series Li_j(T_*) converges p-adically: the valuation of the mth term in the p-adic lattice is at least v_p(m!)-j v_p(m), which tends to infinity. The same holds for the differentiated series. Evaluation of the relative depleted functions agrees with their positive-power expansion, since T_* is topologically nilpotent and the expansion on A[1/p] is obtained from its restricted series and (1-T)^(-1). The depleted expansion itself has p-integral coefficients. Thus the following computation takes place in the actual comparison ring after the stalk map.

The evaluated comparison is still an isomorphism over R_w[1/p,1/tau]: its inverse is the base change of the inverse in Thm 3.3. On the source of the comparison the element
$$
 c=e+\sum_{j=1}^n(-1)^{j-1}\operatorname{Li}_j(T_*)e_j
$$
is horizontal and Frobenius-fixed by the two equations above (differentiate and apply phi term by term). It is invariant for G_K, since the e's are relative crystalline comparison vectors and T_* is fixed. On the étale side its coefficients have D_T=0, hence belong to B_cris by AP38a, and are phi-compatible. This gives an actual absolute crystalline fixed vector over the chosen bad point.

For Log^(1) the relative étale basis is \(v_0=e_0+\log U\,e_1,\ v_1=\tau e_1\), by Tsuji Prop. 6.4. It has Kummer Galois action; the specialization gives the same top and bottom bases of the actual Kummer extension L_w. The evaluated e_0 and e_1 therefore have images \(v_0-(\log u/\tau)v_1\) and \(v_1/\tau\). Under the semistable injection of AP38a these correspond to
$$
 a=v_0-(\ell_w/\tau)v_1,\qquad b=v_1/\tau .
$$
These are the intrinsic Frobenius eigenvectors with eigenvalues 1 and p^(-1), and N a=d b. For the normalized Log^(n) basis e_j=(n)_j a^(n-j)b^j under the semistable identification, all images are in the polynomial subring B_st. Together with c they are linearly independent (the base-changed comparison is invertible and the change to c is triangular). Their images are invariant, and the standard dimension inequality dim D_st<=dim of the representation gives the actual semistable comparison for this specialized Pol^(n). Its eigenvectors and its top fixed vector have now been identified. Under the de Rham evaluation of AP38a the pure relative basis instead becomes
$$
 e_j^{\rm H}=(n)_j(a+\lambda b)^{n-j}b^j .
$$
Here (n)_j=n!/(n-j)!, and e_0^H uses the actual Hodge-adapted vector. The image of e under the filtered evaluation belongs to Fil^0 of the actual de Rham representation and is
$$
 c-\sum_{j=1}^n(-1)^{j-1}\operatorname{Li}_j(w)e_j^{\rm H}.
$$
This uses the actual filtered comparison and the filtration-preserving stalk map, not an assertion that the relative eigenframe specializes without transport.

Now use AP34a's injected moment class P_k(w), with pure injection \(i_k(v\otimes b_{\rm Tate})=(k+1)vb\). A representative extension of P_k(w) embeds in Pol^(k+1)|_w by the pushout along this injection; the image of its pure subspace is the span of e_j for j>=1. The semistable category is closed under subobjects, and its comparison is exact and strict for the filtrations. Its unique phi-fixed top vector maps to c+alpha a^n for some scalar alpha, since none of the other pure eigenvalues is 1. The projected monodromy parameter of P_k(w) is zero: its top Kummer quotient is 1-w, a unit, by the finite norm identity of AP34a. The monodromy of a^n in the indicated quotient is n d times a nonzero pure vector; c has monodromy zero. Thus alpha=0. The filtered lift just computed belongs to this image since its difference from c belongs to the injected pure subspace. By strictness and the negative Hodge indices of the pure coefficient there is exactly one Fil^0 top lift there. Undoing i_k gives the formula.

**Theorem (corrected AP34c).** In the actual local semistable realization of the multiplicative moment the filtered-minus-phi-fixed coordinates relative to the Hodge-adapted frame
$$
 (a+\lambda b)^{k-j}b^j\otimes b_{\rm Tate},\qquad 0\le j\le k ,
$$
are exactly
$$
 s_j^{\rm H}(P_k(w))=(-1)^{j+1}(k)_j\operatorname{Li}_{j+1}(w).
$$
In the intrinsic eigenframe \(a^{k-j}b^j\otimes b_{\rm Tate}\) the actual coordinates are
$$
 \boxed{s_j^{\rm eig}(P_k(w))=
 \sum_{i=0}^j {k-i\choose j-i}\lambda^{j-i}
 (-1)^{i+1}(k)_i\operatorname{Li}_{i+1}(w).}
 \tag{38.1}
$$
This corrects the literal eigenframe statement in AP34c: it omitted the Hodge-to-eigenframe shift. For example take p=3,w=6 and any k>=1. Then lambda=log_3(2) is nonzero (use -2=1-3), and Li_1(6)=-log_3(-5) is nonzero (use -5=1-6). The missing term at j=1 is -k lambda Li_1(6), nonzero. No sign convention for the entire extension can eliminate this shift. The formula without the sum is exact in the indicated Hodge frame, or in the eigenframe when lambda=0.

## AP38c. All actual collision coordinates and their effective bounds

At an active prime in AP34b use q=t^2 and the corrected scalar u_k=2^k/[k! b_k(1-r_k)]. Let a_q,b_q be the intrinsic Tate eigenvectors, lambda_q=log_p(q). Use the same orientation of the moving pair as AP29–32. The map psi_l from L_(epsilon t^l) to H_q sends the eigenvectors to 2l a_q and 4 b_q, as follows from its top and bottom maps and distinct eigenvalues. Since 4 log_p(epsilon t^l)=2l log_p(q), it also sends the Hodge-adapted first vector to 2l(a_q+lambda_q b_q). Applying the proved theorem to the convergent full cohomology identity (34.1) gives **all** the actual filtered splitting coordinates. In the Hodge-adapted frame they are precisely
$$
 U_j(t)=u_k(-2)^j(k)_j\sum_{m\ge1,\ m\ {\rm odd}}
             \sigma_{k+1}(m)t^m/m^{j+1} ,
 \qquad 0\le j\le k .
$$
Indeed the opposite signs in the multiplicative series retain odd indices, and grouping m=l n turns l^(k-j)n^(-j-1) into l^(k+1)m^(-j-1). The rational semistable comparison on extension parameters is linear and continuous in the finite-dimensional local cohomology; thus it can be applied to (34.1). Equivalently one can sum the convergent scalar series. The eigenframe coordinates are
$$
 S_j(t)=\sum_{i=0}^j {k-i\choose j-i}\lambda_q^{\,j-i}U_i(t).
 \tag{38.2}
$$
These are actual intrinsic coordinates for the locally colliding pair, with the normalization of xi at the selected isolated cusp. Its top monodromy parameter is zero by the actual residue calculation AP19. The other two global cusp residues of xi are unchanged. Formula (38.2) is independent of the prior formal log solution except for the verified equality of its Hodge-adapted coordinates. In particular all these comparisons include the active dyadic prime.

Let d'=v_p(t)>0 and let B_(p,k) be the explicit AP32 bound
$$
 B_{p,k}=\begin{cases}
 0,&p=2,\\
 \max(0,\max_{r\ge1}((k+1)r-(p^r-1))),&p\ne2.
 \end{cases}
$$
Then in both actual frames
$$
 \min_j v_p(U_j/t),\ \min_j v_p(S_j/t)\ \ge\ v_p(u_k)-B_{p,k}.
 \tag{38.3}
$$
Indeed for odd m the contribution after division by t is bounded below by \((m-1)d'-(j+1)v_p(m)\); the binomial shift and its inverse are integral since lambda_q is integral in Q_p for our branch, including p=2. B vanishes for p>=k+2. The sum of B log p is O(k² log(2+k)) per block by the elementary maximization in AP32, and the fixed rational u_k has logarithmic height O(k log(2+k)). Thus the *actual* intrinsic splitting vector has collision divisibility in the specified Tate frames with effective sublinear weight overhead at the AP20 cutoff. The relative formal Frobenius defect of AP32 is a comparison between t and t^p; it must not be confused with the absolute defect at fixed t. In the absolute eigenframe the latter has coordinates (p^(-j-1)-1) S_j(t), in the convention phi(f)-f for f the filtered lift. Retain the raw Tate factors and the separate ideal modification of AP36. Neither is silently charged zero.

This closes the rational specialization gap at active primes, modulo independent review of AP34 and the period-ring proof here, but it does not identify the integral geometric models at all primes. In particular an integral rational-parameter lattice is not yet a statement about the image of integral Galois H^1. AP39 gives a separate two-sided fixed-prime integral result and a necessary reduced-support correction. Potentially good 2 has no Tate coordinate, so this proof does not cover that comparison.

**Source check.** We inspected Tsuji's original PDF pp. 3, 7–8, 10–16, including the explicit equations and period proof; the one-chart log-PD construction is justified by the exactification argument above (compare Andreatta–Iovita §2.3.3, 3.4.1; the source page of the log-envelope construction was checked visually). Olsson's §§6,9 text was consulted; the web page-image endpoint for his NSF PDF did not resolve, so we rely on the explicit local construction above rather than an unexamined general specialization theorem. These are theorem inputs, not new proofs of the relative p-adic comparison.
