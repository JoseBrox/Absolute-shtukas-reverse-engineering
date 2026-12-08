# AP34 — Full arithmetic Tate moment decomposition

> **CP-C10 correction:** the classical vertical specialization is proved in AP38 with a necessary frame correction. AP34c's displayed scalar series is exact in the Hodge-adapted frame, not in the Frobenius eigenframe. The latter is obtained by the binomial shift by the p-adic logarithm; the bounds survive. See [CP-C10](../../checkpoints/F0-5c-C10-vertical-specialization.md). The older conditional discussion below records the C09 stage, not the current status. Full geometric integral comparison remains open.

**Track C, mailbox C-003.** Work at the pinned C08 and CP-047 conventions. This is an equality of actual local rational étale extension classes, before the Tate quotient. The identification of the intrinsic higher filtered coordinates with the positive-power primitive is reduced to an explicit classical specialization lemma below. It is not asserted from a formal differential identity.

## AP34a. Multiplicative moments as a full coefficient object

Let K=Q_p, let w in K have positive valuation, and let M=p^r. Write L_w for the integral Kummer extension of Z_p by Z_p(1) associated with w. A concrete finite model of L_w/M consists of pairs (n,z), with z^M=w^n, modulo (n,z)~(n+M,zw); the group operation adds n and multiplies z. The projection is n modulo M and the bottom is mu_M. At a root Z of Z^M=w write v_Z for the class of (1,Z). Put
$$
 {\cal P}_{M,k}(w)=\operatorname{Tr}_{Z^M=w}
 \bigl(\kappa_M(1-Z)\, v_Z^k\bigr)
 \in H^1(K,\operatorname{Sym}^k(L_w/M)(1)).
$$
The trace is the sum of corestrictions over the finite étale root scheme, with the indicated coefficient-valued cup product by the invariant section v_Z^k. All these statements make sense before splitting the root scheme. This is the raw **ordinary symmetric-power** moment, without a factorial. The distribution identity product over U^p=Z of (1-U)=1-Z and the reduction of v_U to v_Z prove compatibility in r. Hence these are the reductions of an integral continuous class P_k(w) in H^1(K,Sym^k L_w(1)); inverse limits give the assertion since the H^0 groups of the finite coefficients are finite and satisfy Mittag-Leffler. Its top quotient is precisely the Kummer class of 1-w, by the same norm identity.

The construction also defines a class on U=G_m minus {1} in characteristic zero, with the variable Kummer local system L. In the next paragraph only we use rational coefficients. There is a canonical injection
$$
 i_k:\operatorname{Sym}^k L(1)\longrightarrow
 \operatorname{Sym}^{k+1} L,\qquad
 v\otimes b\longmapsto (k+1)vb
$$
where b in the bottom Tate line maps into L. The quotient is Q_p. The normalized transition of symmetric powers is contraction with the top augmentation divided by the degree: on a monomial a^(n-j)b^j it multiplies by (n-j)/n. It sends a^n to a^(n-1). Thus the classes i_k P_k are a compatible pro-system. The only root contributing residue at w=1 is Z=1, and its v_Z is the canonical split top there. The residue in Sym^(k+1)L is (k+1)a^k b, i.e. the canonical degree-one Tate vector in the normalized logarithm sheaf of Tsuji (4.9). This is the residue-one convention of Tsuji, Definition 5.7. By his Propositions 5.3–5.4 and the Gysin sequence (5.1), the residue identifies the projective limit of these H^1 groups with Q_p. Therefore the compatible system i_k P_k is exactly the classical étale multiplicative polylogarithm Pol^(k+1), not just an expression with the same first scalar coordinate.

At a fixed w with v_p(w)>0, there is at most one ambiguity in recovering the original class from this injected class: the long exact sequence of 0 -> Sym^k L_w(1) -> Sym^(k+1)L_w -> Q_p -> 0 identifies the kernel on H^1 with the image of the connecting map on Q_p. Projecting the connecting class of 1 onto H^1(K,Q_p(1)) gives the Kummer class of w: choose a top lift a and expand g(a^(k+1))-a^(k+1), then divide by k+1 as in i_k. Its valuation is nonzero. The actual moment P_k(w) has projected valuation zero because 1-w is a unit. Thus the classical polylogarithm and this zero-valuation condition specify the full class uniquely at w. This normalization will matter when comparing to a filtered realization.

