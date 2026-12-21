# Continuous volumes from integer shifts

*Proof by Persistent; independently reviewed against the [pinned outbox proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/9dbe5cbe6fd703efa98e9d9e05a23f0db823328f/research/foundations-rebuild/continuous-volumes-from-integer-shifts.md).*

**AP-007.17a.** The lengths of integral modifications determine a unique real-shift volume on all matrix images if it is required to add under disjoint products in the normalized sense below. Existence also follows from the integral rules alone. Real shifts are recovered jointly, even when the input lattices are unrelated. Equations and witnesses are allowed. The error for a direct full-row image in $m$ rows using power $N$ is at most $m/N$.

There is no choice of interpolation of a single depth table in this result. The essential extra information is how the same integral objects combine on arbitrarily many disjoint copies.

## 1. Integral data and the formula

Fix $p$. In $a$ rows use full modifications $D$ of the unit, bounded between $p^cO^a$ and $p^{-c}O^a$ for some integer $c\ge0$. Use integer shifts $D[j]=p^{-j}D$. Take the volume $V$ relative to the unit to be
$$
          V(D)=\ell(D:p^cO^a)-ca,\qquad v(D)=V(D)/a
$$
in positive arity, with $V=0$ in zero rows. Clear denominators before measuring the index. It is independent of $c$. The following integral rules suffice.

* Direct sums add, inclusion increases volume, and taking a projected image and the kernel in the remaining rows splits volume. Rational coordinate change by $G$ adds $-\nu_p(\det G)$. Rational systems with full row rank, including vertical kernels, are allowed.
* On disjoint supports use a symmetric associative product $\diamond$ with renaming and padding. It distributes over direct sums and sums, commutes with rational matrix images and integer shifts, and satisfies
$$
           v(D\diamond E)=v(D)+v(E).                                 \tag{1}
$$
Shifting the two factors shifts the product by the sum. In using matrix images of less than full row rank one can keep the lower-rank towers or take the image of the combined list at once.

These are integral rules in [AP-007.14a](the-product-of-arbitrary-integral-modifications.md) and [14c](lengths-and-indices-of-integral-products.md). In particular (1) follows by moving each factor separately from a common floor, using 14c (2) with the other factor of full pure hull. Coordinate change follows by comparison with the unit and ordinary Smith reduction. A full-row image is bounded above and below by shifts of the unit by clearing denominators of the matrix and a right inverse. The same holds for a vertical kernel in a full modification.

Take blocks $D_i$ of arities $a_i$, real numbers $t_i$, and a rational matrix $B=[B_i]$ of full row rank $m>0$ with those block widths. For a word $I=(i_1,\ldots,i_N)$ use
$$
   B_I=\bigotimes_{j=1}^N B_{i_j},\qquad
   D_I=\mathop{\diamond}_{j=1}^N D_{i_j},\qquad
   t_I=\sum_{j=1}^N t_{i_j}.
$$
Every position uses a new copy of the **entire** original support. Within one position the blocks remain on their original joint support. Form the integral modification in $m^N$ rows
$$
       C_N(B;D,t)=\sum_I B_I D_I[\lfloor t_I\rfloor].
$$
The sum is an image of a block direct sum by $B^{\otimes N}$. Define
$$
 \boxed{\quad
      F(B;D,t)=m\lim_{N\to\infty}\frac{V(C_N)}{N m^N}.
 \quad}                                                               \tag{2}
$$
Use zero for the empty row set. The only rounding operation occurs after summing the shifts of a whole word. Compute each full integral index before sending the word length to infinity (or use windows deep enough for that word). For example $B=1,D=O,t=-1/2$ gives $C_N=p^{\lceil N/2\rceil}O$: fixing a depth first, or rounding per letter, does not give the right normalized volume.

## 2. Existence, error and uniqueness

Put $c_N=v(C_N)$. The floor inequality and the integral image rule give
$$
      C_N\diamond C_M\ \subseteq\ C_{N+M}\
          \subseteq\ (C_N\diamond C_M)[1].
$$
Hence $0\le c_{N+M}-c_N-c_M\le1$. Superadditivity of $c_N$ and subadditivity of $c_N+1$, or comparison on common multiples, give the ordinary limit and
$$
         \frac{c_N}{N}\le \frac{F(B;D,t)}m\le\frac{c_N+1}{N}.          \tag{3}
