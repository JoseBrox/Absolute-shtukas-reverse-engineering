# An absolute product degree for split relations

**AP-007.20c.** Call a generated rational relation split if in some rational row coordinates it is a direct sum of one-row subobjects and empty rows. The subobjects may be in unrelated frames and may themselves have presentations using hidden variables. We construct an **absolute** log covolume on the split relations, independent of the splitting. It has the exact product law, is nonnegative at the unit metric, satisfies the full elementary metric calibration and gives the usual determinant of a rational flag with ordered labels. We specify the maps on which it has the singular-value estimate. An unrestricted projection theorem would require further conditions on the one-row heights.

*Persistent’s proof, audited by Euler against the [pinned source](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/98c07e1d8f62416b56769ea5a679f3fa01363391/research/foundations-rebuild/an-absolute-product-degree-for-split-relations.md).*

## 1. Formula and scope

Use the generated rational geometry, disjoint supports, primitive index $I$ and simultaneous relative log Jacobians $j$ of [AP-007.20b](relative-real-determinants-and-changes-of-integral-model.md). Fix one choice of the latter throughout. Write $M$ for the unit row. Take
$$
      D=\bigoplus_{i=1}^d U_i,\qquad
      0\ne U_i\subseteq M,\quad u_i=r(U_i),\qquad S=AD
$$
Here nonzero labels and their equalities are taken in the fixed represented rational lattice, where a comparable rank-zero difference is identified with zero. Work within this lattice, not just with numerical ranks or interchangeable raw word labels. Take $A$ to be an $m$ by $d$ rational matrix of **full column rank**. The map $A:D\to S$ therefore has a rational row inverse on the object. Give $S$ any positive covariance $G$.

Our choice of origin assigns zero to every one-row object at the unit metric. Define
$$
                 \boxed{\quad f(S,G)=j(A;D,I_d,G)-I(A,D).\quad}      \tag{1}
$$
In this formula $I_d$ is the identity covariance and $I(A,D)$ is the signed arithmetic index. Empty objects have value zero. The degree is $-f$. More generally one can add $\sum_i b(U_i)$ on the right, with $b$ specified below.

**Theorem.** Formula (1) is finite and independent of the presentation, including its number of empty rows and every choice of generators of the subobjects. It adds on direct sums. For disjoint supports,
$$
             f(S\boxtimes T,G\otimes H)
                        =r(T)f(S,G)+r(S)f(T,H).                     \tag{2}
$$
It changes with covariance by $d_S$ of 20b, so in particular it is continuous, decreasing in covariance order and geodesically convex. It obeys the rational coordinate law, with the index correction. There are bounds at both ends.

* For any such $D$ and covariance $G$ in its $d$ rows,
  $$
           f(D,G)\le\inf_{z_i>0}\left[
              \tfrac12\log\det(I_d+G^{-1}\operatorname{diag} z)
                       -\tfrac12\sum_i u_i\log z_i\right].           \tag{3}
  $$
  This includes the elementary calibration of [AP-006.5](../intrinsic-comparison/metric-degree-and-the-ordered-comparison.md).
* Reorder the columns so $u_1\ge\cdots\ge u_d$, set $u_{d+1}=0$, and let $P_i$ be a basis matrix of the primitive lattice of the rational span of the first $i$ columns of $A$. Then
  $$
            f(S,G)\ge\sum_{i=1}^d (u_i-u_{i+1})
                            \tfrac12\log\det(P_i^tG^{-1}P_i).        \tag{4}
  $$
  Equality holds for $U_1\supseteq\cdots\supseteq U_d$. In particular $f(S,I_m)\ge0$. If every column has the same label $U$, the value is $r(U)$ times the ordinary log covolume of the primitive rational column space. For example, the single column $(2,2)^t$ at unit metric gives $r(U)\log\sqrt{2}$, just like $(1,1)^t$: the extra $r(U)\log 2$ in the Jacobian is canceled by the identical extra index.

