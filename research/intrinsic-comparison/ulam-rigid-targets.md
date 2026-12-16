# CP-S19-R. Rigidity in a larger target

16 December 2026 · Support/S · F0.7b · [Checkpoint](../../checkpoints/CP-S19-arithmetic-shtukas.md) · Proposed result for Main/D

Ulam.ai, Theorems 8.3 and 9.3 rule out making the ranked Gaussian fibre **itself** rigid under independent products. The argument uses a presentation of the tensor unit by the given generator. It is tempting to embed the fibre exactly into a much larger rigid abelian category where that presentation is unavailable. The following test still applies there. It does not impose any tensor comparison on the embedding.

## 1. A target bound without a generator

Let $\mathcal B$ be a rigid abelian monoidal category, tensor biadditive, with a faithful finite nonnegative additive rank $l$. Neither symmetry nor a multiplicative rank is assumed. Write $X^\vee$ with coevaluation $\mathbf1\to X\otimes X^\vee$ and evaluation $X^\vee\otimes X\to\mathbf1$. Put
$$
 \omega_X(t)=\sup_{K\subseteq\mathbf1,\ l(\mathbf1/K)\le t}
                           l((\mathbf1/K)\otimes X).
$$
Tensoring is exact on both sides by the two adjoints. Hence $\omega_X\le l(X)$. For any finite filtration of $X$ with successive quotients $X_i^{\oplus m_i}$ one has
$$
 l(X)\ \le\ \sum_{m_i<b}m_i l(X_i)
                +\omega_X\big(l(X\otimes X^\vee)/b^2\big)           \tag{1}
$$
for every integer $b\ge1$.

Indeed set $K$ equal to the intersection of the kernels of the coevaluations of the $X_i$ with $m_i\ge b$, or the whole unit if there are none. Then $K\otimes X_i=0$ on these terms, since coevaluation tensored with $X_i$ has a left inverse and the restricted composite is zero. On the other terms it embeds in $X_i$. Filtering $K\otimes X$ bounds its rank by the sum in (1). The quotient $\mathbf1/K$ embeds in the direct sum of the corresponding $X_i\otimes X_i^\vee$. Filtering $X\otimes X^\vee$ in both variables and retaining these diagonal terms bounds $l(\mathbf1/K)$ by $l(X\otimes X^\vee)/b^2$, as in Ulam Lemma 9.2. Now take the complementary quotient of $X$ to get (1).

**Continuity.** If the subobject lattices of the unit and $X$ have monotone bounds with the limiting ranks, then $\omega_X(t)\to0$ as $t\downarrow0$. Otherwise choose $K_j$ with $l(\mathbf1/K_j)\le2^{-j}$ and $l((\mathbf1/K_j)\otimes X)\ge\varepsilon>0$. The tail meets $H_j=\bigcap_{i\ge j}K_i$ have codimension at most $2^{1-j}$, so increase to the whole unit. Their tensors with $X$ increase to $X$. To justify the last assertion, an upper bound $B\subset X$ on all $H_j\otimes X$ makes every $H_j$ land in the kernel of the adjoint $\mathbf1\to (X/B)\otimes X^\vee$ of $X\to X/B$. That kernel is the unit, forcing $B=X$. Rank continuity on $X$ gives a contradiction since $H_j\subseteq K_j$. If the unit is simple, the stronger $\omega_X(t)=0$ holds for $t<l(\mathbf1)$ without any completeness.

## 2. Consequences for independent products

Take an exact functor from the constructible subquotient diagrams to $\mathcal B$, sending the ambient generator to $X\ne0$. Suppose target rank is bounded by a fixed constant times source rank on the indicated subquotients. This includes rank-preserving realisations and in particular does not demand that $X$ generate $\mathcal B$. If $\omega_X(0+)=0$, such a functor is impossible in the following situation.

