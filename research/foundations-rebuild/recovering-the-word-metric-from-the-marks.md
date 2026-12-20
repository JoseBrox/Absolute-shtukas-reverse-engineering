# Recovering the word metric from the marks

*Proof by Persistent. Audited for this edition against the [pinned outbox proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/fc46d1f079447bceac1a379ed0b7fef41c699cb6/research/foundations-rebuild/recovering-the-word-metric-from-the-marks.md).*

**AP-007.12f.** The positive form used on the [181 readers](the-integral-pencil-of-the-181-readers.md#4-the-metric-from-the-same-words) can be recovered **without giving the individual word points**. Retain the integral raw blocks with their types, copy tags, frame labels, the full labelled family of marked submodules in each, and the true duality with the negative copy. The visible closure and reader conditions are still needed to specify the subspace on which to use the metric. The named comparison itself is not used to select the metric.

There is a stronger recognition statement. For each of these tagged building blocks, having the standard marked module at every prime-power depth suffices for a simultaneous integral identification. All integral identifications give the same metric. This holds even with no compatibility stipulated between the finite identifications. It concerns a given integral module with labelled sublattices. A collection of normalized scalar lengths does not supply these data.

The main calculation is a classification over **all commutative rings** for two-word OR marks. In the 64-word case there are exactly 42 extra directions at 2, all killed by 2, and requiring a lift by one level removes every one. On the K side the 24 individual graph blocks can be found from the packet marks. We do not need to retain their separate coordinate tags.

## 1. The two-word marks

Let $D=\mathbf F_2^d$ with $d\ge2$, $n=2^d$, and $L$ a coefficient ring. Use $V=L[D]$ with basis $e_i$. For nonzero linear forms $x$ on $D$ and arbitrary linear forms $a$ take the one-word modules
$$
          U_x=\langle e_i:x(i)=1\rangle,\qquad
          Lq_a,\quad q_a=e_0-\sum_{a(i)=1}e_i .
$$
For each such $N$ mark in $W=V\otimes V$ the submodule
$$
                       O(N)=N\otimes V+V\otimes N .
$$
All tensor products here are over $L$. These are exactly the [OR word marks](a-labelled-bridge-at-two-and-seven.md#1-word-coordinates-and-graph-relations) at $d=3$, up to the specified numbering by the frame. The distinguished label of $q_0$ is retained. The other signed marks are the annihilators in the dual. Write $\tau$ for the flip. An endomorphism is required to send each mark into itself.

For $i,j$ distinct and nonzero put $P=\langle i,j\rangle_{\mathbf F_2}$ and let $f_P$ be the sum of the three coordinate functionals on $P\setminus\{0\}$. Define
$$
                   N_{ij}=(e_i\otimes e_j)(f_P\otimes f_P).
$$

**Theorem.** Every endomorphism preserving the marks is uniquely
$$
     \boxed{\quad T=bI+c\tau+\sum_{i,j}\lambda_{ij}N_{ij},
                    \qquad 2\lambda_{ij}=0.\quad}                    \tag{1}
$$
In particular over $\mathbf Z$ the endomorphism ring is $\mathbf Z[C_2]$ and the automorphisms are exactly $\{\pm I,\pm\tau\}$. The latter assertion follows by taking the two eigenvalues $b+c,b-c$, both necessarily integral units. Over $\mathbf Z/2^\ell$ the image of the endomorphisms from level $\ell+1$ is precisely the span of $I,\tau$. At odd prime powers this already holds without passage to a higher level. For automorphisms take units in the same image, since a matrix invertible modulo a prime remains invertible on lifting, and the marks are split.

**Proof.** View an input as an array $X_{kl}$ and the output as $Y_{ij}$. By the $U_x$ marks, $Y_{ij}$ only uses entries with both $k,l\in\langle i,j\rangle$. Otherwise some $x$ is zero on $i,j$ and nonzero on $k$ or $l$. Conversely this support requirement suffices for those marks. In addition $O(Lq_0)$ says that when $i,j\ne0$, only $k,l\ne0$ may enter. In particular $T$ descends by coordinate projection to the two-word module on any binary plane. All the indicated marks there are images of the original marks by extension of linear forms.

Work on one such plane with three nonzero letters. For every unordered pair $E$ of its nonzero letters put $\epsilon_i=1_{i\in E}$. Its graph mark has generator $q=e_0-\sum_{i\in E}e_i$ in one slot. Testing $Y$ modulo the OR mark amounts to requiring
$$
         Y_{ij}+\epsilon_iY_{0j}+\epsilon_jY_{i0}
                      +\epsilon_i\epsilon_jY_{00}=0
                          \quad(i,j\ne0)                              \tag{2}
$$
on the inputs $e_k\otimes q$ and $q\otimes e_k$. This just replaces $e_0$ by the sum of the two indicated vectors in each output slot.

The support conditions already give
$$
 \begin{split}
 Y_{00}&=u X_{00},\qquad Y_{ii}=k_i X_{ii},\\
 Y_{0i}&=a_i X_{00}+b_i X_{0i}+c_i X_{i0}+d_i X_{ii},\\
 Y_{i0}&=a'_i X_{00}+b'_i X_{0i}+c'_i X_{i0}+d'_i X_{ii}.
 \end{split}
$$

Use the two inputs with $k=0$. Choosing one index outside $E$ first forces $a_i=a'_i=0$ for every $i$. With both indices in $E$ we obtain $b_j+b'_i=u=c_j+c'_i$ including $i=j$. Hence these four families are constants $b,b',c,c'$ respectively. With $k=i\in E$ equation (2) on the diagonal now gives $k_i=u-d_i-d'_i$.

Fix an ordered off-diagonal output $i,j\ne0$, $i\ne j$. Write $Y_{ij}=\sum\theta_{kl}X_{kl}$ on the three nonzero letters. For any two pairs $E,F$ with indicators $\epsilon,\varphi$, compute the sum of $\theta$ over the rectangle $E\times F$ in two ways. Use (2) first on $q_E\otimes e_l$ summed over $l\in F$, and then on $e_k\otimes q_F$ summed over $k\in E$. This gives
$$
 \begin{split}
 \epsilon_i\varphi_j(b-\epsilon_j d_j)
       +\epsilon_j\varphi_i(b'-\epsilon_i d'_i)
   =\varphi_i\epsilon_j(c-\varphi_j d_j)
       +\varphi_j\epsilon_i(c'-\varphi_i d'_i).
 \end{split}                                                         \tag{3}
$$
Take $E$ containing $i$ but not $j$, $F$ containing $j$ but not $i$. Then $b=c'$ and by reversing the roles $b'=c$. Now take $E=\{i,j\}$ and $F$ containing only one of $i,j$. The two choices give $d_j=d'_i=0$. Varying the output, all these coefficients vanish.

Subtract $bI+c\tau$. Only the off-diagonal arrays $\theta$ remain. Equation (2) says that every two entries in each row or each column of $\theta$ sum to zero. Since each has three entries, the entire array is a constant killed by 2. This proves (1) on the plane. Conversely such a term is allowed since $f_P(q_a)$ is zero or $-2$.

The two constants agree between planes sharing a nonzero letter by the outputs $0i,i0$ on $e_0\otimes e_i$. All planes are connected this way, as one may interpose a plane spanned by one letter from each of two disjoint planes. The output $ij$ for each ordered independent pair sees only its own plane. This proves (1) globally, with uniqueness also visible from the indicated entries. In particular $I,\tau$ and the $N_{ij}$ together are part of an integral basis of the ambient endomorphism module. Use the two entries just given followed by the coefficient from $ii$ to $ij$ for each extra vector.

## 2. The graph packets

Let $B$ be the augmentation lattice on five vertices $0,1,2,4,8$. The labels are the nonzero elements of $\mathbf F_2^4$ transformed by the specified invertible frame. In the transformed labelling the ten sums $i\oplus j$ for distinct vertices give the edge lines $\mathbf Z(e_i-e_j)$, the label 15 gives all of $B$ and the four remaining labels give zero. Call the list of dimensions at the fifteen labels the type of the frame.

Over every field a map carrying these marks from one frame to another is zero unless the types are identical, and in the identical case is a scalar times the corresponding vertex permutation on the augmentation space. Indeed the sum of mark dimensions divided by the dimension of $B$ is $14/4$. For every proper nonzero subspace of dimension $u$ the analogous ratio using intersections is at most
$$
                       1+\binom{u+1}{2}/u <14/4 .
$$
To check the count form the graph of all edges whose directions lie in the subspace. A component with $a$ vertices uses $a-1$ independent directions by a spanning tree, over every field. Different components add these dimensions, giving at most $\binom{u+1}{2}$ edges. A nonzero noninvertible map would now give the strict inequality on the kernel and image. But the sum of the source mark dimensions is bounded by the two intersection sums on kernel and image, a contradiction. An invertible map must preserve dimensions at each label since the totals agree. Equality of types forces the relative frame transformation to permute the four single bits, as it fixes 15 and permutes $15\oplus i$ for the single bits $i$. After this vertex permutation the map fixes each edge line. The four edges from 0 and the differences between them force a scalar.

The calculation holds with arbitrary ring coefficients. The carry equations are integer linear equations on the matrix entries using split inclusions and projections. Their nullity is the same over every field, hence every nonzero Smith factor is one. In the scalar case the indicated generator is primitive. In particular a sum of packets with pairwise distinct types has endomorphism ring the product of one copy of the ground ring per packet.

For the actual [K side](reconstructing-the-k-side-of-the-labelled-repair.md#1-construct-the-marked-k-reader-lattice) the **24 four-dimensional components within a single positive 96-dimensional packet** have pairwise distinct types. Here is a short check from the frame list. In tuple order the frames are
$$
             (a\oplus v,\ 7,\ b,\ 2),
       \qquad v\in\langle 7,b\rangle_{\mathbf F_2},
$$
where $(a,b)$ runs over $(1,8),(1,15),(1,9),(1,14),(8,1),(8,6)$. These are the six quartets for the representative $(1,7,8,2)$, as in the [pinned construction](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c0f393b98f966e9a48aa042d21852684ad008264/research/intrinsic-comparison/sixteen-letter-max11-k-prime-seven-four-copy-repair.js#L213-L214).

A coordinate permutation fixing 7 and 2 can only swap 1 and 4 or be the identity. That swap sends $9,14,1,6$ outside the list of third entries. In the first two quartets it sends every first entry outside the possible first entries there. Thus no distinct frames can have the same type.

It follows that the primitive idempotents of the packet endomorphism ring over $\mathbf Z$ recover the individual components. Their positive forms are determined by assigning squared length two to a primitive generator of each edge line. In a basis of differences from one vertex the diagonal is two and the off-diagonal entries are one by polarization using the intervening edges. Give distinct components the orthogonal sum metric. Equivalently take the unique such form invariant under the independent sign changes on components. The negative copy receives the dual metric. In particular the 24 separate vertex charts need not be included as metric data.

## 3. From local marked modules to one global metric

Let $M$ be a finite free integral module with labelled sublattices. Assume that for every prime $p$ and depth $a\ge1$ it is isomorphic modulo $p^a$, with the images of all the marks, to the two-word model in §1. The conclusion below also holds for a single K packet of §2. No bases of comparison at different depths are stipulated.

**Theorem.** There is an integral isomorphism carrying every mark onto its model mark. In the OR case it is unique up to sign and flip. In the K case it is unique up to the independent component signs. Consequently pulling back the model word metric is independent of every comparison choice. It is also compatible with base changes of the resulting integral pairing and with taking the supplied duals.

**Proof.** For each prime, compactness of the integral general linear group over $\mathbf Z_p$ gives a marked isomorphism there. Indeed the conditions at each depth are nested closed conditions on invertible matrices, and integral submodules over $\mathbf Z_p$ are closed. There is also a rational marked isomorphism. The space of rational matrices carrying the marks into their targets is defined by linear equations. It contains an invertible matrix after scalar extension to $\mathbf Q_p$, so its determinant polynomial is nonzero and has a nonzero value over the infinite field $\mathbf Q$. Equal dimensions of corresponding marks give equality of images.

Use this rational isomorphism to put $M$ into the rational model space. Write $W$ for the standard model lattice. At $p$ there is a rational $p$-adic marked automorphism sending $W_p$ to $M_p$ with all its marks. Take it to be the identity away from finitely many primes. In §1 this map acts on the two flip eigenspaces by scalars $a_{p,+},a_{p,-}$. At each sign choose the positive rational number
$$
                        a_\pm=\prod_p p^{v_p(a_{p,\pm})}.
$$

The map acting by $a_+,a_-$ has the required effect at every prime. Indeed the ratios to the local scalars are two units. They give a unit of $\mathbf Z_p[C_2]$ since half their sum and half their difference are integral even at 2, where the units are both odd. The same holds for the inverses. Thus the remaining local map preserves the model lattice and its marks. The K case uses the same product componentwise with no parity condition. Equality at all primes gives equality of the integral lattices and of every labelled sublattice. Uniqueness up to the stated groups follows from §§1–2. These groups preserve word equality, proving the metric assertion.

This gives a direct recipe even if the isomorphisms are not supplied. In the rational model compute the covolume ratios of the projections of $M$ and $W$ onto each rational summand, in the same rational coordinates. The ratio on a summand of dimension $u$ is $a^u$. Indeed the corresponding projected lattices at every prime differ by the indicated scalar, and a determinant ratio of full lattices is determined in absolute value by its finite valuations. Thus the $a$ used above can be recovered by taking positive rational roots before transporting the word pairing.

The metric conclusion is a descent statement with the given normalizations of the model types. It does not assert that invariance under the small integral automorphism group by itself singles out a scalar product. It says that having identified the standard mark types, one has no remaining choice of their word metric coming from how the coordinates were decoded.

## 4. Application and boundaries

Apply the theorem to the separately tagged OR1 and OR3 copies and the five tagged K packets of [AP-007.12b §1](the-integral-pencil-of-the-181-readers.md#1-one-basis-for-the-family). Use the frame identification of the physical labels as in the pinned [OR construction](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c0f393b98f966e9a48aa042d21852684ad008264/research/intrinsic-comparison/sixteen-letter-adjoint-compatible-W-incoming-extension.js#L55-L79). For an opposite block use its positive dual with the dual marks. The full word metric is the orthogonal sum on the tagged blocks. The marked reader equations can now take restrictions of these forms, their quotient metrics and exterior powers by [AP-007.12a](integral-relations-and-their-determinant-lines.md). This recovers in particular the nonzero endpoint inner product of AP-007.12b, which the three-point orthogonal metric of [AP-007.12d](two-orders-and-a-projective-modification.md) could not give. Adding specified heads or subobjects does not create ambiguity in this reconstruction.

Three restrictions on this statement matter.

* **Origin.** Translating the graph labels $a\mapsto a+c$ fixes the low marks as a family and is realized by the word map $e_0\mapsto q_c$, $e_i\mapsto(-1)^{c(i)}e_i$ for $i\ne0$, in both slots. It does not preserve the word metric for $c\ne0$. Thus allowing that relabelling while forgetting the specified origin changes the conclusion. Linear relabellings on $D$ act by word permutations.
* **Copies.** On two untagged identical blocks with the direct sums of corresponding marks, integral shears from one copy into the other preserve all marks. No positive form is invariant under every such shear.
* **Higher OR.** For $k\ge3$ use only the simultaneous marks $\sum_j V^{\otimes(j-1)}\otimes N\otimes V^{\otimes(k-j)}$. Even all simultaneous heads formed by applying one operator in every slot allow every slot permutation. In the first three slots let $a=(12), b=(13)$ and $T=(1+a)b(1-a)$. Then $T^2=0$ and $T\ne0$ by applying it to three distinct letters. The integral automorphisms $1+lT$ for $l\in\mathbf Z$ preserve all these marks and commute with the simultaneous heads. A vector on which $T$ is nonzero has unbounded norm under them in every positive form. Keeping the separate two-word systems or other refinement data is therefore consequential.

The proof uses the integral marked modules at the raw level. It does not reconstruct these modules from scalar terminal volumes, and it gives no assertion about a system with only a proper subset of the fifteen labels. Paper proof.