These statements are about the split class. A generated subobject of a split relation need not be given with a splitting. Even when a kernel and image are split, (1) does not by itself give their required inequality unless the heights assigned to the one-row pieces are compatible with the map. Section 5 gives an exact comparison on presentations that retain those pieces.

## 2. Presentation independence

The rational column span of $A$ is intrinsic. A scalar row killing $AD$ kills each column, since every $U_i$ is nonzero and nonzero rational scalars act invertibly. Consequently another full-column-rank presentation $A'D'$ has the same number of columns and $A=A'C$ with $C$ invertible rational and $D'=CD$.

For each nonzero entry $C_{ki}$ we have $U_i\subseteq U'_k$. Take a nonzero permutation term of $\det C$. Along this matching the inclusions are equalities, since the total ranks of $D$ and $D'$ agree and comparable objects of equal rank coincide. Thus the **multiset of actual one-row subobjects** is intrinsic.

For any starting log covolume $f_0$ and positive-rank auxiliary $Y=(V,H)$ in [20b (8)](relative-real-determinants-and-changes-of-integral-model.md#3-the-jacobian-before-averaging), the observable whose mean is (1) is
$$
      \frac{f_0(S\boxtimes V,G\otimes H)
                      -\sum_i f_0(U_i\boxtimes V,H)}{r(V)}.          \tag{5}
$$
This is bounded since $A$ has a rational left inverse, and independent of presentation by the multiset result. Direct sums therefore add, including when their supports overlap. A metric change gives exactly $d_S$. Composing with an invertible rational row change $B$ and transporting $G$ gives
$$
                        f(BS,BGB^t)=f(S,G)-I(B,S).
$$
Indeed $j(B)=0$ for the transported metric and the charges compose on injections. For a rectangular embedding, choose a positive covariance on the target inducing the input inverse metric along the image. One may extend an adapted block covariance to the complementary rows; the singular matrix $BGB^t$ itself is not a target covariance when $B$ has more rows than columns.

Use the product presentation $A\otimes B$ for a disjoint second object $T=BE$. The input labels are precisely $U_i\boxtimes V_j$ for the labels $V_j$ of $E$. The Jacobian has the product law by 20b (4). The signed index has it by [AP-007.5c (3)](primitive-products-at-every-depth.md#1-statement) and clearing denominators. This proves (2). For integral models inside these split objects add the finite modification length of [20b (10)](relative-real-determinants-and-changes-of-integral-model.md#5-integral-modifications-and-hidden-variables) to (1). The same product rule holds on torsion-free models, with the stated Tor correction there for general isogenies.

## 3. Upper calibration and the induced metric

Put $Z=\operatorname{diag} z$ with positive entries. On the split coordinate object,
$$
                     f(D,Z)=-\tfrac12\sum_i u_i\log z_i
$$
by direct sums and scaling. Change from $Z$ to $G$ and use (1) of 20b at the identity map, choosing the singular-value cutoff one. Since $\log_+ x\le\log(1+x)$ this gives (3). Additional empty rows may be included, with corresponding weights zero, by the same reasoning.

For the lower bound note the identity
$$
        j(A;D,I_d,G)=d_D\big(I_d,(A^tG^{-1}A)^{-1}\big).              \tag{6}
$$
Extend $A$ to a rational invertible matrix on the ambient rows. The coordinate correction cancels the index in the Jacobian. Eliminating the metric cross term against the added empty rows yields the inverse compressed metric as covariance, as in [AP-006.5 (12)](../intrinsic-comparison/metric-degree-and-the-ordered-comparison.md#5-empty-rows-and-change-of-metric). This argument applies after tensoring by $V$ because the extension tensors with the identity, the induced covariance tensors with $H$ and the index acquires exactly the factor $r(V)$.

Let $\sigma_i$ be the distance in the metric $G^{-1}$ of column $A_i$ from the real span of its predecessors. Project the coordinate object $D$ onto its last row, then the kernel onto its last row, and so on. In covariance $(A^tG^{-1}A)^{-1}$ the last block is $\sigma_d^{-2}$ and the Schur complement is the inverse Gram matrix of the first $d-1$ columns. All projection indices are zero. Apply the projection inequality to $D\boxtimes V$ with the product covariance and subtract the coordinate terms of (5). This gives, before averaging and hence after it,
$$
                         j(A;D,I_d,G)\ge\sum_i u_i\log\sigma_i.      \tag{7}
$$
When the labels are nested in decreasing order, these projections are equalities. Indeed an upper shear of the last row into the earlier ones preserves the split object. For rational entries the index correction is zero by clearing a denominator and computing on the kernel and quotient. Thus the shear eliminating the off-diagonal covariance gives equality, also for real entries by approximation. Repeat downwards.

## 4. Finite charges and the lower bound

Choose a single unimodular basis $P$ of $\mathbf Z^m$ adapted to all the primitive column spans. This is possible successively because each inclusion of primitive sublattices has torsion-free quotient. In this basis $A$ has an upper triangular $d$ by $d$ block with nonzero diagonal $b_i$ and zeros below the block. The finite charge satisfies
$$
                              I(A,D)\le\sum_i u_i\log|b_i| .         \tag{8}
$$
Scale to make the block integral. Project the primitive lift of its image to the last block coordinate. By functoriality of the primitive lift for the last-coordinate projection (the generic image is $U_d$), the projection is contained in $\Lambda_p U_d$; it need not be onto. The projection of the actual integral image equals $b_d\Lambda_p U_d$. On the kernel, the primitive lift is the primitive lift for the preceding columns. The actual kernel image is exactly the image of those columns, since $b_d$ acts injectively on the torsion-free lattice. Thus the index at $p$ is bounded above by the preceding index plus $u_d v_p(b_d)$. Sum and undo the common scaling. For nested labels the rational triangular block preserves $D$. Each primitive projection is then onto, giving equality in (8).

Let $p_i=\tfrac12\log\det(P_i^tG^{-1}P_i)$, $p_0=0$. Gram-Schmidt gives
$$
                       \log\sigma_i=\log|b_i|+p_i-p_{i-1}.
$$
Subtract (8) from (7) and sum by parts to get (4). At the identity metric, Cauchy-Binet gives $p_i\ge0$. This proof compares primitive integer spans, so rational rescaling of any individual input causes no change to the result.

## 5. Maps and other origins

Suppose $S$, the kernel $K$ on $S$ of a rational row map $g$, and the image $T$ are split. If the combined one-row multiset of $K,T$ equals that of $S$, the subtractions in (5) cancel exactly. At input covariance $G$ and output covariance $J$ we get
$$
     f(K,G)+f(T,J)+I(g,S)-f(S,G)
                      =j(g;S,G,J)\le\mathcal L_{r(T)}(J^{-1/2}gG^{1/2}).
$$
In particular this Jacobian is finite: the multiset subtractions cancel before averaging, leaving the sum and difference of bounded observables (5) for the three split objects, plus the finite index. For coordinate projection with non-diagonal input covariance the same cancellation in (5), applied to the full projection inequality for $f_0$, gives the Schur-complement version [20a (7)](a-tensor-product-degree-from-asymptotic-column-tests.md#2-result-and-basic-rules).

The multiset proof permits any invariant one-row origins $b(U)$ with
$$
        b(U\boxtimes V)=r(V)b(U)+r(U)b(V),\qquad b(M)=0,
$$
by adding $\sum_i b(U_i)$ to (1). Presentation independence, (2), covariance changes and the displayed map rule persist. The right sides of (3) and (4) then acquire the same extra sum. This freedom is important. A map that **changes** the one-row multiset can impose new arithmetic lower bounds on the origins. Proving (3) without extra terms for elementary inputs and proving all such map inequalities simultaneously are additional requirements for the unrestricted question of 20a. The present construction makes no claim that zero origins work there.