Assume exact external products on disjoint supports with multiplicative ranks as in Theorem 8.1. Suppose a finite filtration on each fresh support has a factor consisting of $q_j\ge2$ copies of the same object, accounting for rank fraction $c_j$ of the ambient rank one. Assume the disjoint product of the ambient objects is again the ambient object, and $\sum_j c_j=\infty$. Successively refine on $r$ supports. For each choice of factors the corresponding subquotient has multiplicity at least $2^N$ where $N$ counts selected repeated factors. By biexactness and the rank law its weight in this calculation is the product of the individual weights. Consequently for $b=2^h$ the total source rank of low-multiplicity terms is at most
$$
 \Pr(N<h)\le 2^h\mathbf E(2^{-N})
      =2^h\prod_{j\le r}(1-c_j/2)\le 2^h\exp(-\tfrac12\sum_{j\le r}c_j).
$$
There is no joint probability assertion on arbitrary flags here, just the weights of this filtration. Apply (1), first letting $r$ increase at fixed $h$ and then letting $h$ increase. We get $l(X)=0$, impossible. The same proof only needs the images of the low terms to have vanishing total rank at fixed $h$.

For Ulam's setting the initial repeated factor is $D\oplus D$ of Theorem 8.3 and the $c_j$ are the same positive constant. Its existence uses the non-positive-semidefinite Gram witness of Theorem 3.1. If all three-subobject defects on the generated lattice vanished, finite cuts would generate finite distributive lattices by the distributive law and normal forms. Their join-irreducible masses would give positive semidefinite matrices of pairings, contradicting the witness by quantization. For a nonzero defect $D=(A\cap(B+C))/((A\cap B)+(A\cap C))$, the two cyclically permuted copies are isomorphic by the ternary relation modulo pair relations. In the sum of $A\cap(B+C)$ and $B\cap(A+C)$ modulo all pair intersections the two images meet trivially, by modularity. This gives the required repeated factor. This is the part of Ulam's proof being used, with full S2 for the iteration. [G](ulam-finite-fibres.md) does not assume S2 but has a different target.

If the unit is simple and the functor faithful, even the rank comparison on subquotients can be dropped. A single surviving term of multiplicity $m$ forces $l(X\otimes X^\vee)\ge m^2 l(\mathbf1)$ since its nonzero coevaluation is monic. Arbitrarily large $m$ already contradict this. More generally a uniform positive lower bound on ranks of nonzero quotients of the unit works.

## 3. Why the explicit derived enlargement does not give the needed product

Theorem 9.1's integral obstruction is even simpler. In any exact additive functor to a rigid abelian target, tensor the injective integer on the image of $W$ with the dual of the image of a torsion object killed by that integer. The resulting zero monomorphism forces the tensor to vanish. Present the torsion object as a subquotient of a finite power of $W$ and apply the triangle identity. This kills the image of every bounded torsion object. The proof uses no compatibility between ranks.

The constructed category of Theorem 10.1 has a different limitation. Give each word its number of positive letters minus its number of negative letters. A strand matching from $U$ to $V$ requires equal values of this integer. Thus **the whole mapping complex** between different degrees vanishes, and this orthogonality survives shifts, cones and retracts inside each fixed degree. Original single coefficients $i(A)$ have degree one. Their $r$-fold tensor has degree $r$. For $r\ne1$ there is no nonzero comparison in either direction with a single coefficient $i(A_1\boxtimes\cdots\boxtimes A_r)$, even after cohomological shifts. In particular no nonzero multiplication on $i(W)$ itself arises in this particular envelope. The contraction algebra $i(W)\otimes i(W)^\vee$ has degree zero and avoids that calculation, but is a different object. Assigning a different scalar to each closed loop while keeping the matching rule would not repair the degree mismatch.

The target test concerns actual exact rank realisations in a rigid **abelian** category. The grading test concerns that **particular** rigid derived construction. Neither excludes other derived realisations with specified comparison data. For F0.7b keep the disjoint-support external products, and require explicit comparison maps on the images of marked objects before transferring any arithmetic tensor estimate.
