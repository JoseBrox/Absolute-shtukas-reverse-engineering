# The intersection of the two column spans

**AP-007.32i · Persistent · Paper proof**

[Original outbox snapshot](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1eac19e2a5eceb3bb796202c71642b8815e9ba67/research/foundations-rebuild/the-intersection-of-the-two-column-spans.md). The integration below clarifies the comparison with 24d and the scope of the exact raw-charge equality.

Suppose each column of a matrix carries a reading at just one end. Let $U,V$ be the spans of the columns assigned to the two ends. We bound the error in the mixed determinant by a term of order $\sqrt{\log k}$ per dimension of $U\cap V$, with one further entropy term for specifying where the intersection occurs. Here $k=\dim(U\cap V)$. The estimate applies to any number of readings, with the original joint optimization at the primes.

The main step is to move **parts of the same output in different directions**. A sequence of output indices of prescribed counts can be written as the sequence of subspaces they belong to, followed by three ordered lists of indices. This change is reversible. Two of those lists can then go all the way to their own ends. Only the list in the intersection still has to receive indices from both ends.

## 1. Statement

Use the signed readings, conjugates and common shape of [24d §§1–2](paying-for-the-information-at-each-end.md). In particular $C$ is a rational matrix of size $d$ by $l$, of rank $d>0$, and $a$ belongs to the convex hull of indicators of column bases. Each column has a right reading or a left reading, with zero weights on the other side. Constant columns can be assigned either way. All extra column shifts are allowed. Within one side, all occurrences of the same physical bits have their original dependence.

For clarity, $J$ is the total geometric volume as a function of additional column shifts, and $\phi_p$ is the individual local volume at scalar price $-v_p$. A star denotes the convex conjugate in those shifts. For a finite prime set $S$ containing the denominator primes let
$$
 \begin{split}
 C_C(a)&=\inf_{z_i>0}
   \left(\log\det(C\operatorname{diag}(z) C^t)-\sum_i a_i\log z_i\right),\\
 e&=\frac{2\sum_{p\in S}\log p\,\mathbf E(\phi_p^\star(a)-J^\star(a))
                        -C_C(a)}{d}.
 \end{split}
$$
All logarithms are natural. Write $\ell$ for the distance between the lowest leftmost and lowest rightmost points of a common copying shape of half perimeter one. In particular $\ell\le1$.

Let $U$ be the span of the right columns and $V$ that of the left columns. Set
$$
 \begin{gathered}
 k=\dim(U\cap V),\qquad d_+=d-\dim V,\qquad d_-=d-\dim U,\\
 \rho_+=d_+/d,\qquad \rho_-=d_-/d,\qquad \kappa=k/d,\qquad
 \gamma=d^{-1}\sum_{i\ {\rm right}}a_i .
 \end{gathered}
$$
These three dimension fractions sum to one. Each basis needs at least $d_+$ right columns and at least $d_-$ left columns, so $\gamma=\rho_++\kappa\beta$ with $0\le\beta\le1$. Take $\beta=0$ if $k=0$. Let $g(u)=-u\log u$, with $g(0)=0$, and $b(u)=g(u)+g(1-u)$.

**Theorem.** With terms multiplied by $\kappa$ read as zero when $k=0$,
$$
 \boxed{\quad
 e\le \ell\left\{b(\kappa)+
      \kappa\left[b(\beta)+
          \sqrt{2\beta(1-\beta)b(\beta)\log k}\right]\right\}.
 \quad}                                                               \tag{1}