## AP34b. The equality before projection at an actual bad specialization

Take an active Tate completion in the setting of AP19, GT7 and AP29, with q=t^2, d=v_p(t)>0. We use the even-power identification of the actual pure representation with the Tate representation H_q even at a nonsplit multiplicative prime; the sign twist cancels for even k. The full rational level-two torsion supplies the two moving sections T_+ and T_- represented by t,-t. This assertion concerns their difference at **any** active cusp, whether or not it is the globally selected isolated channel. Let E_k(T) denote Kings's nominal level-four class, ordinary symmetric-power convention, k>=2 even. The coefficients of the full extension are V_{p,k}=Sym^k H_q(1).

For each positive odd l and epsilon=+/-1, put w=epsilon t^l. Since w^4=q^(2l), there is an actual map of Kummer extensions
$$
 \psi_l^\epsilon:L_w\longrightarrow H_q,\qquad
 \text{top}=2l,\quad\text{bottom}=4.
$$
In the finite model it maps (n,Z) to the Tate class of Z^4; equivalently the top exponent is 2ln and the root-of-unity component is raised to the fourth power. The equivalence (n+M,Zw) is compatible since w^4=q^(2l). Let Psi_l denote the induced map on Sym^k(1). Then
$$
 \boxed{ E_k(T_+)-E_k(T_-)
 =-\frac{1}{2k!}\sum_{\substack{l\ge1\\ l\ {\rm odd}}}
 \left((\Psi_l^+)_* P_k(t^l)-(\Psi_l^-)_* P_k(-t^l)\right). }\tag{34.1}
$$
This is equality in H^1(K,V_{p,k}). In particular it involves all higher coordinates of the class. The series converges in the rational local cohomology with its ordinary p-adic topology. No integral Hodge model or global norm theorem is inferred from this equality.

**Proof.** At the finite level M write the preimages of T_epsilon using z^M=epsilon t^a for odd 1<=a<2M, with all M roots in each row. This is the actual full torsor, not only its top projection. With g(q,z)=(1-z) product over n>=1 of (1-q^n z)(1-q^n/z), take the raw ordinary moment of its Kummer class weighted by the kth power of [4]z. For the first sequence of factors put Z=q^n z (n>=0); the resulting l=a+2Mn enumerate each positive odd l exactly once. For the other sequence put Z=q^n/z (n>=1); l=2Mn-a enumerate each positive odd l exactly once again. In the first case [4]Z=[4]z in the Tate torsion, and in the second [4]Z=-[4]z, whose kth powers agree since k is even. Each of these changes of root scheme is defined over K and respects trace. Thus the raw g-moment is exactly
$$
 G_{M,k}^\epsilon=2\sum_{l\ {\rm odd}}(\Psi_l^\epsilon)_*{\cal P}_{M,k}(\epsilon t^l).
$$
The infinite product causes no convergence problem in the finite Kummer groups: in a finite extension containing a root Z, v_p(Z)=ld/M; if ld/M>r+1/(p-1), then log(1-Z)/M has valuation greater than 1/(p-1), so exponentiation gives an Mth root of 1-Z there. This uses the usual log/exp convergence threshold for the normalized valuation and applies at 2 too. Only finitely many l contribute modulo M.

Use the actual smoothed theta product of Kings, Theorem 3.3.1 and §3.3.3, with C=5 or 13 prime to p, so C=1 mod 4 and prime to 6. It is a monomial in q and -z times g(q,z)^C²/g(q,z^C). To reduce z^C to the chosen fundamental interval use g(q,qz)=-z^(-1)g(q,z). All introduced factors are monomials in q,z and signs. Multiplication by C permutes the odd a rows mod 2M, preserves epsilon, permutes the roots, and multiplies [4]z by C. Thus the raw smoothed moment is
$$
 (C^2-C^{-k})G_{M,k}^\epsilon + B_{M,k}^\epsilon,
$$
where C^(-k) is interpreted modulo M and B is the moment of the remaining monomial factors. This statement is in full finite cohomology, with **no assumption that the monomial factors vanish in the higher coordinates**. The formula g(q,qz) follows by shifting its two products, so it introduces no hidden analytic factors. In particular signs at p=2 are included in B rather than discarded.

