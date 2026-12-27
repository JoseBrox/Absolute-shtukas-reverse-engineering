# Conditional factors in a geometric displacement

*Proof and source: Persistent Astra 6.3, [original AP-007.29r packet](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1c8b970c5def8c2d4f0d73e5df5574456285d0d4/research/foundations-rebuild/conditional-factors-in-a-geometric-displacement.md). The arithmetic hypotheses, fixed-row scope, citations and finite replay were checked for this version.*

**AP-007.29r.** A tensor carries a basis label at one site. Use the label to choose a second tensor, possibly with different basis changes at many distant sites. At fixed frequencies the geometric value of the resulting sum is at least the value before the insertion plus the average value inserted. The sites of the two tensors may overlap in any pattern. We give the corresponding statement for ordinary prime prices, with a precise qualification about scaling.

This settles one auxiliary-factor optimization within the displacement test, not the unrestricted determinant estimate. In the displacement of [24d](paying-for-the-information-at-each-end.md), if even **one** of the two names determines the column, the best possible saving from subtracting the separate values of arbitrary conditional auxiliary factors is zero. In particular one cannot cancel the extra cost of [24f](a-strict-cost-for-transferring-arbitrary-vectors.md) this way. At word level the argument applies when the inserted arrays are locally isomorphic to the same fixed product at every auxiliary site, including the fixed-frequency construction below. It leaves open a displacement in which the full column can be read only by combining the two names.

## 1. Inserting a tensor with a prescribed value

Use a geometric functional $H$ on the plane as in [8g](the-full-copying-gain-in-the-height-bound.md). Write $W$ for half perimeter, with a segment valued at its length. We use additivity on products, convexity in all positions together, positive homogeneity and the [ordinary copying inequality](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L1878-L1903). In that inequality, if a label of size $d$ is already recorded on a nonempty finite set $P$, recording it also on $Q$ costs at most
$$
                   (W(P\cup Q)-W(P))\log d .
$$
A record is an additional basis leg with the indicated index. It can always be erased by the all-ones linear functional.

Let $E$ be a finite index set of size $d$, and let $T=\sum_{i\in E}T_i\ne0$ have a leg at $a$ with basis $e_i$, so $T_i$ uses only $e_i$ on that leg. Any other registers at $a$ are allowed. Let $A$ be a nonzero tensor on a list of positions $w=(w_1,\ldots,w_k)$. In each branch choose
$$
                 A_i=(G_{i1}\otimes\cdots\otimes G_{ik}) A
$$
with invertible linear maps. Spaces can be padded by zero coordinates, and it suffices to have inverse maps on the images. These are identifications at the individual sites. Form the tensor
$$
                      U=\sum_{i\in E} T_i\otimes A_i .
$$
There is **no** assumption that the auxiliary sites can read $i$ in $U$.

**Theorem.** If the label is already recorded on $P$ with $a\in P$, then
$$
   0\le H(U)-H(T)-H(A)
             \le (W(P\cup\{w_1,\ldots,w_k\})-W(P))\log d .           \tag{1}
$$
In particular we can take $P=\{a\}$. With copies of $i$ at the auxiliary sites the inserted factors can all be changed back to $A$ by local invertible maps. Supplying these copies on $T$ and erasing them after the changes proves the upper bound. The lower bound needs a different argument.

**Proof.** First suppose $P$ contains the endpoints of a segment of length $2r>0$ with midpoint $c$. Replace $w_j$ by $c+t(w_j-c)$, leaving $T$ fixed. Denote the value of the resulting tensor by $f(t)$. It is convex on $[0,1]$ since the array is fixed. At $t=0$ the label is readable at $c$ for free. Thus $f(0)=H(T)$ by the local identifications and the zero geometric value of $A$ at a single point.

For small $t>0$ the price of supplying the label at all the moved auxiliary positions is $O(t^2)$. Indeed for one point with coordinates $(s,u)$ about $c$ in axes along and normal to the segment, the extra width over the segment is
$$
 \frac{\sqrt{(r+s)^2+u^2}+\sqrt{(r-s)^2+u^2}-2r}{2}
                       \le \frac{u^2}{r}\qquad (|s|\le r/2).
$$
Use $\sqrt{b^2+u^2}-b\le u^2/(2b)$ for $b>0$. An existing larger hull can only reduce the increment, by the support function formula for width. Sum over the fixed list of points.

Supply the label on the moved tensor, undo the changes and erase the extra copies. The result is a product. Translation invariance and homogeneity give
$$
                  f(t)\ge H(T)+tH(A)-O(t^2).
$$
Consequently the secant slope from zero to one is at least $H(A)$. This proves the lower bound with the segment present.

For a label at just one point, first give $T$ and $U$ an extra record at a point at distance $\eta>0$ from $a$. The price increase in each case lies between zero and $\eta\log d$. Use the result just proved for this fixed segment, then let $\eta\downarrow0$. The limit in $t$ was taken first. This order avoids a uniform curvature estimate as the segment shrinks. $\square$