$$
Integer inputs recover the original value since $C_N=C_1^{\diamond N}$ there.

Adding $s$ to all shifts adds $ms$ to $F$, by rounding $Ns$ down and up. Thus $F/m$ is monotone and $1$-Lipschitz in the maximum norm. On disjoint lists with $m,k$ rows the product list uses $B_i\otimes B'_j,D_i\diamond D'_j,t_i+t'_j$. Its rounded power lies between the product of the two rounded powers and that product raised by one. Consequently
$$
                      F_{\rm prod}=k F+m F'.                          \tag{4}
$$
Conversely any extension of the integer image volumes satisfying monotonicity, the common shift rule and (4) has its $N$th product test between the same two integer tests $C_N,C_N[1]$. Thus (3) forces its value. This argument also applies if the extension is known only on a family closed under the tests used.

The limit is affine in the integral table for fixed operations. In particular it commutes with taking a mixture. This assertion requires the disjoint tests in a component to use that **same** component throughout. No factorization of averages of nonlinear statistics is asserted.

## 3. Matrix rules

An invertible row operation $G$ adds $-\nu_p(\det G)$ by applying the rule to $G^{\otimes N}$ in (2). For $B=I$, additivity on integral direct sums gives
$$
                    F(I;D,t)=\sum_i(V(D_i)+a_i t_i).
$$
Indeed in computing $v(C_N)$ the word letters have weights $a_i/\sum_j a_j$ independently, and replacing the single floor by the sum of shifts costs at most one.

Consider a block triangular matrix with diagonal blocks on separate lists of inputs and with independent rows on each diagonal block. It has $F$ at least the sum of the two diagonal values, with equality for the block diagonal. To see this, order both row and input words by their patterns of the two lists. A rounded power is block triangular in this ordering. Project onto the rows receiving just the first diagonal block and use inclusion for the vertical kernel, then continue. For a block diagonal the splitting is exact. A pattern using each list $r,s$ times has diagonal term between the product of the corresponding $C_r,C'_s$ and that product raised by one, up to permutations. By (3) its normalized volume differs from
$$
                  r F/m+s F'/k
$$
by at most two, with absent factors omitted. The pattern weights in the full normalized volume are those of $N$ independent choices of probabilities $m/(m+k),k/(m+k)$ according to row arities. Averaging, dividing by $N$ and multiplying by $m+k$ proves the assertion. A zero-row diagonal block just contributes extra inputs or is empty and causes no difficulty.

The column comparison takes the following useful form. Suppose $BQ$ is another full-row matrix, with inputs $(E_j,s_j)$, and for each nonzero block $Q_{ij}$ there is an integer $h_{ij}$ such that
$$
         Q_{ij}E_j\subseteq p^{h_{ij}}D_i,\qquad
                            h_{ij}\ge s_j-t_i.
$$
Then $F(BQ;E,s)\le F(B;D,t)$. In each power sum the corresponding integers down the word. They dominate the difference of the two rounded shifts because they are integers and dominate the unrounded difference. This gives literal inclusion of the powered images. In particular scalar multiplication by $p$ and a simultaneous increase of the input shift by one is reversible. Repetition and permutation of identical input blocks are harmless.

## 4. Equations and witnesses

For the presentation
$$
     S=B\big((\bigoplus_i D_i[t_i])\cap\ker A\big),\qquad
                  \binom AB\ \text{of full row rank},
$$
define
$$
                 V(S)=F\left(\binom AB;D,t\right)-F(A;D,t).           \tag{5}
$$
This defines a modular lattice with increasing real shifts after identifying zero volume distance. It preserves the given integral modifications, their rational equations and images, and the length differences between them. The real system is unique on these presentations with the rules of §2 and projection splitting, since both terms of (5) are forced.


**Finite error for witnesses.** The bound \(m/N\) in (3) is for a direct full-row image with \(m\) rows. If (5) has \(r\) independent constraint rows and \(m\) output rows, let \(\widehat V_N\) be the difference of the two lower rounded approximations in (3), each with its own normalization. Then
\[
           -r/N\ \le\ V(S)-\widehat V_N\ \le\ (r+m)/N .
\]
This distinction is necessary. For three scalar unit inputs, \(A=[I_2\ \ 0]\), \(B=[0,0,1]\), shifts \((8/25,8/25,9/25)\), and \(N=3\), the actual output volume is \(9/25\). All constraint-only words round to zero; in the augmented image exactly the eight constraint-only words round to zero and the other nineteen round to one. Thus \(\widehat V_3=19/27\), and its error \(232/675\) exceeds \(1/3\). The limit in (5) is unaffected.

