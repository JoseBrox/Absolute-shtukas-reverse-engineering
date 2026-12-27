# Bounded auxiliary fields for virtually nilpotent normal closures

Adapted, with attribution to **JoseBrox**, from [PR #25](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/25), [S07-F §§4.1–4.3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4d39ac0a589535681dd117daefca7a4d997e4a9c/research/all-degree-vojta/tower-field-classes.md#4-an-explicit-quotient-discriminant-lemma-for-virtually-nilpotent-groups) (head 4d39ac0a589535681dd117daefca7a4d997e4a9c; source Git blob 3dd26567f6a2026ec38bfff0d5e8d441be5a9c58). The two discriminant facts used as equations (F7)–(F8) in that source are stated and justified here. This note does not assume or establish adaptive Fourier transport, proof-search effectivity, or a Vojta inequality.

Let \(\delta_E=[E:\mathbb Q]^{-1}\log|\operatorname{Disc}(E/\mathbb Q)|\) for a number field \(E\). Write \(O_p(G)\) for the largest normal \(p\)-subgroup of a finite group \(G\). For a faithful transitive permutation action on a finite set \(\Omega\), let \(\mu(g)\) be the fraction of points moved by \(g\).

## Theorem

Let \(F/K\) be finite separable with normal closure \(N/K\) and group \(G\). Suppose \(G\) has a normal nilpotent subgroup of index at most \(M\). Put \(P=\operatorname{Fitt}(G)\), the largest normal nilpotent subgroup, \(K_0=N^P\), and \(F^*=FK_0\). Then
\[
 [K_0:K]\le M,\qquad [F^*:F]\le M,\qquad
 \delta_{K_0}-\delta_K\le 2M^2(\delta_F-\delta_K),
\]
\[
 \delta_{F^*}-\delta_F\le\delta_{K_0}-\delta_K .
\]
Moreover \(F^*/K_0\) has a tower of cyclic extensions of prime degree. The constants do not depend on the primes dividing \(P\).

## 1. Motion outside a normal \(p\)-core

Suppose \(P=O_p(G)\) has index \(m\) in a faithful transitive action. There are at most \(m\) equally sized \(P\)-orbits. A nonidentity element \(x\) of order prime to \(p\) moves at least \(1/(2m)\) of the whole set. If it moves an orbit as a block this is immediate. Otherwise it acts nontrivially on some block. If it has no fixed point there it moves that whole block. In the remaining case fix a point and write the block as \(P/Q\), where \(Q\) is the stabilizer and \(x\) normalizes \(Q\). A fixed coset \(uQ\) satisfies \(u^{-1}xu\in Qx\); the cyclic group it generates is a complement to \(Q\) in \(Q\rtimes\langle x\rangle\). Coprime complement conjugacy (Schur–Zassenhaus) adjusts its representative by \(Q\) to commute with \(x\): once the complementary cyclic subgroups agree, their elements over \(x\) agree. Thus the fixed-coset fraction is
\[
 \frac{|C_P(x)|}{|C_P(x)\cap Q|\,[P:Q]} .
\]
It is a power of \(p\), and at most \(1/p\) since the chosen block action is nontrivial. At least half the block is moved.

If \(g\notin P\), the normal closure of its image in \(G/P\) is not a \(p\)-group: \(O_p(G/P)=1\) by maximality of \(P\). By Cauchy's theorem it contains an element of prime order distinct from \(p\). This element is a word of length at most \(m-1\) in conjugates of the image of \(g\) and its inverse, by taking a shortest path in the corresponding finite Cayley graph. Lift the word to \(G\) and raise it to the \(p\)-part of its order; the resulting element of order prime to \(p\) still has nonidentity image. Each lifted factor moves fraction \(\mu(g)\), and a power cannot increase support. Comparing with the previous paragraph gives
\[
 g\notin P\quad\Longrightarrow\quad \mu(g)\ge \frac1{2m^2}.
\]
The case \(m=1\) is vacuous.

## 2. Motion outside the largest normal nilpotent subgroup

Now let \(P=\operatorname{Fitt}(G)\) and \([G:P]\le M\). Let \(J\) be the kernel of the action on the \(m_0\) equally sized \(P\)-orbits. If \(g\notin J\), it moves at least one full block, hence at least \(1/M\) of the points.

On a block \(B\), fix a point with stabilizer \(Q\) in \(P\). The Sylow product \(P=\prod_pP_p\) identifies the block with \(\prod_p P_p/(P_p\cap Q)\), as every subgroup of a finite nilpotent group splits across its Sylow factors. Each \(g\in J\) acts by a product of coordinate permutations: if \(g\omega=t\omega\), its action on \(u\omega\) is \(gug^{-1}t\omega\), and conjugation preserves the Sylow factors. Let \(\Gamma_{B,p}\) be the image on the indicated coordinate set. Its transitive normal \(p\)-subgroup from \(P_p\) has index at most \(M_1=[J:P]\).

Intersect, over all \(B,p\), the preimages in \(J\) of \(O_p(\Gamma_{B,p})\). This intersection contains \(P\) and is normal in \(G\): conjugation permutes the blocks and induces coordinate identifications preserving the Sylow labels. The combined coordinate actions are faithful, so this subgroup embeds in a finite product of \(p\)-groups and is nilpotent. Maximality gives that it equals \(P\). Thus \(g\in J\setminus P\) acts outside one coordinate \(p\)-core; the preceding lemma gives motion at least \(1/(2M_1^2)\) in that block. As \(m_0\le [G:J]\), its global motion is at least \(1/(2m_0M_1^2)\ge 1/(2M^2)\). Therefore every \(g\notin P\) moves at least \(1/(2M^2)\) of the original set.

## 3. From permutation motion to discriminants and the tower

**Normalized conductor comparison (the input used in F7).** For a subgroup \(I\) of the Galois group, the normalized codimension of fixed vectors in a permutation representation on \(\Omega\) is \(|I|^{-1}\sum_{g\in I}\mu(g)\), by orbit counting. The permutation representation for an intermediate field \(E/K\) has degree \([E:K]\), and its finite Artin conductors give the relative discriminant ideal. At each prime the same nonnegative ramification-group weights occur in the Artin conductor formula for both representations. Thus a pointwise domination of normalized codimensions by a constant gives the same inequality for \(\delta_E-\delta_K\), after dividing conductor exponents by permutation degree and logarithmic norms by \([K:\mathbb Q]\). This is the finite conductor–discriminant formula, not an Artin holomorphy input.

**Different under base change (the input used in F8).** For finite number field extensions \(E/K\) and \(L/K\), the relative different of \(EL/L\) divides \(\mathfrak D_{E/K}\mathcal O_{EL}\). Locally choose an integral generator of the original local ring of integers over the base local ring. Its new minimal polynomial divides its old monic minimal polynomial over the new local ring; the new different divides the derivative of the new minimal polynomial at the generator, which in turn divides the old derivative. Taking norms and normalizing shows \(\delta_{EL}-\delta_L\le\delta_E-\delta_K\), with no disjointness assumption.

For \(H=\operatorname{Gal}(N/F)\), the original action on \(G/H\) is faithful by normal closure. The normalized codimension of \(I\)-fixed vectors in the inflated regular action on \(G/P\) is \(|I\setminus P|/|I|\). Section 2 bounds this by \(2M^2\) times the normalized codimension in the original action. Apply the conductor comparison with \(K_0\) and \(F\), then the base-change inequality with \(E=K_0\) and \(L=F\). This proves the discriminant bounds. The degree bound follows from \([G:P]\le M\) and the elementary compositum degree inequality.

Finally \(N/K_0\) has group \(P\), and \(F^*\) is the fixed field of \(H\cap P\) there. Every subgroup of a finite nilpotent group is a product of its Sylow intersections and has a chain up to the whole group with each step normal and of prime index. In a finite \(p\)-group, a proper subgroup is properly contained in its normalizer; adjoining one order-\(p\) subgroup of the normalizer quotient gives the next step. Reverse the group chain for the cyclic field tower.

## Replay and scope

The [focused exact replay](../../computations/virtually-nilpotent-quotient-discriminant/check_motion.js), adapted from the finite-group segment of the same PR, checks nine finite groups, all subgroups in those groups, and the faithful coset actions and conductor-term comparisons reported in its [output](../../computations/virtually-nilpotent-quotient-discriminant/output.json). The finite examples test the group inequalities only; the general proof and the two discriminant inputs are as above. No field enumeration, local Fourier hypothesis, or effective search for exceptional loci is used.
