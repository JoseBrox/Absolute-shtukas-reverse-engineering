# CP104-S. Arbitrary tensors on a star, including finite places

[CP-104](../../checkpoints/CP-104-artin-periods-and-arbitrary-stars.md) · [Definition of the finite cost](intrinsic-cut-cost.md) · [Residue reconstruction](residue-reconstruction.md)

See the [CP105 audit and stronger bound](star-audit-and-entropy-saving.md) for clarifications and the entropy saving.

**Claim and provenance.** This is a proposed proof, pending specialist review. It uses the Steinberg lifting argument and permutation argument of Sayed Barez, [*Tensor semistability and asymptotic slice rank over arbitrary fields*](https://hexagonmath.org/pdf/2612.01299), 11 December 2026, Sections 2–5, in particular the proof of Lemma 2.1 and Lemma 3.1. That source is a recent preprint. Below we explain the precise lifting input and extend the permutation argument from uniform to ordered probabilities. In the complex unvalued case the support functional theorem of [Sakabe, Doğan and Walter](https://arxiv.org/abs/2601.21553) and the results they identify also give the spectral laws. The additional problem here is a **valued** optimization and the equality with the regularization of CP103-C. No OpenAI adelic comparison theorem is assumed. Section 10 gives a separate proof of its simultaneous global height bound on each fixed star.

## 1. Statement

Use a finite star with one site on each ray, edge lengths $c_i>0$, $D=\sum_i c_i$, at least two rays. For a finite extension $K/\mathbb Q_p$ with valuation $v(p)=\log p$ and $\lambda>0$, use (1) of CP103-C on arbitrary integral tensors. Thus a decomposition into ordinary summands $Z_j$ modulo $\pi^k$ costs
$$
   D\log\sum_j\exp\left(
       (\sum_i c_i\log r_i(Z_j)-\lambda v_{\min}(Z_j))/D\right),
$$
with image generator counts for the singleton flattenings. Take the minimum, the supremum in precision and the limit per tensor power as in that note. Call the result $P(T)$. In the unvalued version take an arbitrary field, field ranks and zero valuations. All logarithms are natural. Extend the valued cost to fractions by the scalar rule proved below.

**Theorem.** For arbitrary tensors on the star the following hold.

1. The value is monotone under integral pointwise maps and invariant under finite coefficient extension. Zero has value $-\infty$. The scalar value is $-\lambda v(a)$.
2. $P(T\boxtimes U)=P(T)+P(U)$, with the tensor products grouped at corresponding sites.
3. For block sum on a subset $S$ containing the nontrivial legs, $P(\bigoplus_{b,S}T_b)=W(S)\log\sum_b\exp(P(T_b)/W(S))$, where $W(S)=\sum_{i\in S}c_i$ for at least two sites, and the singleton rule is maximum. These assertions include a zero arm at a site at the hub by a limit, with the size of the cost parameter taken to be the sum of the lengths.
4. The value is given by the formula below. In particular these results hold with exactly the planar widths of every fixed Euclidean triangle. No tightness assumption occurs.

Write $h$ for Shannon entropy. For a nonzero coordinate tensor define
$$
  B(T)=\max_{\mu\text{ on nonzero entries}}
      \Big(\sum_i c_i h(\mu_i)-\lambda\sum_x\mu_x v(T_x)\Big).
$$
For an integral label lattice of a nonzero tensor, first trim to the saturated fraction-field flattening spaces in all legs. The spaces split by Smith reduction. This is a reversible integral restriction, giving a concise tensor (every flattening has full row rank). In the unvalued case trim to the ordinary images. We will prove
$$
 P(T)=\inf_g B(gT),                 \tag{1}
$$
where $g=\bigotimes g_i$ ranges over algebraic-closure bases with all entries of $g_i$ and $g_i^{-1}$ integral. For the trivial valuation use arbitrary invertible bases over the algebraic closure. The infimum does not presume compactness of the integral basis group.

## 2. A filtered balance condition over an algebraically closed field

Take an ordered basis $e_j$ in each active space. Put positive probabilities $p_{ij}$ in decreasing order within each leg, summing to one on each leg. The reference flag consists of the suffix subspaces, grouping equal probabilities. A tensor $R$ is balanced relative to these flags if in **every** basis preserving the suffix flags its support has a probability law with exactly the indicated marginals. Thus changes of coordinates are lower block triangular. An unused passive coefficient space may be present.

For a descending weighted flag $F_i$, let $\nu_F(R)$ be the minimum total weight in adapted bases (passive weight zero). This is intrinsic by the tensor filtration. Write
$$
   L_p(F_i)=\sum_j p_{ij}w_{ij},\qquad
   J_p(F_i)=\sum_j p_{ij}\exp(w_{ij})
$$
in a common splitting of $F_i$ and the reference suffix flag. The values are independent of this splitting since the dimensions of intersections determine the weighted multiplicities. Two flags split by lifting bases of their successive intersection quotients. The separation theorem for a finite convex hull gives equivalence of balance with
$$
                      \nu_F(R)\le\sum_i L_p(F_i)
                      \quad\text{for all }F .                    \tag{2}
$$
Indeed use any assigned weights in any reference-adapted bases for the reverse implication.

Here are two useful technical facts.

- In an arbitrary splitting of $F_i$, the sum of the weights induced on the quotient by the suffix after position $k$ equals the **maximum** sum of $k$ weights with independent projections there. Use the descending filtration on that quotient, or the greedy independent-column rule. The same holds for exponentials of weights. Multiplying these expressions by $p_{ik}-p_{i,k+1}$ and adding over $k$ gives $L_p,J_p$. In particular both are convex along linear interpolation in any common splitting of two trial flags. For $J_p$ the last term with coefficient $p_{i,d_i}>0$ makes the convexity strict if at least one weight differs there.
- Among flags with $\nu_F(R)\ge0$ and all weights in a given closed bounded interval containing zero, $\sum_i J_p(F_i)$ has a unique minimizer. Existence follows from finitely many support patterns in bases simultaneously adapted to each trial flag and the reference flag, and compact weight boxes. Feasibility at the midpoint of two flags follows in a common splitting of those two flags, by linearity of the support inequalities. Strictness as above gives uniqueness. Hence every symmetry preserving $R$ and the reference flags preserves this minimizer. The bounded box can always be chosen large enough to include any specified witness. No conciseness is required for this argument.

## 3. A flag determinant certificate

For rational probabilities choose an integer $d$ clearing all denominators. Write $a_{ik}=d(p_{ik}-p_{i,k+1})$ for $1\le k<d_i=\dim V_i$. Form a tensor
$$
 X= R^{\otimes d}\otimes
      \bigotimes_{i,k}
       (e_{k+1}\wedge\cdots\wedge e_{d_i})^{\otimes a_{ik}}
$$
for the diagonal action of $\prod_i SL(V_i)$ on all its slots. Balance implies semistability of $X$. For trace-zero weights the suffix wedge has weight equal to the sum on the suffix, the negative of the quotient sum in Section 2. Thus $\nu_F(X)=d(\nu_F(R)-\sum_iL_p(F_i))\le0$. Use Hilbert–Mumford and the invariant criterion over an algebraically closed field. Trivial one-dimensional factors cause no condition.

**Certificate.** For arbitrarily large $N$ running through the multiples of a fixed integer there is a nonzero evaluation on $R^{\otimes N}$, by one form on each leg and a passive form. Each active form is a product of prefix determinants on disjoint slots, together with a form on $O(1)$ exceptional slots. A prefix determinant of height $k$ uses the first $k$ rows on $k$ slots. The column heights give a Young diagram with row lengths $Np_{ij}+O(1)$. Constants can depend on the fixed tensor and probabilities.

We detail the needed invariant-theory argument to specify the extension of Barez's proof. Choose a homogeneous invariant of degree $b$ nonzero at $X$ in its full representation $W$. Apply the lifting step of Barez, Lemma 2.1, to $E=W^{\otimes b}$, $D'=E^{\mathfrak S_b}$ and $Q=E/D'$. That step only requires $W$ finite dimensional and rational for this product of special linear groups. Indeed the polynomial induces an invariant functional on $D'$ by duality with the symmetric power of $W^*$. Choose a single auxiliary module $A$ so this map tensored with $\mathrm{id}_A$ extends equivariantly to $E\otimes A\to A$. In characteristic zero take the trivial representation by complete reducibility. In positive characteristic take a product Steinberg module with highest weight $(p_{\rm char}^r-1)\rho$ sufficiently far inside the dominant chamber for every weight of $Q^*$. The tensor identity for induction and a Borel filtration by characters give a good filtration of $Q^*\otimes A$ by Kempf vanishing. Since $A$ is also a Weyl module, Weyl–induced Ext vanishing gives $\mathrm{Ext}^1(A,Q^*\otimes A)=0$, which supplies the extension by dualizing the sequence and tensoring by $A$. These are the standard representation-theoretic inputs of the cited lifting step.

Iterate the extension $m$ times with the same $A$ and evaluate a matrix coefficient pairing a vector and a covector to one. This produces a nonvanishing invariant evaluation on $X^{\otimes bm}$ with a single $A,A^*$ at the ends. Both auxiliaries are quotients of bounded tensor powers of the natural spaces, as in Barez's proof (multiply fundamental sections on the flag variety to obtain the simple Steinberg module and use self-duality). Lift the auxiliary inputs and choose pure tensors retaining nonvanishing. Keep the auxiliary vector slots variable for now. Specialize the suffix wedges and put $N=dbm$.

The resulting multilinear form on the remaining vector slots, including the bounded auxiliary slots, is invariant under the lower unitriangular matrices. The suffix wedges are fixed by them. On each leg every monomial has counts $b_j$ of letters with
$$
     b_j+bm\sum_{k<j}a_{ik}=\text{constant in }j
$$
by diagonal special-linear invariance. Hence $b_j=Np_{ij}+O(1)$ by summing counts. Tensor factors for different groups separate by expanding in bases of the other factors.

For completeness the multilinear unitriangular invariants with these counts are spanned by products of prefix minors, in every characteristic. In a nonzero form the first lexicographic word with nonzero coefficient is a ballot word. To prove this, fix all positions except two adjacent letters $j,j+1$, and index coefficients by the $b_{j+1}$-subsets carrying the second letter. The shear adding variable $j$ to variable $j+1$ with scalar parameter forces the sum over all supersets of any smaller subset to vanish, by taking a positive power of that parameter. If some prefix in the first word contains more second letters than first, prescribe the second letters of the suffix and forbid the first-letter positions of the prefix. Inclusion-exclusion uses only the vanishing sums just described since the total number prescribed or forbidden is smaller than $b_{j+1}$. Every distinct word remaining is lexicographically smaller, a contradiction. A ballot word gives a standard tableau by putting each slot in its specified row in order. The product of its column prefix determinants has that word first with coefficient one. Subtract and continue. This proves spanning without division by factorials. Choosing a nonzero summand and finally fixing the auxiliary slots spoils only boundedly many determinants. The certificate follows.

**Permutation consequence.** If the leg form is nonzero on a permutation-invariant subspace, that subspace has dimension at least $\exp(Nh(p_i)-O(\log N))$. Apply the unnormalized alternating operator on every intact determinant block. Some residual coefficient with the prefix letters in their increasing orders is nonzero, since pairing with the exceptional form gives the original nonzero value. In the resulting vector each column has distinct letters (also in characteristic two). Put the intact columns into the positions of any standard tableau of their shape, leaving the exceptional positions last. The least possible word on the intact positions is the word recording the rows of that tableau, and it occurs with a nonzero residual vector. Distinct tableaux give independent vectors. The hook formula for a bounded number of rows bounds their number below by the multinomial of the row sizes divided by a fixed polynomial in $N$, proving the claim. For two independent permutation groups the same proof alternates separately on their slots, giving the product of the bounds even when the residual vector is entangled. This adapts Barez, Lemma 3.1.

## 4. Filtered products and block sums

**Product lemma.** If $R,S$ are balanced for $p,q$, then $R\boxtimes S$ is balanced for the suffix flags ordered by decreasing $p_{ij}q_{il}$, allowing **all** mixing at ties.

Suppose (2) fails. In a common splitting with the product reference flags, shift the trial weights by constants per leg so their support sums stay nonnegative while every leg has strictly negative probability mean. Multiply by a small positive scalar so every leg has probability mean exponential $\le b<1$, by differentiation at zero. Pass to $N$ copies, adding weights in the product bases. They are adapted to the reference probabilities $p_i^{\otimes N}\otimes q_i^{\otimes N}$ since replacing a basis vector by suffix terms can only decrease the corresponding probabilities. Thus $\nu\ge0$ and the sum of the $J$ is at most $h_0 b^N$, where $h_0$ is the number of active legs.

Take the unique minimizer from Section 2 in a box including those weights. On each leg let $U_i$ be its step of weights at least zero. These spaces are invariant under the two symmetric groups separately permuting the copies of $R$ and of $S$. The two groups preserve the reference flags even at ties. The full tensor is covered by the sum of the spaces imposing $U_i$ on one leg, because each supported tuple hits some nonnegative weight.

Project leg $i$ to the coordinates of reference probability at least $\exp(-N(h(p_i)+h(q_i)+\eta))$, with $\eta>0$ small enough that $b e^\eta<1$. The image of $U_i$ has dimension at most
$$
          h_0 b^N \exp(N(h(p_i)+h(q_i)+\eta)).
$$
Indeed the projection rank is the number of nonnegative-weight pivots in this prefix, by a common splitting and the quotient formula of Section 2. Each contributes at least the threshold to $J$. The projected space remains invariant under both permutation groups.

Use Section 3 on $R$ and $S$ separately. For irrational probabilities take sufficiently close rational balanced ones **on the original flags**. Such approximations exist by intersecting the finitely many rational support polytopes from the allowed bases with the equalities in each tied block and the weak order conditions. Preserve all strict gaps by proximity. Each leg form is supported on words of the prescribed frequencies up to $O(1)$ errors, so sees only the indicated projection for all large common multiples $N$, by continuity of cross entropy at positive probabilities. Its permutation dimension lower bound uses the nearby rational entropies, whose sum can be taken strictly larger than $h(p_i)+h(q_i)+\eta+\log b$ on each leg. No perturbation of the product reference flags was made. Tensor the two nonzero evaluations. Some leg form must be nonzero on its projected $U_i$ by the cover, contradicting the dimension bound as $N$ grows. This proves the lemma.

**Block lemma.** A block sum of balanced tensors with positive branch masses $\rho_b$ summing to one is balanced for the ordered probabilities $\rho_b p_{bij}$ on every leg, provided there are at least two active legs. Nonzero scalar multiples of the individual summands are harmless. Indeed a failure would give $\nu\ge0$ and $\sum J<h_0$ exactly as above already at one copy. The unique minimizing flags split by branches. To see it, on any one leg multiply the branch spaces by separate scalars, and on another use reciprocal scalars. This fixes the tensor and respects the reference flags. Invariance under these tori implies splitting over the infinite field. The minimum weight of each branch is then nonnegative. By (2) the sum of its probability means is nonnegative, so the sum of its mean exponentials is at least $h_0$ by $\exp(x)\ge1+x$. Average with $\rho_b$ and use the simultaneous splitting by branches to contradict $\sum J<h_0$.

## 5. Optimal coordinates and reduction

Here are details on attainment for (1). In the unvalued case minimize over the finitely many realized support patterns in algebraic-closure bases. In the valued case work temporarily in an algebraically closed real-valued extension $\Omega$ admitting every real order. One explicit choice is the ring of sequences in $\overline K$ of orders bounded below along a nonprincipal ultrafilter, modulo the ideal of sequences whose orders tend to $+\infty$ along it. A nonzero class has a bounded order on an ultrafilter-large set and is invertible there. Taking the ultralimit of the orders gives its valuation. Every real order occurs by approximation. The field is algebraically closed since for a monic polynomial the coefficients have a common lower bound and all roots in the coordinate fields have uniformly bounded-below orders by the dominant leading term test. Its residue field is algebraically closed as well, by lifting monic polynomials. Use elements $t^s$ of prescribed orders multiplicatively, choosing lifts on a rational basis of the reals and compatible roots in this algebraically closed field.

The right side of (1) is finite. Integral reversible changes preserve the minimum entry order. Choose a sequence of integral reversible changes approaching the infimum. Their matrices and inverses give integral, mutually inverse changes over $\Omega$. The maximum defining $B$ converges along the ultrafilter to the value in these coordinates. For the upper limit take a cluster distribution of optimizers, noting that mass on entries tending to zero must vanish by bounded entropy and bounded-below orders, and dropping their nonpositive contributions gives the upper estimate. The reverse bound uses a maximizing distribution on surviving entries.

Conversely, an integral reversible change in $\Omega$ can be matched over $\overline K$ to arbitrarily small error in the finite entry valuations, with the same zero entries. Indeed $\overline K\subset\Omega$ is an embedding of nontrivially valued algebraically closed fields. Apply Robinson quantifier elimination for ACVF in the divisibility language ([Marker, Theorem 4.4 and Proposition 4.5](https://homepages.math.uic.edu/~marker/valued_fields.pdf#page=37)) to existence of matrices and inverses integral in both directions, the zero equations and strict valuation bounds between elements of $\overline K$ bracketing each finite order. Such bounds exist by density of rational multiples of $\log p$. The objective changes at most $\lambda$ times the maximum order error. Thus the minimum over such changes in $\Omega$ is exactly (1). For fractional powers and products use the same extension. In the trivially valued case the next argument uses real flags, with no scaling elements required.

In minimizing coordinates choose an optimizing distribution with marginals $p_i$. All coordinates have positive mass since the tensor is concise and missing a coordinate would give an infinite right entropy derivative upon mixing in a supporting entry. Reorder by decreasing probability. Set
$$
 s_{ij}=(c_i/\lambda)\log p_{ij},\qquad m=-B(T_{\rm opt})/\lambda.
$$
First variation gives $v((T_{\rm opt})_x)+\sum_i s_{i,x_i}\ge m$, with equality on the optimizing law. Multiply the coordinates by $t^{s_{ij}}$, divide the tensor by $t^m$ and reduce. Call the result $R$. In trivial valuation retain precisely the equalities, with their original coefficients.

**The initial tensor is balanced for the ordered probabilities.** Every invertible lower block triangular change $L$ on the residue letters lifts in the scaled coordinates to a lower block triangular matrix with unit diagonal blocks (invertible modulo the maximal ideal). Conjugating back gives entries of extra order $s_{\rm column}-s_{\rm row}\ge0$ wherever the lift is nonzero and the same for its inverse. Therefore it is an admissible change. For the trivial valuation use only the diagonal blocks in lifting changes to the full tensor. After proving balance for these blocks, a lower block triangular change on $R$ preserves the total-$m$ component up to those diagonal blocks, since every strict off-block contribution lowers the total score. Hence the required law still exists on that component.

In the nontrivially valued case the new weighted orders are still $\ge m$ and their equalities are exactly the support of $LR$. In the trivial case perform the next minimization argument only with the block diagonal part $L_0$, so that the equality support is that of $L_0R$. Its entries persist in the score-$m$ component of $LR$, which can also have entries of strictly smaller score. For any trial distribution of marginals $r_i$ the new objective is at most
$$
              -\lambda m-\sum_i c_i\,\mathrm{KL}(r_i\Vert p_i).
$$
Minimality forces equality for some distribution, so its marginals are $p_i$ and its support lies in the equality set. This proves the assertion.

## 6. Equality with the actual cut cost

**Lower bound from any certificate.** Suppose a nonzero tensor, after integral reversible changes in $\Omega$, has the displayed weighted lower bound $m$, with balanced initial tensor for positive $p$ and $s_{ij}=c_i\log(p_{ij})/\lambda$. The same notation applies over the algebraic closure for trivial valuation. Then the regularized cut cost is at least $-\lambda m$.

First consider the valued case and base-integral input. For each leg restrict the scaled $n$-fold tensor to the word coordinates where
$$
          |-\log p_i^{\otimes n}(u)-n h(p_i)|\le n\delta .
$$
Each discarded probability tends to zero by the weak law of large numbers. After division by $t^{nm}$ the residue of the full scaled tensor is $R^{\boxtimes n}$, balanced for the product probabilities by Section 4. We claim that no decomposition at sufficiently high precision can have cost at most $n(-\lambda m-\eta)$ for any fixed $\eta>0$ and all sufficiently large $n$. Choose $0<\delta<\eta/(3D)$.

Lift the congruence termwise over the base DVR. On the retained coordinates a term of minimum valuation $a$ with
$$
         \lambda a> n(\lambda m+\sum_i c_i h(p_i)+D\delta)
$$
vanishes after scaling and reduction. The original congruence error vanishes as well on choosing the precision above this threshold in valuation units. For each remaining term of cost exponent $A=\sum_i c_i\log r_i-\lambda a$ choose a leg minimizing $r_i\exp(-nh(p_i))$. Then
$$
      \min_i r_i\exp(-nh(p_i))\le
           \exp((A+n\lambda m)/D+n\delta).
$$
Use a Smith lift on that leg, of field rank at most $r_i$, still of minimum order $a$. Other cuts need no simultaneous lifting. By the cost assumption the sum of the left sides is at most $\exp(-n\eta/D+n\delta)$.

After all changes, projection, scaling and division, annihilate the assigned leg spans **over the field** in the dual of the retained coordinates. The integral part of each annihilator reduces with codimension at most the sum of the assigned ranks. This follows by diagonalizing the finite matrix over the valuation ring, clearing denominators and pivoting at an entry of least valuation. The reduced tensor therefore lies in a sum of single-leg subspaces consisting of the omitted coordinate directions plus the residual annihilator complements (annihilators of the reduced dual tests). Indeed tensor products of the lifted tests kill the low-order terms exactly, even if they have denominators. They kill the other terms after reduction. Take bases adapted simultaneously to each resulting bad space and to the reference suffix flags. The total probability of the bad basis letters is bounded by the omitted probabilities plus
$$
         \sum_i e^{-nh(p_i)+n\delta}\sum_{j\text{ assigned to }i}r_{ij}
                    \le e^{-n\eta/D+2n\delta}.
$$
Here the retained and omitted spaces are coordinate spaces and the new constraints are inside the retained ones. Thus the bound tends to zero. This contradicts balance since every supported entry must use some bad letter. This proves the claimed lower bound at finite precision and hence in the limit.

In trivial valuation, after changing basis, project to the same typical words. The full tensor has weights $\ge nm$. Realize scaling formally over a field with real-order monomials, for example the fraction field of the group algebra on the finitely generated subgroup of $\mathbb R$ needed for these weights, with minimum-exponent valuation. Its residue is the algebraically closed coefficient field. Reduction recovers $R^{\boxtimes n}$. The same argument applies with $a=0$ and no congruence error.

**Upper bound and descent.** For any fixed integral reversible changes in (1), defined over a finite extension $E$, split the transformed $n$-th power by joint types. Each term has flattening ranks at most $\exp(nh(\mu_i))$ and valuation at least $n\mathbb E_\mu v$. There are polynomially many types. Undo the changes integrally. Now project entries to the ground ring by an $\mathcal O_K$-linear retraction $\mathcal O_E\to\mathcal O_K$, extended linearly to fields. Such a retraction exists since $1$ is primitive. It loses less than one ground uniformizer in the valuation bound, by factoring out the largest ground uniformizer power available. Field ranks increase by at most $[E:K]$ as a multiplicative factor, by expanding a rank factorization in a fixed ground basis on one side. Each projected integral term has generator counts at every precision bounded by those field ranks. The projected sum is the original tensor. The logarithmic penalties for extension and valuation rounding are bounded independently of $n$. After division by $n$ and passage to the limit this gives the upper bound $B(gT)$. The trivial case uses any field-linear retraction. Take the infimum. This completes the proof of (1). The order of limits matters. The extension for a chosen approximation is fixed before $n$ grows.

## 7. Spectral laws and boundary cases

The lower proof applies to **any** balanced certificate, and (1) gives the upper bound in the certificate's coordinates by Section 5. For a product of two optimal certificates add the scores and the minima $m$. The initial tensor is the grouped product and the probabilities multiply. Section 4 proves the necessary balance, including all new ties. For block sum on the full star use positive branch masses
$$
     \rho_b=\frac{\exp(P_b/D)}{\sum_a\exp(P_a/D)}
$$
on nonzero branches. In branch $b$ add $(c_i/\lambda)\log\rho_b$ to each score at $i$. The minimum becomes $m_b+(D/\lambda)\log\rho_b$ in every branch, independent of $b$. Reduction therefore gives the block sum of the initial tensors. The block lemma and the upper and lower bounds give exactly the claimed soft maximum. Zero summands can be projected away and reinserted. Products and full block sums of concise nonzero tensors are concise by the corresponding flattening identity. Trimming summands commutes with the displayed constructions up to reversible restrictions.

A trivial one-dimensional leg contributes neither rank cost nor entropy. Although removing it can change $D$ in the cost for ordinary decompositions, formula (1) is unchanged. For subsets of at least two active sites apply the proof on that smaller star. On a single occupied site the cost is minus $\lambda$ times the minimum order by a primitive coordinate projection, with block rule maximum. The scalar and base-extension laws follow directly from (1), and monotonicity follows from CP103-C. In particular clearing a scalar denominator is consistent. Concise spaces and the lattice intersections used for trimming commute with finite DVR extension by an adapted basis.

For a zero arm take positive lengths tending to the specified lengths. For fixed tensor the formula (1) is Lipschitz in $c_i$ with constants $\log\dim V_i$. For the regularized cost with at least one positive length, increasing zero arms by $\epsilon$ increases each summand score by at most $n\epsilon\sum_i\log\dim V_i$. The increase of the outer soft parameter needs separate justification. For a fixed $n$, at fixed precision the minimum is over finitely many decompositions. To commute with the precision supremum, observe that for any real lengths with $D>0$ the lower proof of Section 6 can instead use a **positive** perturbed certificate. Given a low-cost decomposition for the unperturbed lengths, in the deficient-leg estimate use only the positive legs and their original weights. The typical valuation threshold for the perturbed certificate differs from that calculated with the original weights by at most $n\epsilon\sum_i(\log\dim V_i+\delta)$, regardless of the optimizer. Thus for any proposed fixed normalized gap, take $\epsilon$ small before choosing $\delta$ and $n$. The exponential deficit and union bound on the positive legs still give the contradiction. The upper type proof works directly at zero weights. For all lengths zero use only minimum order. This handles collinear triples as well.

## 8. Scope

For every nonzero integral tensor, $P\le H$ where $H$ uses trivial valuation. Indeed choose a field basis minimizing geometric support entropy and split its optimizing weight flags by a unimodular basis over the valuation ring (intersect the flag with the free lattice). The support in that adapted basis still has score sums at least the geometric minimum, by the tensor filtration. This gives geometric entropy at most $H$ by the relative entropy bound, and the integral coefficients can only decrease the valued objective. Over number fields the finitely many support-pattern existence conditions are constructible, so geometric minima are the same in all algebraically closed extensions of characteristic zero. The same field-independence argument in the valued case uses the common algebraic closure for finite local extensions. Scaling all lengths and the coefficient valuation by the same positive factor scales the objective. For strictly positive scale, continuity follows also by (1) and bounded near-optimal expected valuations on compact scale intervals.

This proves the stated product and block rules for all three-site tensors and for any number of sites with star geometry. It does not construct an all-planar functional from the same cost. A separate issue is the simultaneous *sum* of losses at finite places. Individual domination and the spectral laws alone do not prove the sharp adelic budget. See the continuation below.

## 9. A determinant formula, arbitrary valued extensions and a global bound

In fact one can work directly with any real nonarchimedean valuation, writing $\nu=\lambda v$ for the whole additive cost. On a field $K$ take (1) over its algebraic closure using integral reversible bases. In the compactness argument for nontrivial valuation, the divisible hull of the nonzero value group is dense in $\mathbb R$. Thus the same proof attains a balanced initial certificate over the enlarged field. Trivial valuation uses real weight flags as above. Write $\Pi$ for the resulting value.

Consider any product $L$ of coordinate minor determinants in $N$ slots on each leg. Within a leg partition the slots into columns, possibly of unequal heights, each determinant using any ordered subset of distinct rows of the corresponding size. The normalized shape $q_{ij}$ is the fraction of all slots given by the number of columns reaching row $j$, namely $\#\{\text{columns of height at least }j\}/N$. Put $E_c(q)=\sum_i c_i h(q_i)$. Then
$$
          \Pi(T)=\sup_{N,L}
          \left(E_c(q)-\frac1N\nu\big(L(T^{\otimes N})\big)\right).
                                                               \tag{3}
$$
In this formula $L$ is the product over **all** legs and returns one scalar. A zero value contributes $-\infty$.

For the upper bound change to arbitrary integral reversible coordinates and expand the row minors of the inverse by Cauchy–Binet. In any surviving term the frequency vector $r_i$ on a leg is majorized by $q_i$, since any set of $k$ letters occurs at most $\sum_{\rm columns}\min(k,\text{height})$ times. Thus $h(r_i)\ge h(q_i)$ by concavity and majorization. A term of least valuation has mean entry cost at most $\nu(L(T^{\otimes N}))/N$, since the transition minors are integral. Its empirical law gives the required bound on $B$ in every basis.

For the reverse use Section 3 on the balanced initial tensor at the optimum, now with scores $s_{ij}=c_i\log p_{ij}$ for $\nu$. Approximate positive $p$ within the same reference flags by rational balanced $p'$ as in Section 4. In the bounded exceptional slots choose individual coordinate evaluations retaining nonvanishing, expanding their joint form in the coordinate basis. The resulting product of prefix and singleton minors has shape $p'+O(1/N)$ and uses each coordinate $Np'_{ij}+O(1)$ times in **every** term of its expansion. On the scaled and normalized tensor this evaluation is a unit. Undoing the diagonal scaling gives order
$$
        Nm-N\sum_{ij}p'_{ij}s_{ij}+O(1).
$$
For trivial valuation use formal scaling as in Section 6. Undo the integral reversible changes using Cauchy–Binet, now expanding the witness in original coordinates. At least one coordinate contraction of the same shape has order at most the displayed amount. With $N$ growing through the allowed multiples and then $p'\to p$ this yields $E_c(p)-m+\sum p_{ij}s_{ij}=-m$. The same argument applies to **any** balanced certificate, since its weights give the opposite bound on $B$ directly. Trimming to concise legs is harmless for (3) by the same expansion for rectangular maps.

Formula (3) has useful consequences. Extension of valued fields does not change it. Restriction monotonicity follows by the Cauchy–Binet expansion for rectangular integral maps. The certificate proofs of Section 7 give product and block laws over these general fields too, with (3) supplying the certificate lower bound. If a smaller coefficient field has trivial valuation, the same coordinate formula proves compatibility even when the larger valuation is nontrivial. The formula is continuous in the arm lengths with Lipschitz bounds as above. Scaling all costs and lengths scales its value.

**A simultaneous upper bound with an explicit correction.** On number field entries let $H$ use trivial valuation. For any shape put
$$
       B_{\rm arch}(q)=\tfrac12\sum_{i,j} q_{ij}\log j.
$$
This is $\log\|L\|_2/N$ since a height-$k$ determinant has $k!$ signed unit coefficients, and $\log(k!)=\sum_{j\le k}\log j$. Choose a sequence of nonzero witnesses approaching $H$ and with shapes converging to $p^*$. For an integral nonzero tensor, for every $\lambda>0$,
$$
  0\le \sum_{v\ {\rm finite}} n_v(H-P_{v,\lambda})
        \le \lambda\big(h_\infty(T)+B_{\rm arch}(p^*)\big).          \tag{4}
$$
Indeed use (3) at any fixed finite list of places with the very same witnesses, apply the product formula to the nonzero scalar, and bound its archimedean absolute value by the displayed norm times $\|\sigma T\|_{\rm F}^N$. Take the witness limit **before** the supremum over finite lists. Terms outside the list in the valuation sum of the scalar are nonnegative. This proves summability without assuming a common finite set of good primes. It also recovers individual domination immediately from (3).

A small improvement is available. For any chosen leg $i$, expand $T$ in an orthonormal basis there. For each column alternating the resulting slices has squared norm at most $k!\prod_{j\in J}\|T_j\|^2$ by the Gram determinant and Hadamard. Across disjoint columns multiply. For prefix minors on this leg one can then subtract $h(q_i)/2$ from the correction by optimizing the slice masses. More generally the actual row frequencies $r_i$ have entropy at least $h(q_i)$ and the same argument applies. Thus in (4) and in the Newton estimate one may replace $B_{\rm arch}$ by
$$
             B_*(q)=B_{\rm arch}(q)-\tfrac12\max_i h(q_i).
$$
Indeed $\sum_j r_{ij}\log\|T_j\|\le\log\|T\|_{\rm F}-h(r_i)/2$. The remaining legs are bounded by Cauchy–Schwarz. This proves the sharp uncorrected budget whenever $B_*(p^*)\le0$. For a general shape the correction can be positive. The sharper joint-entropy result on tight tensors in CP103-T is retained.


## 10. CP104-H. Removing the entire archimedean correction

Here is a proposed proof of the **uncorrected simultaneous inequality on every star**, including arbitrary tensors on any fixed three sites. It supersedes the correction in Section 9. The point is to choose a small **nonzero** integral witness. Averaging the squared size over all permutations without counting nonzero evaluations would leave a gap.

Fix the number of slots $N$. A shape has column heights $b_j$ in $[1,d]$, row lengths $\ell_i=\#\{j:b_j\ge i\}$, and $m$ columns. On one leg use the abbreviations
$$
      K=\prod_j b_j!,\qquad R=\prod_i\ell_i!,\qquad
      \alpha=RK/N!,\qquad q_i=\ell_i/N .
$$
Each column has its own fixed coordinate minor. The row sets may differ, with no nesting requirement. Permute the $N$ slots uniformly. All counting below is in characteristic zero.

**Lemma 1 (number of witnesses).** Evaluate the product of column minors on a fixed tensor in these slots, obtaining a scalar function on permutations. Suppose one evaluation is nonzero and every evaluation for a shape obtained by transferring one box from a column of height $a$ to another of height $b\ge a$ vanishes, with arbitrary coordinate minors and arbitrary slots. A column of height zero is removed, and height above $d$ is automatically zero. Then the probability of nonzero evaluation is at least $\alpha$.

**Proof.** Ignore the order inside columns when counting nonzeros, retaining the column labels. We claim at least $R$ good assignments of sets of slots. Choose a smallest column $A$ of size $a$. Starting at any good assignment, its first set can take at least $m^a$ different values in good assignments. This suffices by induction, because fixing one good first set and its contraction leaves the transfer hypothesis on the remaining columns, and removing this column divides $R$ by $m^a$. The empty diagram is immediate.

Here is the interchange argument. Fix any number of already marked slots in $A$, leaving $u$ unmarked. Fix another column $B$ of size $b\ge a$, and keep all other columns fixed. Among the $u+b$ movable slots, let $f(I)$ be the evaluation if the $u$-set $I$ is put in $A$, multiplied by the signature of the whole assignment relative to a fixed ordering. This is well defined since each column is alternating. For every $(u-1)$-set $J$,
$$
                    \sum_{I\supset J,\ |I|=u} f(I)=0 .
$$
Indeed this is alternation on the $b+1$ remaining slots, up to a common nonzero factor. Expand the minor at $A$ along its single variable slot. Each resulting alternation is a $(b+1)$-minor times an $(a-1)$-minor, so the transfer hypothesis applies. Summing these equations gives the same vanishing for every smaller $J$, dividing by positive integers. If $I_0$ is the current good $u$-set, inclusion–exclusion gives
$$
          \sum_{I\cap I_0=\varnothing} f(I)=(-1)^u f(I_0)\ne0.
$$
Thus **all** unmarked slots can be replaced simultaneously from $B$ while keeping the marked slots and retaining nonvanishing. For $u=0$ no change is required.

Prescribe a composition $t_1+\cdots+t_m=a$ with zero parts allowed, indexed by the original columns, starting at $A$. Mark any $t_1$ of its slots. Visit each other original column in turn, replace every still unmarked slot from it by the interchange argument, and choose $t_j$ of those new slots to mark. The unvisited columns have stayed untouched. Each path gives a final good set, and two paths differing at a marking give different sets since in the final set the intersection with each original column is exactly its marked subset. Fix one possible successful interchange at each node, so the number of sets for this composition is at least $a!/\prod t_j!$. Summing gives $m^a$. There are $N!/K$ assignments in all. This proves the lemma. The lower bound is attained by testing prefix determinants on a single word of content $\ell$, since each column must receive exactly its prefix letters. ∎

**Lemma 2 (mean square).** Write $L_\pi$ for the permuted form, $D_d(N)=(N+d)^{d(d-1)/2}$. For any complex tensor $Y$ on these slots,
$$
           \mathbb E_\pi |L_\pi(Y)|^2
                      \le D_d(N)\,\alpha\,\|Y\|_2^2 .               \tag{5}
$$
This does **not** require the vanishing assumption.

**Proof.** The positive operator $\mathbb E_\pi L_\pi^* L_\pi$ has trace $K$ and commutes with permutations. Every eigenspace with nonzero eigenvalue is invariant and contains an irreducible subspace $U$ on which the original form is nonzero (use invariance to undo a permutation). We detail the standard dimension argument to avoid assumptions on a choice of row sets.

Among the nonzero equivariant maps from $U$ to spaces of words with fixed letter counts, take one with lexicographically largest decreasing counts $\mu$, allowing up to $d$ letters. At least one exists by projecting onto a word content in the ambient space and relabeling. It embeds $U$ by irreducibility. All positive-degree shear coefficients sending letter $j+1$ to $j$ vanish on its image because they map equivariantly to lexicographically larger sorted counts. Thus the image is **contained in** the space of multilinear unitriangular invariants described in Section 3, identifying word coordinates with coefficients of forms. In particular a nonzero image vector has nonzero Hermitian pairing with some product of prefix determinants of shape $\mu$, since those products span that invariant space and have real coefficients. By the permutation consequence in Section 3, $\dim U$ is at least the number of standard tableaux of shape $\mu$.

The operator alternating in the original columns does not vanish on $U$ since applying it multiplies the given form by $K$. It must therefore be nonzero on the words of content $\mu$. Some word has distinct letters within each column, forcing $\sum_{i\le j}\mu_i\le\sum_{i\le j}\ell_i$ for all $j$. Hence $\prod\mu_i!\le R$ by discrete convexity. The [hook formula](https://www.cip.ifi.lmu.de/~grinberg/t/24s/sga.pdf#page=269), Theorem 5.2.8, gives
$$
    \dim U\ \ge\ \frac{N!}{\prod_{i=1}^d(\mu_i+d-i)!}
             \ \ge\ \frac{N!}{D_d(N)R}
$$
by bounding each hook by its row remainder including the cell plus $d-i$. Dividing the trace bound by this dimension proves (5). ∎

**Simultaneous selection.** On several legs permute independently. Fix a tensor $X$ over a number field in the $N$ grouped slots. Among scalar coordinate contractions nonzero on $X$ take shapes maximizing $E_c$ and, secondarily, the unweighted sum of entropies. Retain the assigned row sets of one witness. A transfer as above removes one unit from row $a$ and adds one to row $b+1$, whose old length is at least two smaller (both columns reach $a$, neither reaches $b+1$). Thus entropy increases strictly. Every transferred evaluation vanishes, even after arbitrary permutations on other legs. Starting with one nonzero choice, apply Lemma 1 one leg at a time, keeping unprocessed permutations at their initial choices. The probability of a nonzero witness is at least $\prod_i\alpha_i$. The event is identical at all embeddings since the contractions are integral.

For any polynomial number of complex tensors $Y_l$ of that format, even at different embeddings, there is **one** choice of permutations nonzero on $X$ with
$$
               |L(Y_l)|\le \operatorname{poly}(N)\|Y_l\|_2
                     \quad\text{for all }l.                      \tag{6}
$$
Indeed the mean square operator is the tensor product of the one-leg operators. Sum (5) for the normalized nonzero test vectors and condition on the nonzero event. The factors $\prod\alpha_i$ cancel. One can use the square root of the number of tests times $\prod_i D_{d_i}(N)^{1/2}$ in (6). No lower bound on any single nonzero complex value is needed.

**Height theorem.** For every nonzero integral tensor on a fixed star and every $\lambda>0$ the deterministic values (3) satisfy
$$
     0\le \sum_{v\ {\rm finite}} n_v(H-P_{v,\lambda})
                    \le \lambda h_\infty(T) .                     \tag{7}
$$
Take $X=T^{\otimes N}$ and the tests $Y_l=(\sigma T)^{\otimes N}$ at infinity. Choose $N$ with maximal nonzero entropies approaching $H$ using (3). Repeat witnesses if necessary to let $N$ tend to infinity. Selection gives a nonzero algebraic integer with log absolute value at each embedding at most $N\log\|\sigma T\|_{\rm F}+O(\log(N+1))$. Apply the product-formula proof of (4). In particular the uncorrected budget is simultaneous, with the same functional at each place for every tensor. For the individual tensor and scale the permutations may depend on the input. No support choices are made prime by prime. Together with Sections 1–9 this gives the spectral laws and height estimate of the cited OpenAI comparison on a **fixed star**. There is no assertion of extension to a common law on all planar configurations.

The counting and averaging arguments can be audited independently of the local theorem. Conditional only on the determinant formula (3), they suffice for (7) and the archimedean part of [CP104-N](newton-jets-and-vanishing.md). Independent review of both inputs remains important.

**Place law on the fixed configuration.** For the Borel formulation choose a reference extension of each $p$ to $\overline{\mathbb Q}$ and push normalized Haar measure of the absolute Galois group through its orbit on extensions. On finite Galois subfields the fibers are cosets of the decomposition subgroup, so masses are the local degrees divided by the total degree. Projection in a tower gives the same formula on each nonnormal field. Attach to each place its deterministic functional (3) at scale one. Evaluation on a fixed tensor and placement depends only on the place restricted to a number field of definition, by (3), hence is locally constant. The graph map into the pointwise topology is continuous, so its compact image contains the support. Scaling simultaneously gives all positive scales. This realizes the simultaneous law on a fixed star and all its subsets. For a singleton occupied site there is just the minimum order, and the same law results. It does not impose agreement between different stars on overlapping triples except when their induced lengths agree.

**Proof audit priorities.** Verify the single-auxiliary extension and modular prefix argument first. Next check the independent group actions at ties, the lift of scaled basis changes, and use of saturated annihilators in Section 6. The counting assertion in Section 10 uses the vanishing of every one-box transfer for the chosen coefficient tensor. The second-moment assertion does not. Replacing maximality of the shape by mere near-optimality before the transfer argument would invalidate that justification. The [finite checks](../../computations/CP-104/check.py) cover small instances only.
