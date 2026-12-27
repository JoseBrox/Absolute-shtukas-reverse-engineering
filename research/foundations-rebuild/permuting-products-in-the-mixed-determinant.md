# Permuting products in the mixed determinant

**AP-007.24t.** Paper proof. We reduce the unrestricted comparison on the original marks to an upper bound for a family of three-site tensors. The coefficients in the new test are specified by **one vector and the multiplication table of a symmetric group**. The vector can always be taken to be a pure tensor. At the third site the product of two group elements and the transformed vector are kept together.

**Status after [AP-007.29s](the-exact-cost-of-a-permutation-marker.md).** The proposed geometric upper bound (3), including its averaged form with both error allowances, is false on the symmetric-group reduction below. The reduction and its already-proved comparison statements remain useful; this does not refute the arithmetic determinant inequality.

## 1. Statement

Use the notation of [24d §1](paying-for-the-information-at-each-end.md#1-conditional-entropy-criterion). Thus $B$ has $m$ rows and full row rank, $a$ is a mean of column basis indicators, $\rho_i=a_i/m$, $I=H_{\rm Sh}(\rho)$, $R=\log m$, $D=I-R\ge0$. Use signed readings, arbitrary recodings, the common price laws and any finite prime set containing the denominator primes. In the notation there the excess per row is
$$
 e=\frac1m\left[
       2\sum_p\log p\,\mathbf E\big(\phi_p^\star(a)-J^\star(a)\big)
         -\inf_{z_i>0}
           \left(\log\det(B\operatorname{diag}(z)B^t)
                                 -\sum_i a_i\log z_i\right)\right].
$$
The local conjugate uses the individual sample. Take a common copying body of half perimeter one, the chord $q$ from its lowest leftmost contact to its lowest rightmost contact, $\ell=|q|$, and $s$ the lower boundary length between them. The hub direction is the vertical unit vector $\nu$. Take $\ell>0$, since the other case is already sharp by [22i](a-bound-independent-of-the-number-of-columns.md). Write $H$ for geometric price and use the sites
$$
               x=-q/2,\qquad y=q/2,\qquad z=t\nu,\qquad t>0 .
$$
For a finite group $G$ acting by linear maps $\pi$ on a vector space and a nonzero vector $v$, form
$$
 \Theta(G,v)=\sum_{u,g\in G}
        e_u^x\otimes e_g^y\otimes
              \big(e_{gu}\otimes\pi(g)v\big)^z,\qquad
 P=\log|G|,\qquad d_v=\log\dim\operatorname{span}\{\pi(g)v:g\in G\}.
                                                                    \tag{1}
$$
In the theorem use $G=S_k$ acting by place permutations on $k$ factors. For each integer $r\ge1$ put
$$
 k=\lceil\exp(rI)\rceil,\quad b=rk,\quad
 w_j=B_{i_{j1}}\otimes\cdots\otimes B_{i_{jr}},\quad
 v=w_1\otimes\cdots\otimes w_k ,
$$
where the $k$ blocks of $r$ column indices are sampled independently with all $b$ indices of law $\rho$. Write $\mathbf E_\rho$ for this expectation. In particular $d_v\le bR$.

**Theorem.** For rational relative interior profiles and every $t>0$,
$$
  \boxed{\quad e\ \le\
    \liminf_{r\to\infty}
       \frac{\mathbf E_\rho H(\Theta(S_k,v))-t(P+bR)}{b}
                      -\frac{s}{2}(I-R).\quad}                      \tag{2}
$$
No coefficient in this probability calculation stands for a randomization of the original readings. The expectation is a bound obtained from exact type counts in an auxiliary power.

In particular it suffices to prove, with $W=(\ell+|z-x|+|z-y|)/2$,
$$
             H(\Theta(G,v))\ \le\
                  (P-d_v) W+d_v\big(|z-x|+|z-y|\big) .              \tag{3}
$$
Only the indicated symmetric groups and pure tensors are needed, and an error $o(b)$ in expectation at each fixed $t$ is harmless. One may even allow an additional $b\,o_{t\to\infty}(1)$ after taking the first limit. Indeed $P/b\to I$, the coefficient of $d_v$ on the right is nonnegative, and
$$
        W=t+\ell/2+o(1),\qquad |z-x|+|z-y|=2t+o(1).
$$
Hence (3) would give $e\le-(s-\ell)D/2$, and the nonpositive bound extends to all profiles by [24d §2](paying-for-the-information-at-each-end.md#2-two-descriptions-of-a-column). We prove (3) with equality for independent orbit directions in §6. The general upper bound is open.

## 2. A product identity at prescribed counts

Take a tensor with an exposed input label in a finite alphabet and fix rational frequencies $\rho$ of the label. Take $b$ separate copies at the same sites. In the $N$th power project to **joint** frequencies $\rho^{\otimes b}$ on the tuples of labels, with $N$ through multiples clearing all denominators. For any one price, the limiting price per slot equals $b$ times the single-copy limit at $\rho$. The claim also holds with different factors and different prescribed frequencies if the joint frequencies are their product.

Here is a direct proof. First impose only the separate counts. This gives a product. In each factor the projection is readable in one place. For the reverse comparison we require that these places coincide. The joint restriction gives one inequality. For the other, act by independent permutations of the $N$ slots in each factor, at all sites. The fraction of permutations taking any fixed list of allowed sequences to the prescribed joint counts is
$$
          \frac{\binom{N}{N\rho^{\otimes b}}}
                         {\binom{N}{N\rho}^{\,b}}\ge (N+1)^{-C_b}
$$
by the multinomial bounds and entropy additivity. Thus a polynomial number of permutation tuples suffice to cover all lists. Indeed there are at most exponentially many lists, so independent sampling and the union bound suffice. Assign a list to its first successful tuple. The term with just those lists is obtained by a coordinate projection at the common site on the permuted joint test. In the exact sum of these terms every list occurs once. The price penalty in the sum bound divided by $N$ tends to zero at fixed sites. This proves the assertion, including at a nontrivial scalar price. Additive centerings are unchanged. The ordinary count limits exist by concatenation as in [22h (6)](conditional-entropy-and-a-single-word-class.md#4-a-single-transitive-coefficient-test-at-fixed-means).

Apply this first at a fixed word length and height to $b$ unrestricted copies of the original separated test, after strict raises, in the horizontal presentation. The coefficient matrix is $B^{\otimes b}$. The profile $m^b\rho^{\otimes b}$ is feasible, since products of independent column bases give bases. At the high hub the centered limit with these counts is exactly $b$ times that for $B$, including on every sample.

Now use a **single joint word class** on each side, on the alphabet of $b$-tuples of letters, common to all the columns. For the group $S_k$ permuting the $k$ blocks choose counts invariant under that group and tending in frequency to uniform. For instance take the integer part of the uniform count for each letter and put the remainder on one constant tuple. For large word length every letter occurs. Apply also the steep lift of [22g §3](raising-the-endpoints-of-arbitrary-word-frames.md#3-two-steep-rays), with maximum height $\epsilon>0$. These changes have vanishing cost after the word limit and then $\epsilon\downarrow0$, for each fixed $b$. Indeed [22g (4)](raising-the-endpoints-of-arbitrary-word-frames.md#2-a-vertical-change-of-presentation-in-any-rank) and [22h §3](conditional-entropy-and-a-single-word-class.md#3-any-asymptotically-uniform-class) compare the high-hub prices uniformly in all tuple shifts. Take infima in those shifts for the prescribed counts, commuting with the infimum in height by 22h §4. This comparison at fixed word length avoids any need for an interior condition in the larger polytope. The passage through the final limits uses just the original relative interior profile on $B$, by the product identity before the changes and 22h §4. All widths, dimensions and constants in this passage may depend on $b$.

The same counting argument, with the full single-copy test on each factor, gives more generally
$$
    \big(V_{B^{\otimes b}}\big)^\star(m^b\rho^{\otimes b})
                       = b\,m^{b-1} (V_B)^\star(a)                 \tag{4}
$$
for the original volumes, geometric or individual, with the copies on disjoint words. For the lower bound test additive shifts, using the product law of the original volumes. For the upper bound first take $a$ in the relative interior. Each fixed tuple shift in the limiting conjugate is bounded by the limit of the finite conjugates computed above. This uses joint limiting samples, equivalently passage in law on finite lists together with the original conjugate. Use a countable dense list of shifts and then continuity in the shifts. For boundary $a$ approach along a segment from the relative interior, using lower semicontinuity on the left and convergence along this segment on the right. Thus the product profile has the asserted value even when there are more optimizing shifts on the left. The finite count proof of (2) only needs the statements preceding (4).

## 3. Where the order is recorded

For this section and the next take any $r,k\ge1$ and put $b=rk$. Write a single tuple of columns as $i=(i_1,\ldots,i_k)$ with each $i_j$ a word of length $r$. Write $V_i$ for its product column, $\Omega(i)$ for its unordered multiset of blocks, and $\bar i$ for a fixed representative of this multiset. Fix $g_i\in G=S_k$ with $g_i\bar i=i$. Then
$$
                   V_i=\pi(g_i)V_{\bar i}.
$$
At the common input site keep the full tuple $i$ and use a separate right name $\Omega(i)$. At right endpoints put the digits in the order of $\bar i$, and on the right at the input site write the full word $w$ in that order as $g_i^{-1}w$. All left data keep their original order with name $i$. The full right word at the hub remains $w$.

These changes use permutations controlled by $i$ in the cloud. After the reordering, the right endpoints can omit $i$ given $\Omega(i)$. Supplying $i$ again at all cloud sites from the input costs $O_b(\epsilon+n^{-1/2})$ per slot by a synchronized label, with $n$ the word length. Thus we can switch back and forth also at the primes. In particular these changes have no effect on the count limits in §2. There is still just one occurrence of the coefficient on each assignment.

There are two different permutation operations on the right word class.

* Permutations of its $n$ letter positions are transitive on the class. They act by the ordinary position permutations on every digit string, and commute with every $g_i$. Thus they still act consistently at the hub, where $i$ is absent. They can be used independently in each slot of the further power.
* The block action of $G$ is free on this class. For each nonidentity permutation of blocks some letter tuple changes, and that tuple occurs. Here one may pad the original right alphabet with one unused bit if necessary. Its wire cost cancels in the normalization. Choosing representatives identifies the right class with $G\times E$, with the action by left multiplication on the first coordinate alone.

For evaluating a displacement we may therefore write the right word at the input as $(u,\eta)$ and the right word at the hub as $(g_i u,\eta)$. We **do not** need the position permutations to preserve this splitting. In the actual copies the two parts of the hub word are always moved and copied together.

## 4. The displacement inequality

Put $X=H_{\rm Sh}(\Omega(i))$ under the product law, $\Delta=-q\cdot\nu$ and
$$
          A=(s+\Delta)/2,\qquad
          C=A bI+\tfrac12(\ell-\Delta)X.
$$
We will prove
$$
 \boxed{\quad b e\ \le\
 bR\,s/2-C+\Delta P/2+W X+
                     \mathbf E_\rho H(\Theta(G,v))-t(P+bR).\quad}     \tag{5}
$$
In this formula $k,r$ are fixed throughout the calculations of the marked volumes. In particular $P$ is independent of the word length.

Use the bottom segment and the translations of [24d §§3–4](paying-for-the-information-at-each-end.md#3-the-common-part-of-two-translations), with the lowest leftmost contact at zero. Work with the $N$th power projected to tuple counts $N\rho^{\otimes b}$, then to a row type maximizing geometric price. Let $L$ be the sum of the two log word alphabet sizes per slot on the chosen classes. The hub secant has rate $L+bR-o(1)$ as in [22h (7)](conditional-entropy-and-a-single-word-class.md#5-reduction-to-a-copying-inequality), by the bounded high-hub excess of §2. The row log type size per slot tends to $bR$. The log type sizes per slot for the full input tag and right name tend to $bI$ and $X$. Indeed slot permutations act transitively on each of these sequence types and preserve the row projection. As usual the limits are first $N$, then hub height, word length, inverse lift height and any final raise.

For a polygonal body first copy the right name by translates of $K-q$, the left name by translates of $K$, and the row at the hub by translates of $K$, all with the same infinitesimal factor. Here $K$ denotes the body in the chosen translation. At the two ends of the bottom segment keep both names, just as in 24d. On the common part of the two lower translations one earns the joint rate $bI$, and on their disjoint support increments one earns the separate rates. The three angular weights are $(s-\ell)/2,(\ell-\Delta)/2,(\ell+\Delta)/2$ for the joint tag, right name and left name, respectively. Their sum with the indicated rates is $C$. Together with the row, the lower bound for the derivative per slot at this stage is
$$
                            C+bR(1-A)-o(1).
$$
The only actions used so far are permutations of the $N$ slots. The marker at the hub has not been copied separately.

Take a supporting linear form attaining this derivative, normalized per slot, in all the leg positions at coincidence. Include separate legs for the two coordinates of the right hub word. Let $p_+$ denote its vector for moving the whole right family, including its tags and both hub coordinates, $p_0$ for the row and its copies, and $p_G$ for the first coordinate alone of the right hub word. Then
$$
                  p_0=bR\,\nu+o(1),\qquad p_G=P\,\nu+o(1).
$$
Indeed, the sum of the hub vectors has vertical component at least $L+bR-o(1)$ by the backward secant. Their norms are bounded by the log alphabet sizes by transport. These add to at most $L+bR$, with $P$ used for the marker. At this step the height goes to infinity with the word format fixed.

Set $z_0=z-q/2$. In the evaluation of the supporting form alone move the whole right family by $-q$ **except** for the marker. Move the marker and row by $z_0$, keeping the left family still. Thus by convex homogeneity
$$
  -p_+\cdot q+p_G\cdot(z_0+q)+p_0\cdot z_0
                                  \le N^{-1}H(Q_N),                  \tag{6}
$$
where, after translation by $q/2$, the tensor on the right is the power of
$$
       \sum_{i}\sum_{u\in G}
        e_{\Omega(i),u}^x\otimes e_i^y\otimes
                  (e_{g_i u}\otimes V_i)^z
$$
projected to the prescribed tuple counts. Here $i$ runs through column tuples. In fact the right side generates the displacement tensor. At $x$ use $u$ and the multiset to insert the remaining class index $\eta$ summed over its alphabet, the sorted word and its endpoint readings, and the matching $\eta$ from the hub. At $y$ insert the left data from $i$. Make the row projection at $z$. In particular the row and marker at $z$ in (6) are not treated as independent.

To bound $H(Q_N)$ split by the sequence of multisets, with at most $\exp(NX)$ terms. Within each term the restriction to the prescribed tuple counts can be made at $y$. In each slot start with (1) at $v=V_{\bar i}$ for the specified multiset. At $y$ retain just the chosen representatives $g_i$ and rename them by $i$. This is a restriction even with repeated blocks. At $x$ the multiset can be supplied for free in this term. The multiset counts are fixed, and changing a representative of the multiset leaves the price of (1) unchanged, by changing $g,u$ to $g h,h^{-1}u$ for a fixed $h\in G$. The ordinary sum bound gives
$$
                   N^{-1} H(Q_N)\le W X+
                                \mathbf E_\rho H(\Theta(G,v)).       \tag{7}
$$

In the actual positive copying movement take the right family by the velocity $q$, **including** the marker at the hub. This earns at least the additional $p_+\cdot q$ by support. Complete all word copies. The position actions in §3 act on each whole right word, even if they mix the two coordinates on its hub copies. The left words have the original independent actions. Exactly as in 24d §4 these give a further $L-o(1)$ from the two full word registers at the input and the hub. In particular the losses on the steep rays are bounded by the log word sizes times $o_K((r_n/\epsilon)^2)$ for maximum horizontal coordinate $r_n=O_b(n^{-1/2})$. The log word sizes are $O_b(n)$, with $b$ fixed. The same proof by inner polygons containing the contacts gives the result for general $K$.

Consequently, using (6) and (7), the shortfall in this lower estimate for the copying derivative from $L+bR$ is at most
$$
     A bR-C-bR\, z_0\cdot\nu-P(z_0+q)\cdot\nu
                       +W X+\mathbf E_\rho H(\Theta(G,v))+o(1).
$$
This is the right side of (5), up to a vanishing error.

Apply the arithmetic inequality of [8g (2)](the-full-copying-gain-in-the-height-bound.md#1-statement) to the same projected test for integral $B$. The upper bound on the log squared norm per slot is
$$
            L+b\left(\log\operatorname{tr}(B Z B^t)
                                 -\rho\cdot\log z'\right),
                        \qquad Z=\operatorname{diag}(z'_i)>0 .
$$
Indeed the sorted words are relabelings, and the prescribed counts fix the product of the column prices. Dropping all the count constraints gives the trace. The geometric projection loses only $o_N(1)$ per slot, and at every prime projection only decreases price. Use §2 on the unprojected row tests. Thus (5) follows first with $m\log(\operatorname{tr}(B Z B^t)/m)$ in place of the log determinant in $e$, at each fixed $Z$. Under any invertible rational change of the original rows the vectors in (1) are all changed by the **same** invertible map at $z$, commuting with the permutations of blocks. So the right side is invariant. Determinant-one rational row optimization, scalar clearing and the infimum in $Z$ as in [22h §5](conditional-entropy-and-a-single-word-class.md#5-reduction-to-a-copying-inequality) now give (5).

## 5. The multiset has negligible entropy

Use $k=\lceil e^{rI}\rceil$. Given the multiset, the ordered blocks are uniform over its orbit. For a block word $w$ let $N_w$ be its multiplicity and $p_w$ its probability under $\rho^{\otimes r}$. Then
$$
   X=bI-P+\mathbf E\sum_w\log(N_w!).
$$
For a random ordered list let $W_1$ be its first block. The last expectation is bounded by
$$
 k\,\mathbf E\log N_{W_1}
       \le k\,\mathbf E\log\big(1+(k-1)p_{W_1}\big)
       \le k\left(\log2+\sqrt{r\,\operatorname{Var}_{\rho}(\log\rho_i)}\right).
$$
Use exchangeability for the first bound, then condition on $W_1$, and use $k-1\le e^{rI}$ and the mean and variance of $-\log p_{W_1}$. Zero probabilities are omitted throughout. Since $P/b\to I$, one has $X/b\to0$, including at $I=0$. Divide (5) by $b$ and pass to the lower limit at fixed $t$. The $\Delta$ terms cancel, proving (2).

## 6. Two calculations on the new tensor

**Independent orbit directions.** Suppose the distinct lines of $\pi(g)v$ are independent. Let $J$ be the stabilizer of the line of $v$, and choose representatives $c_a$ of the left cosets $G/J$. At $y$ write $g=c_a h$, at $x$ write $u=h'c_b^{-1}$, with $h,h'\in J$. The scalars in $\pi(h)v$ can be absorbed at $y$. At $z$ the vector now gives the basis symbol $a$. From it and $gu$ one can recover $b$ and $hh'$ by the unique decomposition
$$
                        c_a^{-1}gu=hh'c_b^{-1}.
$$
These are reversible changes on the occurring symbols. Thus the tensor is the product of a wire from each of $x,y$ to $z$ of size $[G:J]$ and the multiplication tensor of $J$.

The geometric price of the multiplication tensor is $W\log|J|$. Indeed over the algebraic closure in characteristic zero the group algebra is a sum of full matrix algebras. For each matrix size $a$ the multiplication tensor consists, up to invertible changes, of three wires of size $a$ on the sides of the triangle. The direct sum rule gives $W\log\sum a^2=W\log|J|$, with one summand per irreducible representation. As $d_v=\log[G:J]$, this is exactly (3).

**Relation with shared vectors.** For arbitrary $\pi,v$ put
$$
             Q=\sum_{g\in G}e_g^x\otimes e_g^y\otimes(\pi(g)v)^z .
$$
Then
$$
 H(\Theta(G,v))
    \le H(Q)+\big(|z-x|+|z-y|-W\big)P.                               \tag{8}
$$
In fact adding a copy of $g$ at $x$ gives $Q$ times an independent $|G|$-wire from $x$ to $z$, by replacing $u$ at $x$ with $gu$. The price increase is at least $(W-|z-y|)P$. Use the transitive action on $g$ at $y$ by left multiplication, acting at $z$ by the same multiplication and by $\pi$ on the vector. This fixes $x$. For this use of the [transitive tap proof](copying-from-the-hub-derivative.md#2-a-lower-bound-for-adding-a-transitive-tap), the action on the vector can be any invertible map. The control label is available at $z$ in the mixing argument, and no decoding is required from the vector there. Equivalently embed the span equivariantly into copies of the regular representation, by $w\mapsto(\pi(h^{-1})w)_{h\in G}$ with trivial action on the inner coordinates. This is a geometric injection with a left inverse, and then all actions are permutations.

Thus (3) follows whenever the shared-vector price is at most $\ell P+(W-\ell)d_v$. The reduction (2) allows the actual increase on adding $g$ at $x$ to be **larger** than the transitive lower bound in (8). Proving (3) directly would avoid the general shared-vector estimate, which has strict obstructions for unrestricted vector lists in [24f](a-strict-cost-for-transferring-arbitrary-vectors.md) and [24g](the-full-vector-cost-at-prescribed-counts.md). No assertion that (3) is necessary for the arithmetic bound is made.