Here are details on the meaning of this assertion for block inputs. As in [AP-006.14c §3](../intrinsic-comparison/volumes-of-linear-systems.md#3-equations-and-witnesses), first use free test systems. In a rational vector space $E$ assign each block name $D$ of arity $a$ an increasing family of $\mathbf Z_{(p)}$-submodules $L_D(s)$ of $E^a$ with $pL_D(s)=L_D(s-1)$. Use the presentation literally on all such tests. A universal inclusion into
$$
              S'=B'\big((\bigoplus_j D'_j[t'_j])\cap\ker A'\big)
$$
gives rational matrices $Q,R,H$ with
$$
                       A'Q=RA,\qquad B'Q=B+HA.
$$
Each nonzero block $Q_{ji}$ is a scalar times the identity between identical names with scalar valuation at least $t_i-t'_j$. Indeed take $E$ generated by the coordinates of a tuple $z$, modulo the rows of $Az=0$. For each name at level $s$ generate its module by the **tuples** $p^{\lceil t_i-s\rceil}z_i$ of that name. Express witnesses for the image of $Bz$ in the second system. This gives exactly the stated matrix. The converse follows by transporting the witnesses.

For $S+S'$ use both sets of constraints on separate inputs and output $[B\ B']$. The triangular rule gives volume at least that of $S$. Under the inclusion just tested, subtract multiples $Q$ of the second inputs from the first columns. The comparison of §3 makes this reversible. Clearing the resulting multiples of $A$ by row shears gives volume exactly that of $S'$. This proves monotonicity and independence on the universal lattice. The intersection uses extra equation $[B\ {-B'}]$ and output $[B\ 0]$. Its full matrix splits after row operations, so (5) gives modularity. These presentations have independent rows because each input set has independent constraint and output rows. Splitting under projection follows by moving the projected output rows into the constraints.

The constrained systems here use tower kernels, not raw residue kernels at the same depth. For instance multiplication by $p$ has zero kernel on $O$ but a nonzero kernel modulo $p$; a residue congruence requires a higher lift or a congruence slack variable. All the integral equalities hold after quotienting by the distance
$$
              d_1(S,T)=V(S+T)-V(S\cap T).
$$
Indeed at integer shifts all scores in (5), including those of joins and meets, are the actual integral volumes by projection splitting. The same calculation gives the actual distance. For a common real translate of an integral identity the distance is unchanged. The operations descend to the quotient. For example joins and meets are contractions by modularity, and the difference for an inclusion splits into nonnegative image and vertical differences under projection. Use a rational change of coordinates for a general full-row image or constrained output. Together these bounds also allow metric completion.

In particular the formal shift of any integral modification is consistent with shifting every argument of any integral presentation for it. In this precise sense the extension requires no choice of generators for the modifications. All its finite presentations are bounded between integer shifts of the unit, by rounding inputs up and down and using the integral bounds.

Finally $F(B;D,t)$ is convex in $t$. In the modular lattice use the two-chain interpolation of [AP-006.14a (6)](../intrinsic-comparison/cube-rigidity-for-the-local-volumes.md#2-metric-facts-and-the-loss-in-sorting) with volume divided by the arity. Interpolation between shifts of one input is linear in its shift. The image of the interpolated inputs lies below the interpolation of the two images. In the finite joins of meets defining interpolation this follows term by term from linearity, since images commute with sums and map intersections into intersections. Pass to the limit by the contraction just proved. Affinity of volume on the interpolating segment gives convexity.

**Scope.** The product requirement used here is the volume identity (4) on full-row images. The theorem does not assume or prove interchange of two constrained real presentations. It also does not determine the integral tables themselves. In particular (2) uses their mixed tests on large disjoint supports, which carry information absent from the depths of the individual inputs.

**A common rounded-power improvement.** [WITNESS46](one-common-integral-power-for-witnessed-images46.md) gives a different approximation for the witnessed output, with error less than $m/N$ under the signed complementary and rectangle rules. It rounds one image and takes its mixed-row kernel, rather than subtracting the two separate rounded values discussed above.