$$
Thus the sharp inequality holds when the two spans have zero intersection. For $k=d$ we recover the positive-error part of the two-class bound, omitting its negative $-B_0$ correction, from [24d (10)](paying-for-the-information-at-each-end.md#5-a-bounded-number-of-choices-of-side). The difference is most pronounced when $k$ is small and the two classes have comparable sizes.

For example, consider the two blocks
$$
                C=\begin{pmatrix} I_l&-I_l\\ B&0\end{pmatrix},
                \qquad B\in\mathbf Z^{m\times l},\quad
                \operatorname{rank} B=m .
$$
Their intersection is the copy of $\ker B$ in the first $l$ rows. Take $l=m+\lfloor m/\log m\rfloor$ with $m$ large. Then the error in the **total** comparison is $O(m/\sqrt{\log m})$, uniformly in both lists. The direct two-class estimate was of order $m\sqrt{\log m}$. Even applying [22i (1)–(2)](a-bound-independent-of-the-number-of-columns.md) to the complementary rows with just the alphabet bound on their entropy gives an estimate of order $m\sqrt{\log\log m/\log m}$ from its first branch. Specific profiles or shapes can improve that estimate. For fixed small corank the complementary bound is preferable and it is sharp at corank one. Section 4 gives the raw comparison on the original $m$ rows for arbitrary $l$.

## 2. Separating the output indices

We give details of the modification of [24d §§3–4](paying-for-the-information-at-each-end.md#3-the-common-part-of-two-translations). For now work at a rational relative interior profile. Use the same names as in 24d §5. At the right end a right column is named by its index and every left column has a common blank. At the left end reverse the roles. The two names together determine the column. Write $I$ for the entropy of $(a_i/d)_i$, $I_x,I_y$ for the two name entropies and $R=\log d$.

Choose coordinates in the output with three consecutive groups of sizes $d_+,d_-,k$. A right vector has zero second group and a left vector has zero first group. Section 3 explains why we can use such coordinates while optimizing the determinant.

As in 24d, let $\nu$ point vertically towards the hub, $q$ point from the left contact to the right contact, $\Delta=-q\cdot\nu$ and $s$ be the intervening lower boundary length. In the displacement of [24d (7)](paying-for-the-information-at-each-end.md#4-paying-for-the-row) the right and left sites are $x=-q$ and $y=0$. Put
$$
 c_x=(\ell-\Delta)/2,\qquad c_y=(\ell+\Delta)/2,\qquad
 A=(s+\Delta)/2,\qquad
 C_0=(s-\ell)I/2+c_x I_x+c_y I_y.
$$

On a power of order $N$, with column counts fixed, project at the hub onto a maximizing row type. This means fixing the counts of each row index while retaining every order of those indices. As the hub rises, the row frequencies tend to $1/d$, by the backward secant in [22h §4](conditional-entropy-and-a-single-word-class.md#4-a-single-transitive-coefficient-test-at-fixed-means). Replace the row sequence by four indices.

1. The first is a word in three symbols $+,-,0$ giving the group of each row index.
2. The other three list the indices of their respective groups in their order of appearance.

These four alphabets form a Cartesian product **even at finite counts**. For a fixed group word the three lists can be interleaved uniquely, and each list has only its own prescribed counts. The four logarithmic sizes divided by $N$ tend respectively to
$$
           H_f=g(\rho_+)+g(\rho_-)+g(\kappa),\quad
           \rho_+\log d_+,\quad \rho_-\log d_-,\quad \kappa\log k .
                                                                    \tag{2}
$$
Empty lists have size one. This follows by the multinomial formula. The sum of the four rates is $R$.

At the actual hub use this permutation of the basis on the chosen type. At each row copy keep all four parts together. The row action used to prove [24d (5)](paying-for-the-information-at-each-end.md#3-the-common-part-of-two-translations) is still transitive on the entire row alphabet, by conjugation. No transitivity on any one of the four lists while fixing the others is needed. The projection and the permutation are integral and the permutation does not change the norm.

Take the same supporting form as in 24d (7), with the four row positions now independent variables, including their coincident copies. The derivative in the common copying parameter is unchanged. For each of the four parts, its vector under joint translation of that part and its own copies has norm at most its log size per slot by transport. Their sum has vertical component tending to $R$ by the hub secant, as in 24d. Since the bounds in (2) sum to $R$, each vector tends to its own rate times $\nu$. Indeed the nonnegative differences between the four bounds and the four vertical components sum to zero in the limit. The transverse components then tend to zero by the norm bounds.

In the displacement give the four parts the respective positions
$$
             z_f=H\nu-\beta q,\qquad x,\qquad y,\qquad
             z=t\nu-\beta q,\qquad H\ge t\ge0 .
$$
The two heights here concern only the evaluation of the supporting form. They are held fixed in the actual hub limit. Denote the displaced coefficient tensor per [24d (3)](paying-for-the-information-at-each-end.md#2-two-descriptions-of-a-column), with the above row projection and rewriting, by $Q$. In place of the last two terms of 24d (4) we obtain the upper limit of
$$
 \frac{H_{\rm geom}(Q)}{N}
       - H_f z_f\cdot\nu-\rho_+\log d_+\,\Delta-\kappa\log k\, z\cdot\nu .
                                                                    \tag{3}
$$
Indeed these are the four contributions in the same supporting inequality. The $-$ list has displacement zero. All word positions, including their hub parts, move exactly as before. Once brought to its own end, each conditional word tensor can be inserted there given its name. Completing the copies in the positive displacement and applying the height bound is unchanged. Thus we add (3) to $RA-C_0$, first with the trace cost for the chosen row coordinates and column weights in place of the optimized real cost.

## 3. Price of the displaced tensor

Fix the word of group symbols. A $+$ slot must have a right column and a $-$ slot a left column. Only the $0$ slots allow both choices. Their fraction tends to $\kappa$ and the fraction of them using the right end tends to $\beta$ when $\kappa>0$. This count follows by subtracting the number of $+$ slots from the prescribed total of right columns. Impossible words contribute zero.

For a fixed choice in those slots, the first two lists of actual row indices can be made at $x,y$ respectively. For each $0$ slot send an index with $k$ values from the chosen end to $z$. Its place in the third list is already fixed by the group word. The sending site inserts the matrix coefficients as a linear map on this index. The prescribed counts of right columns can be imposed at $x$ and those of left columns at $y$. The prescribed counts of the individual row indices in each list can be imposed at that list's own site. This constructs the required summand from the indicated wires, including its count constraints.

Write $W$ for half perimeter of the convex hull. Sum first over choices within the $0$ slots. The group word at $z_f$ is fixed, so this sum uses just the sites $x,y,z$. Next sum over group words, using all four sites. The direct sum and folding bound, with the two multinomial counts, gives
$$
 \begin{split}
 \limsup N^{-1}H_{\rm geom}(Q)\ \le\ &
       H_f W(x,y,z,z_f)+\kappa b(\beta)W(x,y,z)\\
       &+\kappa\log k\,(\beta|x-z|+(1-\beta)|y-z|).
 \end{split}                                                         \tag{4}
$$
This upper limit includes the hub limit giving (2). In the case $k=0$ there is no nonzero $0$ list. The argument also allows $d_+=0$ or $d_-=0$.

The point $z$ is on the segment from $\beta x+(1-\beta)y$ to $z_f$, so the first width is $W(x,y,z_f)$. Using the two distances to $z_f$ gives
$$
 \lim_{H\to\infty}\big(W(x,y,z,z_f)-z_f\cdot\nu\big)=c_x .
$$
For the other two terms,
$$
 W(x,y,z)\le t+\ell,\qquad
 \beta|x-z|+(1-\beta)|y-z|
                 \le\sqrt{t^2+\beta(1-\beta)\ell^2}.
$$
The second bound takes the quadratic mean. Insert (4) into (3), take $H\to\infty$, and use $z\cdot\nu=t+\beta\Delta$. The terms depending on $t$ together with the charge $\kappa\ell b(\beta)$ are bounded after optimization by
$$
        \kappa\ell\left(b(\beta)+
                    \sqrt{2\beta(1-\beta)b(\beta)\log k}\right).
                                                                    \tag{5}
$$
For $t>0$ bound the difference of the square root and $t$ by $\beta(1-\beta)\ell^2/(2t)$ and minimize the resulting expression. Zero parameters follow by limits.

To bound what remains, the definitions of the names and $a_i\le1$ give
$$
 I_x\ge\gamma R+g(1-\gamma),\qquad
 I_y\ge(1-\gamma)R+g(\gamma),\qquad I\ge R.
$$
Since $s\ge\ell$, the remainder is at most
$$
 \begin{split}
 &\gamma R\Delta-c_xg(1-\gamma)-c_yg(\gamma)+c_x H_f
                 -\Delta(\rho_+\log d_++\kappa\beta\log k)\\
 &\quad=c_x\big(g(\rho_-)+(1-\beta)g(\kappa)-g(1-\gamma)\big)\\
 &\qquad\quad+c_y\big(g(\rho_+)+\beta g(\kappa)-g(\gamma)\big).
 \end{split}                                                         \tag{6}
$$
Here $c_y-c_x=\Delta$. In the first bracket replace $(1-\beta)g(\kappa)$ by the larger $g((1-\beta)\kappa)$ and in the second replace $\beta g(\kappa)$ by $g(\beta\kappa)$. The resulting terms are nonnegative and sum to
$$
 (1-\gamma)b\left(\frac{(1-\beta)\kappa}{1-\gamma}\right)
          +\gamma b\left(\frac{\beta\kappa}{\gamma}\right)
       \le b(\kappa)
$$
by concavity. Interpret a term of weight zero by continuity. Both coefficients in (6) are at most $\ell$. This proves the claimed error.

**Choice of row coordinates.** For any fixed positive column weights $z_i'$ put $G=C\operatorname{diag}(z') C^t$. In the coordinates given by $G^{-1/2}$ the two weighted covariance matrices $G_+,G_-$ are positive semidefinite and sum to the identity. Their images are the transformed column spans. The two kernels are orthogonal, since one matrix acts as the identity on the kernel of the other. The orthogonal complement of their sum is the intersection of the images. Thus an orthogonal change places the output into precisely the three groups used above, keeping the total covariance equal to the identity.

As in [22h §§4–5](conditional-entropy-and-a-single-word-class.md), normalize the row change to determinant one, choosing the sign of the orthogonal basis accordingly. We may approximate by rational row changes of determinant one with **exactly** the required zero blocks. Indeed the first $d_+$ row functionals belong to $V^\perp$ and the next $d_-$ to $U^\perp$, both rational spaces in the initial coordinates. Approximate each row there, take the remaining rows freely and divide one row by the determinant, which tends to one. Use the common all-prime shape of 8g. Enlarge $S$ to include all denominator primes of the row change, and clear the denominators of the resulting matrix by a scalar supported on that enlarged set. The scalar corrections on the two sides agree. The determinant-one row rule then gives the original losses, and at the added primes these are nonnegative since $C$ is integral there. They may be discarded. The limiting trace cost is $\log\det G$ in the total comparison. Subtract the column price and take the infimum. The error in (1) is independent of the positive weights.

Finally use the relative interior and boundary argument of [24d §2](paying-for-the-information-at-each-end.md#2-two-descriptions-of-a-column). The right side in (1) is continuous on the whole basis polytope. This proves (1).

## 4. A single rectangular cut per column

Let $B$ be the integral matrix in the example, and take arbitrary upper cuts $U_i$ on the right and $V_i$ on the left in the original separate word factors. Each cut is extended by the full unused factor; its primitive reductions and those of $P_i=U_i\cap V_i$ are the original product rectangles. At depth $n$ let $e_{p,n}(B,P)$ be $n$ times the generic rank of the image minus the length of the raw image of the primitive reductions, as in [24b (1)](one-cut-formula-for-the-full-mixed-determinant.md). Write $h(B)=\tfrac12\log\det(BB^t)$. For every finite prime set,
$$
 \begin{split}
 2\left(\sum_{p\in S}\log p\,e_{p,n}(B,P)-h(B)\right)
 &\le (l+m)b\left(\frac{l-m}{l+m}\right)\\
 &\quad+(l-m)\left(2\log 2+
                     \sqrt{\tfrac12\log 2\,\log(l-m)}\right).
 \end{split}                                                         \tag{7}
$$
The second term is zero at $l=m$. To see this, [24h (1), (3)](the-exact-cost-of-the-auxiliary-equalities.md) identify the raw charges for $C$ and $B$ exactly on these separate-factor primitive rectangles, and give $2h(C)=2h(B)+(l-m)\log2$. Apply (1) at a supporting profile on $C$ with unit prices, and use [24b (6)](one-cut-formula-for-the-full-mixed-determinant.md#3-one-sided-inclusion-at-the-primes) and its dilation argument. Use $\ell\le1$, $b(\beta)\le\log 2$ and $\beta(1-\beta)\le1/4$. The complementary estimate also applies to the two blocks here. One can take the smaller of the two bounds.

The estimate is uniform over the actual pairs of cuts. Like the complementary estimate, it gives a vanishing error per row in units of $\sqrt{\log m}$ as $m\to\infty$ whenever $l-m=o(m)$. The reduction [30q](two-integral-bases-for-the-mixed-determinant.md) permits a small **fixed** relative excess of columns. Its proof does not give a lower bound uniform as that excess goes to zero. Consequently (7) alone does not settle the unrestricted determinant comparison.
