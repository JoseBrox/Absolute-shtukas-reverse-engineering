# AKS1–8 — Arithmetic base, pointed logarithmic Frobenius–Witt cotangent and exact local compatibility

F0.7a / F0.5c-D, CP-071. Base: CP-070 (dadffaafa8543a4715dec9fd496d13d68b6ee19d). Independent coordinator audit of a research handoff, with extensions AKS6–8. The local theory and negative controls are not an identification of an absolute-shtuka space or a global height theorem.

## 1. Why the base is now a co-primary foundational target

In the public [MathOverflow discussion](https://mathoverflow.net/questions/518553/would-a-shtuka-over-operatornamespec-bbb-z-prove-effective-results-in-numbe), Scholze distinguishes the hypothetical Weil-type arithmetic base from its shtukas and suggests a differential theory yielding an arithmetic Kodaira–Spencer class. He explicitly does not claim knowledge of the announced mathematical content. Compare his ICM 2018 [survey, §9](https://www.math.uni-bonn.de/people/scholze/Rio.pdf). This is a strong architectural clue, not an input theorem. In the function-field height proof the degree of the canonical logarithmic base cotangent is known independently of the section. That is precisely what our arithmetic target lacks.

The earlier record rejects particular constructions, not all arithmetic KS theories. CP-010 K5–7 excludes ordinary generic derivations and the fixed algebraic comparison; S064/S127/S365 in the catalogue were screened, not universally refuted. Ch. 18 AD1–5 obtains a relation-specific arithmetic differential quotient whose desired sign is essentially the original abc inequality. CP-064 BP1/BP2 separates fake marks from genuine variation. FL15c excludes inexpensive fixed nonconstant algebraic moment subspaces. FL16 obtains a real geometric logarithmic KS coupling and Frobenius-lift torsor, not a global arithmetic one. FL25 gives the exact log contact determinant: reduced support has the unknown sign, full depth makes positivity elementary only at a potentially linear transfer cost. Ch. 55 PQ1–4 remains a counterexample to blanket motion-lattice positivity.

Faltings' 1999 obstruction concerns a classical compatibility axiom for arithmetic KS classes (not a universal prohibition of arithmetic differentials). The statement and modification are described in Dupuy–Zureick-Brown, [JTNB 31 (2019), §1](https://jtnb.centre-mersenne.org/articles/10.5802/jtnb.1086/). We did not independently verify Faltings' full original proof. The 2019 total-p-differential construction and Saito's FW theory already give meaningful twisted arithmetic differentials. Takeuchi's 2026 logarithmic version and Mao's derived pre-log version make the exact FL25 chart testable.

**Source scope.** Mao [arXiv:2608.04487v3](https://arxiv.org/abs/2608.04487v3), 7 Sep 2026, §4, Theorems 4.8–4.9 (pp. 15–16), and §4 introductory definition were independently inspected in the PDF, including page images; the relative-prism theorem 3.26 concerns the indicated relative ordinary theory, not an absolute supported log theory. Ishizuka–Shimada [arXiv:2611.22214v1](https://arxiv.org/abs/2611.22214v1), 17 Nov 2026, main theorem, Construction 3.5, Theorems 3.1 and 3.7 and the factorization in the latter's proof were inspected (including pp. 2 and 9 images). These preprint statements are explicit external mathematical inputs, not independently re-proved in full. Shimada [arXiv:2608.21772](https://arxiv.org/abs/2608.21772) defines an ordinary arithmetic KS class detecting mod-p² Frobenius lifting and a relative compatibility version; abstract and statement-level material verified, full PDF unavailable in this session. We do not use its unverified details as a proof of a log or integral theorem. Connes–Consani [arXiv:2606.06604](https://arxiv.org/abs/2606.06604) is a serious independent finite-real base candidate at the level of its publicly described construction; its abelian local/complex Weil torsors are not the full nonabelian Galois realization. No comparison to FL19 follows from the abstract.

## 2. AKS1 — Ordinary base-change splitting (proved)

For a Cartesian derived base change Y=X x_S B, S=Spec Z[1/N], the universal property of the derived tensor product gives

    L_{Y/S} = pr_X^* L_{X/S} ⊕ f^* L_{B/S}.

The transitivity triangle over B splits, hence the ordinary connecting KS map L_{Y/B} -> f^* L_{B/S}[1] is zero. This also follows by extending any base derivation on the B factor and fixing X. The original rational point is constant for derivations fixing Q. A genuinely moving section can have a differential even in a constant family; the assertion concerns the given fixed rational section and the family KS class, not arbitrary new moving sections or all ringed stacks. Merely adjoining an independent ordinary variable cannot fix the problem.

## 3. AKS2 — Pointed log FW complex of a thickness chart (proved on Mao's stated input)

Work first discretely with R=Z_(p), k=F_p, the associated log chart S_r=(R,N,1 maps to p^r), r>=1. When writing a chart map with a unit use the associated log structure, equivalently adjoin the units in the pre-log chart. Ordinary log cotangent is invariant under logification; Mao's pointed fiber construction gives the same invariance here. Shifts are cohomological. The regular log-polynomial presentation (R[T],N,T), relation T-p^r gives L^{log}_{S_r/Z}=[R -> R] with arrow p^r up to sign (degrees -1,0). R is Z-flat; after Frobenius-twisted reduction its differential is zero. Mao 4.8–4.9 gives the natural pointed triangle

    k --m_r--> F_r --> k[1] ⊕ k --partial_r--> k[1],

with m_r=d(p). The strict reduction has relative cotangent k[1]; no other monoid relation is introduced in that reduction.

For any k-module M and FW derivation d:R -> M, write m=d(p). Directly using FW addition, twisted product, and inversion of units,

    d(a)=overline((a-a^p)/p) m = overline(delta_p(a)) m.

On integers this follows by induction from d(1)=0, with additive correction (a^p+b^p-(a+b)^p)/p. On p-local fractions it follows from the product rule and inversion; delta_p obeys that rule modulo p since its integral product error is p delta_p(a)delta_p(b). The log generator b=d^flat(1) satisfies

    d(p^r)=(p^r)^p b=0,
    delta_p(p^r)=p^{r-1}-p^{pr-1}.

Thus H^0(F_1)=k b with m_1=0, and H^0(F_r)=k m ⊕ k b for r>=2. Corepresentability on discrete coefficients and the pointed triangle force partial_1 to be a unit on H^{-1} and partial_r=0 for r>=2. Consequently F_1 is k in degree zero, F_r for r>=2 is isomorphic in D(k) to k[1]⊕k². This last assertion is not a coherent splitting of a tower. In particular there is no normalized d(p)=1 on the reduced log chart, but the log direction b remains. The ordinary FW theory with the log structure forgotten is k, not this complex. The calculation of H^0 and the normalization obstruction is elementary independent of the derived input.

For r=ds, ring-direction chart map S_r -> S_s, identity on R, log generator maps to d times the generator of S_s. H^0 sends m_r to m_s and b_r to d b_s (with m_1=0). The ordinary relation maps by the derivative of T_s^d-p^{sd} at T_s=p^s, namely d p^{r-s}; this is zero mod p if r>s. By the natural pointed triangle this gives the zero map on H^{-1}(F_r) for every proper transition. These are first-order maps, not an assertion about all higher homotopies or prismatic levels.

## 4. AKS3 — Actual marked local derivative (proved on the same input)

On A=R[t] with log generator t (or a suitable localization at units), evaluate at the actual contact t=u p^e, u∈R^×, r|e. The log section sends the generator to u times the chart generator to the power n=e/r. The source pointed log FW complex pulled back to k, V, is k² in degree zero: its log-polynomial cotangent is free in degree zero and its extension by the prime direction has no negative cohomology. Use the universal basis d(p), d^flat(t). Then the map V -> F_r on H^0 is

    r=1:  (0, e)
    r>=2: ((1, chi),(0,n)),  chi = bar(u)^(-p) overline(delta_p(u)).

The unit term follows from d^flat(u)=u^{-p}d(u); it is not a free correction. Consequently for C_r=cofib(V -> F_r),

    dim H^{-1}(C_r)=1+1_{p|n},  dim H^0(C_r)=1_{p|n},

all other groups zero. At r=1 and p|e the entire degree-zero map is zero. The six contacts of (96,119,215) have e=5 at 2 and e=1 at 3,5,7,17,43, so this particular reduced log coefficient is nonzero everywhere active; it does not prove nonvanishing of the true elliptic residual. The primitive balanced family (p^p,p^p+1,2p^p+1) has a reduced contact e=p and refutes universal nonvanishing of this first-order derivative.

## 5. AKS4 — Same-chart log Frobenius threshold (elementary)

On Z/p^N with log generator mapping to p^r, every unital ring endomorphism is the identity. A lift of the absolute special-fiber log Frobenius on the fixed chart must send its generator to its p-th power times a unit w with w=1 mod p. It requires p^r=w p^{rp} mod p^N. For r<N unequal truncated valuations forbid it; for N<=r both sides vanish and w=1 works. Hence the threshold is exactly N<=r. This is a lift on the fixed chart, not a strict log morphism in the technical sense. It does not forbid different-endpoint relative maps or a derived/prismatic replacement.

## 6. AKS5 — Independent base degree criterion (conditional, not a foundational construction)

Suppose a Weil-type enriched arithmetic base for K, with reduced support S, has a rational rank-one finite-real base differential realization D_{K,S}, whose lattices/metrics and legitimate auxiliary charges are fixed independently of a triple outside K,S. Require a geometrically induced nonzero rational map from the pulled-back marked logarithmic cotangent line with its stable metric to D_{K,S}. In the Legendre log double chart the geometric KS identifies the appropriate moduli cotangent with H^{⊗2}; compare the actual pointed arithmetic geometry, not an arbitrarily chosen scalar. For a fixed curve with moving marks the pointed universal log curve must replace unpointed KS.

With degrees and heights normalized by [K:Q], require independently

    deg(D_{K,S}) <= r_K(S)+d_K+εh+C_ε,
    sum_v log^+ ||f_v|| <= εh+C'_ε

including every finite and Archimedean place, wild descent and all auxiliary charges. The product formula gives the signed log norm sum deg(source)-deg(target); thus h_log<=r_K+d_K+2εh+O_ε(1). Over Q and the three-cusp moduli line, the log line is O(1), so h_log=log c+O(1). Use arbitrary smaller ε and absorb the height error. This is an exact conditional transfer, not a proof of the existence of the line, the map or either estimate; higher genus and effectivity need their own arguments. Over Q, merely optimizing an unspecified rational map of lines can attain the positive part of the degree difference (choose integral generators for both finite lattices). Such an existential norm assertion alone is thus not independent evidence; a functorial arithmetic map and an independent degree mechanism are indispensable. FL25 and the existing same-object gate remain binding.

Finite-support direct sums of FW reductions rationalize to zero. A product need not be torsion (the tuple of 1 mod p has infinite order), but any continuous additive homomorphism from a compact product/inverse limit of finite additive groups to a real vector group vanishes. This excludes that simple topological regulator, not a derived period realization.

## 7. AKS6 — Canonical cancellation in the relative FW cone and exact chart transitions (new coordinator extension; derived input Mao 4.8–4.9)

**General relative cancellation.** For a morphism A->B of p-flat pre-log rings, the natural pointed FW triangles, after base change to B/p, have the same left term B/p and identity there. Taking cofibers of the vertical maps gives the natural equivalence

    cofib(FW_log(A) ⊗^L_{A/p} B/p -> FW_log(B))
      ≃ L^{log}_{B/A} ⊗^L_{B, ψ_B} B/p.

Here ψ_B is reduction followed by Frobenius on the ring; the relative log cotangent uses the actual monoid map. Indeed Mao's fiber construction is natural in pre-log rings, and the cofiber of the identity on the common distinguished point is zero; the remaining cofiber is ordinary log transitivity followed by twisted reduction. Derived tensor preserves these triangles. The equivalence is of underlying relative complexes, not of all pointed extension data. Thus an unpointed relative FW cone, by itself, cannot supply a new arithmetic prime-derivative direction beyond twisted ordinary relative log deformation. Retain the pointed square or higher connecting data, particularly for RAG. This is not a no-go for a richer base category.

**Marked application.** Apply the equivalence to AKS3. The actual FL25 cone has model [R² -> R] with row (p^r,n_r), n_r=e/r. It can be formed by the log polynomial lift t -> u T_r^{n_r}; dlog(u)=0 in ordinary relative cotangent over Z. After Frobenius-twisted reduction the resulting C_r has model

    [ k z_r ⊕ k w -> k b_r ],  row (0, n_r), degrees -1,0.

In particular the underlying relative cone has forgotten chi_p(u); the full pointed FW map has not. This strengthens the dimension-only statement of AKS3 to a natural identification with the actual ordinary relative comparison. For r=ds, d>1, both dividing e, the genuine chart morphism gives the maps between ordinary integral cone models

    degree -1: diag(d p^{r-s},1),   degree 0: multiplication d.

They commute with the rows since d p^r=(d p^{r-s})p^s and d n_r=n_s. The relation coordinate follows from factorization of T_s^d-p^{sd}; the suspended source log coordinate is unchanged. The polynomial lifts of the marked section compose exactly. After reduction, the first diagonal entry is zero. Therefore

    rank H^{-1}(C_r -> C_s) = 1_{p|n_r},
    rank H^0(C_r -> C_s)    = 1_{p|n_r} 1_{p ∤ d}.

Proof: the kernel of (0,n_r) always contains z_r, which maps to zero; its w-coordinate survives precisely if p|n_r. On H^0, if n_r is a unit the source is zero; otherwise both cokernels are k and the map is d mod p. This uses the actual chain maps, not a guessed splitting of the FW absolute objects.

In particular if e=p^a e_0 with p∤e_0 and a>=1, the canonical passage S_{p^a}->S_1 over the same marked contact has *zero* map on the entire C in D(k): its cohomology maps are zero, and over the field k a map of bounded complexes is zero in D(k) if its cohomology maps vanish. The source H^{-1} is nonzero but killed; reduced H^0 may be nonzero. The transition is not evidence that the full coherent higher diagram or integral class vanishes. It proves that taking only these ordinary relative first-order cofibers and their images along thickness contraction cannot furnish a detector of that source residual.

The result also isolates an important type distinction: the FW class at a fixed ordinary base R is torsion; even the canonical relative cone does not add a rational comparison. A new arithmetic space must retain genuine variation and independently metrized realization rather than formally cofiber the same base point.

## 8. AKS7 — Relative Frobenius transport and exact compatible marked log lift criterion (new, elementary)

First, in ring direction S_r -> S_s over Z/p^N, prescribe monoid multiplier p and a unit w≡1 mod p. A map exists iff min(r,N)=min(ps,N), by p^r=w p^{ps} mod p^N. If r<N, this forces r=ps and w≡1 mod p^{N-r}; if both exponents are >=N every such w works. In particular S_{ps}->S_s with w=1 is a genuine relative map at **all** precisions, and if ps|e it commutes with the same marked section from A, since p(e/(ps))=e/s. It scales the characteristic monoid like Frobenius but is a different-endpoint map over the identity of the marked moduli chart, not an absolute Frobenius endomorphism of that chart. The degree-zero absolute FW map kills b_{ps}; the relation map vanishes mod p. When s=1 it kills the entire absolute FW complex in D(k). AKS6 describes the corresponding relative marked cone loss. Thus changing thickness solves existence of chart transport, not faithfulness of the detector.

Second, fix a same-chart precision N<=r|e. Write a=u p^e; work on the polynomial/formal log chart at t=a over Z/p^N. Prescribe a log Frobenius lift on the moduli chart t -> t^p v(t), with log generator sent to its p-th power times v(t), where v is a unit reducing to 1 mod p. On the fixed arithmetic chart S_r a candidate lift sends the generator to its p-th power times w, w≡1 mod p. Both underlying rings at the section commute automatically since a=0 modulo p^N. Equality of the log generator images is a stronger requirement:

    u w^n = u^p v(a) mod p^N,    n=e/r.

Equivalently w^n = u^{p-1} v(a) in U_1=(1+pZ/p^N)^×. This is necessary and sufficient for compatible lifts: it checks the log generator and the ring map and the unit part is fixed on constants. The condition retains the true multiplier u.

For odd p, U_1 is cyclic of order p^{N-1}, and the image of n-th powering is U_min(N,1+v_p(n)); its kernel has size p^min(N-1,v_p(n)). Here U_j means 1+p^j Z/p^N. For p=2, odd n gives an automorphism. Even n and N>=2 have image U_min(N,2+v_2(n)) and kernel of size 2^{1+min(v_2(n),max(0,N-2))}, by the sign times principal-unit decomposition at N>=3 and direct check at N=2. At N=1 the group is trivial for all n. Thus the compatible-lift criterion and number of possible w are exact at every prime and allowed precision; if N>r there is no same-chart base lift by AKS4. No coefficient or wild descent claim follows.

At N=2 this gives the explicit FW obstruction on normalized lifts: put v(t)=1+p z(t), w=1+p b. Equality becomes z(a)=chi_p(u)+n b mod p. This exactly matches AKS3, with d(p)=1 on the thick chart. If p∤n there is one b for each prescribed z(a). If p|n there are p choices of b only when z(a)=chi_p(u), otherwise none. Reduced r=1 has no normalized lift at N=2. This derives the log relative compatibility directly on the original contact charts without relying on an unproved logarithmic extension of Shimada. It is local and does not compare the FL16 Hodge overlap or actual theta support; that is the next proof obligation.

## 9. AKS8 — Exact ordinary Nygaard control (new deduction on Ishizuka–Shimada 3.1, 3.7)

Let R' be a p-torsionfree p-quasisyntomic Z_p-algebra with A'=R'/p smooth of relative dimension d<p over F_p. Put L=L_{A'/F_p}, a projective module locally of rank d, and F^*L its Frobenius pullback. The cited Theorem 3.7 has first term

    Fib(α(L)[-p]),  α: Λ^p L -> F^*L[p-1].

Since Λ^p L=0, this term is **F^*L[-2]**, not zero in general. Moreover Theorem 3.1 identifies Cofib(θ_{R'}) with Fib(c_{R'}[-p]), where c_{R'}[-p]:Λ^p L[-p]->A'. Thus when d<p there is a natural equivalence Cofib(θ_{R'})≃A'[-1]. Theorem 3.7 is in this case exactly the shifted pointed FW triangle (up to the standard triangle sign):

    F^*L[-2] -> A'[-1] -> FW(R')[-1] -> F^*L[-1].

This follows also from its proof via the fiber sequence of a composition with zero source. The last map is the FW projection to the twisted ordinary cotangent, so the first term cannot be dropped. On affine smooth charts the FW extension itself splits as modules, not with a unique coherent splitting.

Take R'=Z_p⟨t⟩ (p-adically completed polynomial ring, or an allowed smooth localization) and B'=Z_p, and the actual evaluation t->u p^e. Both are p-torsionfree p-quasisyntomic; their special fibers are smooth of dimensions one and zero, strictly less than every prime p. The induced map on the ordinary Nygaard cofiber after base change to k is k[-1] -> k[-1], the identity under the natural identifications from Theorem 3.1. Its relative cone vanishes, independently of e,u and r. The ordinary absolute Nygaard piece of B' alone cannot distinguish any of the log structures S_r. This is a precise negative control for the proposed interface: a comparison factoring through this ordinary cofiber cannot carry the logarithmic marked contact or the coupled residual. It is NOT a vanishing claim about log-prismatic Nygaard, a supported coefficient, all Nygaard grades, or the full arithmetic obstruction. Use actual log and relative supported objects, and compute rather than discard the higher obstruction term.

## 10. Programme and gates

F0.7a is a new bounded co-primary foundational work package of P0, with F0.5c remaining the arithmetic implementation and independently matched determinant test. Start with a site or groupoid with precise objects, morphisms, relative diagonal, pointed deformation theory and local specialization functors. Require actual nonzero marked arithmetic variation outside AKS1, both Frobenius endpoints, actual nonabelian extension/phase, wild log support and an independently defined real realization. Three ordered candidates: (i) pointed logarithmic FW on a relative realization/deformation groupoid with honest log-prismatic/Nygaard comparison, (ii) a restricted relative addition diagonal over the common multiplicative data in the cyclotomic Gestalt setting, (iii) independent finite-real Weil-type geometry, including the Connes–Consani candidate as a test, not an identification. No unproved universal forgetful-map surjectivity or six-functor property is assumed.

First promotion milestone: actual nonzero common marked arithmetic differential/KS operation on the weight-four Legendre coefficient, with verified local FW/derived and wild supported specializations and correctly typed independent finite-real target. Foundational promotion additionally requires independent canonical base-degree bound and affordable same-object map (AKS5), and the unchanged AP4/GP/RAG-P1/ULS-P1 gates for their respective routes. The full integral supported comparison, the actual CB95 marked bit and two-zero scalar, CB96 residual prime mass and global independent lower degree remain open. No new proof of abc, Vojta, global spectral positivity or any published identification is claimed.

The [standing atlas](../benchmarks/marked-comparison-atlas.md) includes the new relative cancellation, unit-lift, deep wild contact and ordinary Nygaard negative controls only where applicable. Independent exact finite checks: node ../../computations/CP071/check_pointed_fw.js (from this directory), see checkpoint for output. No Lean certificate or independent specialist review yet.