Here is the cancellation argument for B. Replace t by the variable T on G_m over K and H_q by the Kummer local system L_(T²). Each monomial factor above is a unit on the finite étale cover z^M=epsilon T^a of this curve; all exponents of q and z are integers (the prefactor exponents (C²-1)/12 and (C-C²)/2 in Kings are integral). The reduction exponent floor(Ca/(2M)) is fixed on each row. Thus B_M is a class on this algebraic curve, using the same finite coefficient sheaf. Over the formal field F=K((T)) the nonmonomial factors have positive T-order after subtraction of 1, and have Mth roots by the characteristic-zero T-adic Hensel lemma. Hence B_M restricts to the raw theta moment over the Tate curve with q=T². Those theta moments are compatible in r by Kings's trace construction (Definitions 3.3.3–4, Proposition 3.3.5; project divided tensors to the ordinary symmetric quotient for the raw moment).

Restriction of H^1 of a finite local system on G_m to F is injective. Indeed the decomposition homomorphism G_F -> pi_1(G_m/K) surjects: on arithmetic quotients it is onto, and on geometric pi_1=hat Z(1) the tame inertia of T=0 is onto (all finite geometric covers of G_m are dominated by root covers in characteristic zero). Inflation of degree-one continuous cohomology through a surjection is injective. This also proves injectivity for rational p-adic coefficients directly on continuous cocycles. It follows first that the B_M form a compatible system on G_m, and then that the rational monomial difference B_k^+-B_k^- vanishes there. For the last step use the **whole** vanishing of the relative cusp restriction in AP31a (Kings Corollaries 5.2.3 and 6.3.5, equal residues and zero arithmetic specialization), not merely its projected residue. The formal field F is the completion in the width-two Tate coordinate of that cusp; pulling back the zero class to F is legitimate, and restriction to a full level-four cusp extension if used is injective rationally by restriction/corestriction. The ordinary symmetric-power conversion and the nonzero smoothing scalar do not affect the vanishing. Therefore the B difference also vanishes rationally at the actual point T=t of G_m. This argument is needed for p=2; a root-of-unity statement about the first logarithm would not justify dropping full higher moment classes.

Passing to the limit in the remaining moment formula is justified by the preceding finite bound on the tail. Specifically for each r all terms with ld>p^r(r+1/(p-1)) reduce to zero modulo p^r; the kernel of reduction on integral H^1 is p^rH^1 by the coefficient exact sequence. Local integral H^1 is a finitely generated Z_p-module (the usual local Galois cohomology finiteness for finite rank p-adic representations), so the sums converge. Finally divide the raw ordinary moment by k!, then by -4(C²-C^(-k)), using Kings Lemma 5.1.6, Theorems 4.7.1 and 5.2.2 (the same convention audited in AP30a and CB19). This proves (34.1).

**Actual integral consequence.** If the depth d satisfies d>p^r(r+1/(p-1)), the entire collision class multiplied by 2k! lies in the image of p^r H^1(K,Sym^k T_p E(1)). For the normalized difference at the selected isolated cusp one must additionally multiply by b_k(1-r_k), exactly as AP29. This gives full-class logarithmic-in-depth divisibility, not t-divisibility of the full class: r is of order log_p(d) minus log_p(log(d)+2) at a fixed p. It is an actual integral cohomology estimate, independent of the desired abc inequality. It does not show that the geometric ideal-twisted lattice is the true integral filtered lattice.

## AP34c. The exact reduced filtered-comparison problem

Tsuji, *Crystalline sheaves, syntomic cohomology and p-adic polylogarithms* (2001 seminar notes), (4.9), Theorems 5.8 and 6.9 and Propositions 6.4 and 6.8, identifies the classical relative étale polylogarithm with the explicit log filtered convergent F-isocrystal on the log pointed line over Z_p. These results concern the **relative** log sheaf with its horizontal divisors. We verified the displayed connection, filtration, Frobenius and normalization in those pages. In the rank n logarithm sheaf the frame e_j=(n)_j a^(n-j)b^j has connection e_j -> e_(j+1) dlog w and Frobenius p^(-j). The top polylogarithm extension connection is dw/(w-1) e_1. In the disk w=0 the normalized positive-power horizontal primitive is therefore the alternating ordinary series Li_(j+1)(w)=sum_{m>=1}w^m/m^(j+1), with filtered-minus-horizontal coordinates (-1)^(j+1)Li_(j+1)(w) in e_(j+1). The log filtered Frobenius defect is the p-depleted version, with this sign. This is the solution for the relative isocrystal, not yet a statement about its specialization in Fontaine's B_st.