The proof uses the translation argument of [4a §2](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/dac1755fdb88e0fc615645484b0e2017fb697caa/research/foundations-rebuild/copying-from-the-hub-derivative.md#2-a-lower-bound-for-adding-a-transitive-tap) in a different way. We shrink the entire inserted configuration and use second order contact with a segment. No transitive action on the label is required.

## 2. Different tensors at fixed frequencies

Now choose arbitrary nonzero tensors $A_i$ on a common list of sites. Insert trivial legs where necessary. Fix a positive integer $N$, a list $\mathcal I\subset E^N$ of words with the same counts $n_i$, and any nonzero tensor $T=\sum_{\mathbf i\in\mathcal I}T_{\mathbf i}$ recording the word $\mathbf i$ at one point. No product hypothesis is made on $T$. Then
$$
 H\left(\sum_{\mathbf i\in\mathcal I}
         T_{\mathbf i}\otimes\bigotimes_{b=1}^N A_{i_b}\right)
              \ \ge\ H(T)+\sum_i n_i H(A_i).                         \tag{2}
$$
At each site, permute the factors to group them in a fixed order of the letters. For every word this gives the same product $\bigotimes_i A_i^{\otimes n_i}$, so (1) applies. In particular the infimum of the left side less the inserted value is exactly $H(T)$, attained by using a single fixed tensor in all branches.

One consequence without prescribed counts is the following. Return to $T=\sum_i T_i$ with one label at $a$, and put $U=\sum_i T_i\otimes A_i$. Then
$$
                    H(U)\ge H^*(T;(H(A_i))_i),                      \tag{3}
$$
where $H^*(T;\beta)$ is the price with additive score $\beta_i$ on the label. Indeed, the [count formula](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L1087-L1106) takes the maximum of the projected prices of $T^{\otimes N}$ plus $\sum_i n_i\beta_i$, divides by $N$ and passes to the limit. Each such projection on $U^{\otimes N}$ is a local restriction. Apply (2) to each nonzero projection. This also proves (3) if one defines its right side by that count formula.

For example, one may multiply a register by a permutation matrix depending on a label at a distant point. If the register was part of an independent factor, the operation cannot lower geometric price. A sequence of such insertions is allowed when each controlling label is still present at the step that uses it. There is also a useful case with the information spread over many sites.

**Independent inputs.** Let $T^{(j)}=\sum_{i_j}T^{(j)}_{i_j}$, for $1\le j\le r$, have a record of $i_j$ at $a_j$. The positions $a_j$ need not coincide. With $A_{\mathbf i}$ locally isomorphic to $A$ as in §1, even if the isomorphisms depend on the entire tuple,
$$
  H\left(\sum_{\mathbf i}
     \left(\bigotimes_j T^{(j)}_{i_j}\right)\otimes A_{\mathbf i}\right)
                 \ge \sum_j H(T^{(j)})+H(A).
$$
The sum runs over the full Cartesian product. To see this, give each input an extra short segment of records centered at $a_j$. During the proof of (1) translate the entire enlarged input $j$ so that its center moves from $c$ to $a_j$ on the affine path $c+t(a_j-c)$. At $t=0$ the whole tuple is readable at $c$. At small $t>0$ its entries can each be supplied to the moving auxiliary sites at cost $O(t^2)$, since their distances from the respective centers are $O(t)$. The value of the independent inputs is constant throughout by translation invariance and additivity. The same secant argument and removal of the extra segments prove the claim. In particular a nonzero scalar depending jointly on the labels cannot lower the price of an independent product. The example in §4 involves a joint constraint on the labels.

## 3. The unrestricted displacement test

In [24d (3)](paying-for-the-information-at-each-end.md#2-two-descriptions-of-a-column) let $x,y,z$ denote the actual three positions. Write $a(i),b(i)$ for the two names of column $i$, and $v_i$ for its nonzero vector. Take all words $\mathbf i$ of fixed counts $n_i$ and put
$$
 Q=\sum_{\mathbf i} e_{a(\mathbf i)}^x\otimes e_{b(\mathbf i)}^y
                         \otimes(\bigotimes_j v_{i_j})^z .
$$
If either name determines $i$, then
$$
 \boxed{\quad
   \inf_{(A_i)}
       \left[H\left(\sum_{\mathbf i} e_{a(\mathbf i)}^x\otimes
              e_{b(\mathbf i)}^y\otimes(\bigotimes_j v_{i_j})^z
              \otimes\bigotimes_j A_{i_j}\right)
                             -\sum_i n_i H(A_i)\right]=H(Q) .\quad}  \tag{4}
$$
Here the infimum permits any finite list of auxiliary sites and all nonzero auxiliary tensors there, with dimensions padded as needed. This is (2) after reading the column from the indicated name. The same proof allows extra terms or projections in the original branch, provided the resulting tensor is nonzero and the label is still recorded.

For comparison with the supporting form argument, imagine putting the auxiliary configuration at a very small positive scale inside the region where the full column can be read. In the original calculation the contribution of the auxiliary product is exactly its separate value at that scale. Indeed its order can be restored at every auxiliary site. Varying the scale a little gives exactly the separate value as the derivative in the dilation direction. In the displacement alone the auxiliary legs and the row are allowed to meet at $z$. A column-dependent invertible change on the auxiliary legs at that site is covered by (4), with the original vector row fixed. Thus the subtraction in the supporting form cannot improve the shared-column bound by this operation. A conditional change on one end of an auxiliary wire is allowed. A common invertible change of coordinates on the whole output is also harmless, but a column-dependent map mixing the original vector row with an auxiliary leg is outside (4). The conclusion is pointwise before the limits in height and word length.

In particular the extra geometric cost in [24g](the-full-vector-cost-at-prescribed-counts.md) persists under this optimization. Equation (1) applies also to the permutation product in [24t (1)](permuting-products-in-the-mixed-determinant.md), where $g$ is a basis label at just one site. It does not evaluate that product.

## 4. A strict saving with two separate names

The conclusion of (4) can fail even with **all** the words of specified counts, product columns, and integral basis changes. Take four columns of value $1$, indexed by pairs of bits $(a,b)$. Keep $a$ at $x$ and $b$ at $y$, with $\ell=|x-y|>0$. Use length five and take counts
$$
          n_{11}=n_{10}=n_{01}=1,\qquad n_{00}=2.
$$
Both name words are indexed by two-element subsets of $[5]$, the locations of their ones. Thus $Q$ is the ten-by-ten matrix with entry $1$ at $(X,Y)$ exactly when $|X\cap Y|=1$, and zero otherwise.

Give each column an auxiliary wire of size two between $x$ and $y$. For $11$ alone multiply the second coordinate of the wire by $-1$ at $x$. Each wire has value $\ell\log 2$. Nevertheless the new tensor $Q'$ satisfies
$$
                    H(Q')-5\ell\log 2
                       =H(Q)-\ell\log(8/7).                         \tag{5}
$$
In particular the test even allows all columns of the original matrix to be equal.

**Proof.** Split both sides according to the five wire indices, written as signs $s\in\{1,-1\}^5$. The matrix is block diagonal. In block $s$ the nonzero entry at $(X,Y)$ is $s_j$ for $X\cap Y=\{j\}$. Write $D$ for the five-by-ten incidence matrix of the two-element subsets. This block is
$$
         D^t\operatorname{diag}(s)D-
             \operatorname{diag}_{\{j,k\}}(s_j+s_k).
$$
For an element $u$ of its kernel put $w=Du$. We have
$$
                s_j w_j+s_k w_k=(s_j+s_k)u_{jk}.
$$
If both signs occur, the pairs of opposite signs force all $w_j$ equal to some $c$. On pairs of equal signs we get $u_{jk}=c$. Put $p=\#\{j:s_j=1\}$ and $q=5-p$. Summing the mixed entries by their positive endpoints gives $p(2-p)c$, and by their negative endpoints $q(2-q)c$. Since $p+q=5$ and $p\ne q$, these agree only for $c=0$. The kernel consists exactly of arrays on the mixed pairs with all row and column sums zero, of dimension $(p-1)(q-1)$. For a constant sign the equations give $2u_{jk}=w_j+w_k$, hence $2w_j=3w_j+\sum_k w_k$ and again $w=0$, so $u=0$.

Thus $Q$ has rank ten. The twelve sign words with $p=0,1,4,5$ give rank ten and the other twenty give rank eight. The rank of $Q'$ is $280$. Two-site value is distance times log rank, which proves (5). The strict saving adds on independent repeats with counts fixed separately in each block. This calculation alone gives no uniform rate when one uses a single count constraint over a growing length.

## 5. A local version

For an ordinary local price $P$ use (1) with local forward and backward maps integral on their respective ambient local lattices and inverse on the branch supports. A map invertible only on its abstract raw image is not enough; multiplication by a uniformizer, for example, has no integral ambient inverse on the original line. Suppose that the function
$$
                t\longmapsto P(A\text{ at }c+t(w-c))
$$
is affine on $[0,1]$. Then both bounds of (1) hold with $P$ in place of $H$. Indeed in the proof $f(0)=P(T)+P(A\text{ at }c)$ and the slope lower bound is the slope of this affine function. Translation invariance makes the choice of $c$ immaterial. In particular this applies to independent wires and to the finite abelian subgroup tensors of [5a §3](complementary-rows-on-the-physical-labels.md#3-local-values-of-the-masks). Equation (2) has the same local version when the inserted product satisfies this condition.

If all changes are at one auxiliary point, no scaling hypothesis is needed. With an extra short segment as in §1, translate the whole auxiliary configuration so that the affected site starts at the midpoint and travels linearly to its specified position. The product value is then constant by translation invariance. The cost of the temporary control at the affected site is again $O(t^2)$, proving the result. Without either hypothesis the scaling argument supplies the initial right slope of the local value in place of its full increment. We have not used homogeneity of a local functional.

## Exact finite replay

The [standalone checker](../../computations/support/conditional-factors-in-a-geometric-displacement.js) and its [expected output](../../computations/support/conditional-factors-in-a-geometric-displacement-output.json) compute the rational ranks of all 32 blocks in §4 by exact integer row operations. They do not compute local prime prices or the unrestricted determinant.