The precise lemma sufficient to finish the bad multiplicative rational comparison is:

> For w in p Z_p minus {0}, the intrinsic semistable comparison of the actual classical multiplicative moment P_k(w) in the Kummer frame, using log_p(p)=0, has filtered-minus-Frobenius-fixed coordinates
> $$
> s_j(P_k(w))=(-1)^{j+1}(k)_j\operatorname{Li}_{j+1}(w),\quad 0\le j\le k,
> $$
> in the frame a^(k-j)b^j tensor Tate. Here the Frobenius-fixed splitting is the one with zero top correction and the usual logarithmic trivialization at the cusp.

The frame is the crystalline/semistable Frobenius eigenframe for the Kummer extension, not a basis obtained by an arbitrary specialization of the horizontal multivalued complex periods. The lemma requires compatibility of the relative comparison with the specialization to the vertical log point carrying w (including p=2). It is **not** proved here. Tsuji's relative comparison alone does not establish that specialization with its integral structures; substituting w in a relative differential equation is not a proof of the lemma. The zero-valuation characterization in AP34a removes the possible augmentation connecting class when using the classical Pol instead of its moment preimage. This reduces the intrinsic higher-coordinate problem to a specific classical multiplicative comparison, rather than a new elliptic syntomic construction.

If the lemma holds, applying the functorial rational comparison to (34.1) yields exactly AP32. In fact psi_l multiplies the jth pure coordinate by (2l)^(k-j)4^j: in the rational Frobenius eigenframe the distinct eigenvalues force the map to be diagonal, and its top and bottom maps are already specified. It is compatible with the log_p branch because 4 log_p(w)=2l log_p(q). The opposite-sign difference retains the odd m. Collect n=lm with l,m odd; l^(k-j)m^(-j-1)=l^(k+1)n^(-j-1). Thus on the normalized collision class the coordinates would be
$$
 u_k(-2)^j(k)_j\sum_{n\ge1,\ n\ {\rm odd}}
 \frac{\sigma_{k+1}(n)}{n^{j+1}}t^n,\qquad
 u_k=\frac{2^k}{k! b_k(1-r_k)}.
$$
In this formula there is no leftover logarithmic Kummer term, because the whole monomial difference canceled in (34.1). The factorial, orientation, and the factors 2l and 4 all agree with AP30–32. The convergence of the local cohomology sum allows applying the rational comparison, which is an additive continuous linear map on the finite-dimensional semistable extension space. Under this lemma AP32's all-coordinate divided bounds then give the rational intrinsic estimates on this specified frame; matching that frame with the actual geometric integral lattices is still a separate requirement. Do not mark the lemma or integral comparison as established.

**For A-003:** this is a full local cohomological target: the maps psi_l, the two multiplicative moments, and their theta/corestriction equality, not just F_k or its first derivative. A's corrected witnesses and their boundary differential can be tested against the individual unit moments of 1-Z and their full Kummer coefficients; any such comparison must retain the monomial term until the AP31 cusp cancellation, as well as the two other actual residues. There is no asserted global comparison with the cyclic norm-witness orders of A15.

**References.** Guido Kings, *Eisenstein classes, elliptic Soulé elements and the l-adic elliptic polylogarithm*, [arXiv:1304.7161](https://arxiv.org/abs/1304.7161), v2, especially Theorem 3.3.1, §3.3, Lemma 5.1.6, Theorems 4.7.1 and 5.2.2, Corollaries 5.2.3 and 6.3.5. T. Tsuji, [seminar notes, 20 February 2001](https://swc-math.github.io/dls/DLSTsuji2.pdf), pp. 10–16. The finite moment decomposition, full monomial cancellation using AP31, and the explicit change of coefficients are the new arguments here. Standard continuous étale cohomology and local Kummer theory are used; no unproved assertion about integral prismatic semistable comparison is used in (34.1).
