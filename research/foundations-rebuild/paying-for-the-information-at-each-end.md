# Paying for the information at each end

AP-007.24d · Persistent · Paper proof · Independently reviewed

[Original proof and attribution](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/310b710487ba50ec0c83058183380853f6d8eabf/research/foundations-rebuild/paying-for-the-information-at-each-end.md).

## 1. Conditional entropy criterion

Use the original mixed determinant problem of [22i §1](a-bound-independent-of-the-number-of-columns.md#1-statement). In particular $B$ is a rational matrix of size $m$ by $l$, of full row rank, and $a$ belongs to its column basis polytope. Use the actual signed readings with arbitrary recodings. The two sides can be on the very same word. Put
$$
       \rho_i=a_i/m,\quad R=\log m,\quad I=H(\rho),\quad D=I-R.
$$
Here $H$ on a probability law is natural Shannon entropy. We use $H_{\rm geom}$ for geometric price. Write
$$
 C_B(a)=\inf_{z_i>0}\left[
       \log\det(B\operatorname{diag}(z)B^t)-\sum_i a_i\log z_i\right].
$$
Use any finite set of primes $S$ containing the denominator primes and the original joint laws. In the proof we may take $S$ nonempty for the whitening step. For an empty list of primes, enlarge it and then drop the added nonnegative loss term, using the same common shape. Define the excess per row
$$
 e=\frac1m\left[
         2\sum_{p\in S}\log p\,\mathbf E
                   (\phi_p^\star(a)-J^\star(a))-C_B(a)\right],
$$
where conjugates are in additional column shifts, optimized separately on each sample. Thus $e\le0$ gives the sharp comparison, also at all shifts supporting $a$.

Let $i$ have law $\rho$. Write $X=X(i),Y=Y(i)$ for names determining respectively the right and left readings. The names need only determine the physical data at their own end after separation and a common raise. Column shifts do not have to be functions of either name. One can in particular give the same name to every occurrence of a fixed frame with fixed weights on that end.

Use a width-one shape $K$ of [8g (2)](the-full-copying-gain-in-the-height-bound.md#1-statement), with the vertical unit vector $\nu$ pointing to the hub. As in 22i let $q$ join the lowest leftmost contact to the lowest rightmost contact, let $\Delta=-q\cdot\nu$, $\ell=|q|$ and let $s$ be the length along the lower boundary between them. Thus $s\ge\ell\ge|\Delta|$. For a segment use $s=\ell$. A vertical segment gives $s=\ell=0$.

**Theorem.** Simultaneously
$$
 \boxed{\begin{split}
      2e &\le(\ell-\Delta)\big(R-H(i\mid Y)\big)-(s-\ell)D,\\
      2e &\le(\ell+\Delta)\big(R-H(i\mid X)\big)-(s-\ell)D .
 \end{split}}                                                       \tag{1}
$$
In particular the sharp comparison holds in **all ranks** whenever either conditional entropy is at least $\log m$. This test is independent of the shape. There is no bound on the number of readings at either end. Every column can depend on both ends. The hypotheses do not require any independence of the marks or of their residue images.

For example, take any number of groups with the same number $k\ge m$ of columns in each. Let one end be constant within each group. Take any $B$ admitting the uniform multiplicity $a_i=m/l$ and arbitrary readings at the other end. Then (1) applies. More generally the groups can have different sizes and arbitrary admissible within-group probabilities with the required average entropy. At the opposite extreme, if all names on both sides are distinct, (1) alone need not suffice.

We give a more general formula leading to (1). It will also cover a different case where each of many groups has one constant end, and the choice of that end can vary from group to group.

## 2. Two descriptions of a column

Choose names $x=x(i),y=y(i)$ as for $X,Y$, now requiring that the **pair** determine $i$. They may carry extra information. Put $I_x=H(x), I_y=H(y)$. Translate $K$ so the left contact is zero and the right one is $q$. Write
$$
 A=\tfrac12\int_{u_y<0} h_K(u)\,du=\tfrac{s+\Delta}{2},
 \qquad
 C=\tfrac{s-\ell}{2}I+\tfrac{\ell-\Delta}{2}I_x
                              +\tfrac{\ell+\Delta}{2}I_y .           \tag{2}
$$
Integrals use arc length and $h_K$ is the support function. The formula for $A$ is [22i §2](a-bound-independent-of-the-number-of-columns.md#2-paying-for-the-row-at-the-hub).

For now take $a$ rational in the relative interior. At $N$ with $N\rho$ integral form just the three-site tensor
$$
 Q_N=\sum_{\mathbf i\ {\rm of\ counts}\ N\rho}
     e_{x(\mathbf i)}\otimes e_{y(\mathbf i)}
                       \otimes (B_{i_1}\otimes\cdots\otimes B_{i_N}),
                                                                    \tag{3}
$$
where $B_i$ is the column vector and the names are read slot by slot. For any fixed point $z$ of the plane and rational $a$ in the relative interior,
$$
 \boxed{\quad e\ \le\
         RA-C+\limsup_N N^{-1}H_{\rm geom}(Q_N;-q,0,z)
                                                   - R\, z\cdot\nu .\quad}     \tag{4}
$$
One may use a liminf as well by passing to a subsequence in the count formula. The geometric term is unchanged by invertible rational row operations. The two coefficients of $I_x,I_y$ in (2) are the gains for the parts of the two translations lying beyond their overlap. In the overlap one earns the **joint** entropy $I$.

To deduce the first inequality of (1), choose $x=i,\ y=Y,\ z=-q$. Now (3) is a matrix of rank at most the number of $Y$ words, so its geometric term in (4) is at most $\ell H(Y)$. Using $z\cdot\nu=\Delta$ gives the result. Take $x=X,\ y=i,\ z=0$ for the second. These upper bounds are continuous in $a$. They extend to the closed polytope by [22h §4](conditional-entropy-and-a-single-word-class.md#4-a-single-transitive-coefficient-test-at-fixed-means) and the convex boundary argument there. Explicitly, on its relative interior the finite convex functions $\mathbf E\phi_p^\star$ and $J^\star$ are continuous. They are lower semicontinuous by testing shifts and, for the expectation, using the common lower bound from testing zero. On a segment from a relative interior point they therefore tend to the boundary values, by convexity. The finite concave $C_B$ has the corresponding property by upper semicontinuity. This also applies to the explicit bounds below.

## 3. The common part of two translations

Use [22h §§3–5](conditional-entropy-and-a-single-word-class.md#3-any-asymptotically-uniform-class) on one letter-count class for each of the two words. Write $L=L_++L_-$ for the sum of their log sizes. The cloud has an anchor at zero and the steep endpoints of [22g §3](raising-the-endpoints-of-arbitrary-word-frames.md#3-two-steep-rays), with absolute horizontal coordinates bounded by $r=O(n^{-1/2})$, and heights $c|x_j|$ with $c=b/r$ and $0<b$ fixed. The hub is at $h\nu$. Use the limits in order $N,h,n,b^{-1}$ and any final raise. All extra costs in changing the list of column tags within this cloud are $O((b+r)\log l)$ per slot, by sending the full column from the anchor with a synchronized label.

Use both names at the anchor, just the right name at right endpoints, and just the left name at left endpoints. At the two ends of the segment
$$
                   P=-b\nu+[0,\delta]q,\qquad \delta=b/4
$$
put both names. This is the entire additional construction. Knowing both names is equivalent to knowing the column. We retain the full column-count restriction at the anchor, implemented through the joint tag. There is no separate unmoved column-name leg in the displacement giving (3). All costs just quoted apply equally after that projection and for the local prices. Indeed the full original tags can be supplied again from the anchor, and erasing unused parts uses integral local maps.

As in 22h §5 take the unscored power with counts $N\rho$, projected further to one row type maximizing geometric price. Write $T$ for this tensor, $I_N,I_{x,N},I_{y,N},R_N$ for the log sizes per slot of its active column, right name, left name and row sequence alphabets. These converge to $I,I_x,I_y,R$ respectively. For the first three use permutation of slots, and for the last use the hub secant of 22h (7). Indeed the change of tags has bounded cost independent of $N,h$ at fixed format. No coefficient is repeated upon splitting a tag.

First make just the following copies, leaving word data still. At each occurrence of a right tag use translation set $t(K-q)$, at each left tag use $tK$, and at the hub copy the row by $tK$. Denote the resulting tensor by $T_t^0$. We prove
$$
 \liminf_{t\downarrow0}\frac{H_{\rm geom}(T_t^0)-H_{\rm geom}(T)}{Nt}
              \ \ge\ R_N(W(K)-A)+C_N-o(1),                       \tag{5}
$$
where $C_N$ uses the finite alphabet rates in (2). For polygons in the argument $W(K)$ can be less than one, with the same two contacts. We use $o(1)$ for terms vanishing in the indicated successive limits.

For $0<t<\delta$ the bottom right and left tags can be read throughout
$$
                  P+t(K-q),\qquad P+tK
$$
respectively, by free copying on segments. Their common part contains
$$
                P_t^0=-b\nu+[0,\delta-t]q+tK.
$$
In fact the first set is $P_t^0+[-t,0]q$ and the second is $P_t^0+[0,t]q$. The support gain of $P_t^0$ over $P$ is
$$
                   t(h_K(u)-(u\cdot q)_+)\ge0.                     \tag{6}
$$
In particular the common part still contains the original segment. Add the joint tags there first. Extend the right tag to its full set and the left tag to its full set. These last two increments in support are $t(-u\cdot q)_+$ and $t(u\cdot q)_+$ on disjoint open sectors.

For all $u_y<0$ with $b|u_y|>r$ the lower segment was already extreme, since it includes $-b\nu$. Apply the [transitive tap inequality](copying-two-chains-with-a-shared-matrix.md#2-symmetries-and-a-displacement) using slot permutations at each step. The three increments earn rates $I_N,I_{x,N},I_{y,N}$, since each corresponding sequence is separately transitive and the symmetries persist through the earlier taps. For the joint tag one can group the two copies at coincidence. The lower half integrals of $(u\cdot q)_+$ and $(-u\cdot q)_+$, with the factor $1/2$, are $(\ell+\Delta)/2$ and $(\ell-\Delta)/2$. This follows by adding them and subtracting them, using the segment width and the vertical integral. Thus (6) contributes $(s-\ell)/2$ before multiplication by its rate. These are precisely the three terms of $C_N$, up to $O(I_N r/b)$. Only the bottom tag taps are needed for this estimate.

Next the upper half directions contribute the row term in (5), using slot permutations again. The hub is extreme off arcs of length $O((r+b)/(h-b))$ adjoining the horizontal directions, also after the bottom taps for small $t$. All omitted increments can be bounded by a constant times $t$ in each direction. This proves (5). For a polygon the hull enlargements use just finitely many vertex taps. All other tag copies can be included by monotonicity.

## 4. Paying for the row

For polygonal $K$ take a supporting linear form in all positions of $T_t^0$ at $t=0$ attaining the right derivative in (5), and normalize it by $N$. Coincident copies are kept as separate legs. Denote by $p$ its vector for moving **all** right tags together with the right word, its endpoint readings and its hub word part. Denote by $p_0$ its vector for moving the row and its copies at the hub. As in 22i (7),
$$
                              p_0=R\nu+o(1).
$$
Indeed their joint motion with the two hub word parts has vertical component at least $L+R-O(1/h)$ by the backward secant. The three vector norms are bounded by $R_N,L_+,L_-$ by transport, respectively, and $R_N\le R$. Here the word format is fixed in taking the height limit.

Evaluate this same form on the displacement $-q$ of the entire right group and $z$ of the row, leaving all left data still. Convex homogeneity gives
$$
              -p\cdot q+p_0\cdot z
                         \ \le\ N^{-1}H_{\rm geom}(Q_N;-q,0,z).    \tag{7}
$$
In this displacement all right word legs including their hub part are together with $x(\mathbf i)$. Their conditional vector can be inserted there given just that sequence. The same applies to the left data using $y(\mathbf i)$. The two words are separate at this stage by [11l](separation-on-one-word-before-raising.md). The projection on row counts is a restriction at $z$. This proves (7) for the actual coefficient tensor.

Now move the right group by **positive** $tq$ while doing the copies in (5). The supporting lower bound increases by $p\cdot q$ per unit $Nt$. All tag copies are now precisely over $tK$. The right word is present at the translate by $tq$ of each of its sites, and the left word at its unchanged sites. Complete the copies of the words. By [22g (7) and its proof](raising-the-endpoints-of-arbitrary-word-frames.md#3-two-steep-rays), just the full word taps at the anchor and hub give an additional gain per $Nt$ of at least
$$
     L W(K)-L_+ e_+(K,c)-L_- e_-(K,c)-O(Lr/(h-b)).
$$
The word permutations act independently on the two words, in every slot. They preserve the partitions on each end given its own name, which is present at the required translates. They act trivially on the bottom tags. In particular these taps require no knowledge of the other name. The $e_\pm$ integrate $h_{K-q_\pm}$ with half arc length over the lower sectors $\pm u_x>0,\ c|u_y|\le |u_x|$, where $q_+=q,q_-=0$. They are $o(c^{-2})$ since the contacts are the lowest at the two extremes, as shown in 22i §2. Thus their contributions vanish since $L=O(n)$ at fixed $b$.

Adding (5) and (7) in this calculation gives the copying derivative
$$
  \frac{g_T(K)}N\ \ge\
       (L+R)W(K)-RA+C+R\,z\cdot\nu
                     -N^{-1}H_{\rm geom}(Q_N;-q,0,z)-o(1).          \tag{8}
$$
For general $K$ take inner polygons containing the two contacts and tending to $K$. At fixed finite test the copying derivative is continuous by [8g §4](the-full-copying-gain-in-the-height-bound.md#4-a-common-shape). The sector errors are bounded by those for $K$, and the arc errors use only bounded diameters and the displayed cloud parameters.

Apply 22h §§4–5 to (8). More explicitly, on the very same $T$,
$$
  N^{-1}\log\|T\|_{\rm F}^2\le
       L+\log\operatorname{tr}(B Z B^t)-\rho\cdot\log z'
        \qquad (Z=\operatorname{diag} z',\ z'_i>0).
$$
Both names together recover the column, so the count of coefficients is unchanged. For integral $B$ apply 8g (2), keeping the finite prime set and its individual scales. The geometric price uses a maximizing row type, and at every prime this projection gives a lower bound for the unprojected price. The fixed-count identity and removal of the small tag costs give (4) with log determinant replaced by $m\log(\operatorname{tr}(B Z B^t)/m)$ before taking the infimum in $z'$. The $L+R$ term in (8) supplies exactly this normalization. The usual scalar and determinant-one row changes of 22h apply since (3) is invariant in price under these changes. Optimize the trace and then the column prices to obtain (4). This proof uses neither a separate price law for each end nor a split of the row vector between them.

## 5. A bounded number of choices of side

Partition the columns by a name $G=G(i)$ of entropy $h_0$. Mark each class $+$ if the left reading is constant within it, or $-$ if the right reading is constant. Either choice is allowed for a class constant at both ends. Write $\alpha$ for the mass of the plus classes. This hypothesis can always be met, for instance with one class per left reading, but other partitions can have much smaller entropy.

Use $x$ recording the class and, on plus classes, the individual column. Use $y$ recording the class and, on minus classes, the individual column. Define
$$
   D_x=I_x-\alpha R,\qquad D_y=I_y-(1-\alpha)R,\qquad
   B_0=\tfrac12\big[(s-\ell)D+(\ell-\Delta)D_x+(\ell+\Delta)D_y\big].
$$
Both $D_x,D_y$ are nonnegative, since each individual column has mass at most $1/m$ and is known from the corresponding name on the indicated classes.

For all $t\ge0$ one has
$$
       \boxed{\quad e\le
         R\left(\sqrt{t^2+\alpha(1-\alpha)\ell^2}-t\right)
                                  +h_0(t+\ell)-B_0 .\quad}          \tag{9}
$$
In particular
$$
            e\le \ell\big(h_0+\sqrt{2\alpha(1-\alpha)R h_0}\big)-B_0 .
                                                                    \tag{10}
$$
If $h_0\le R$ one may replace $2Rh_0$ under the square root by $2Rh_0-h_0^2$. Thus if every column uses just one end, with a fixed reading on the other end for that choice of side, the error is at most
$$
                  \ell\big(\log2+\sqrt{R\log(2)/2}\big)
$$
per row, uniformly in the number of columns. Whenever (9) is nonpositive one obtains the sharp comparison, even if neither conditional entropy in (1) suffices. For example take $m=2^{16}$, $l=2^{24}$ and a full spark integral matrix, so uniform $\rho$ is admissible. Use two equal classes of opposite signs, with the active readings distinct from one another and from the inactive reading at that end. In units of $\log 2$, both conditional entropies are $23/2$, below $16$. But $D=8\log 2$, $D_x=D_y=(9/2)\log 2$. Thus $B_0\ge (9/2)\ell\log2$, whereas the positive term in (10) is $(1+\sqrt{8})\ell\log2$. This gives the sharp comparison for every shape.

**Proof.** In (3) fix a sequence of classes. The exact column counts are separate constraints within each class. One can supply a wire of dimension $m$ to $z$ from $-q$ for every plus slot, and from zero for every minus slot. At its own end a local map inserts the coefficients of the columns of the specified class, and the counts within that class can be checked there. The inactive name is already fixed. Thus the price of this one summand is at most
$$
                 NR(\alpha |z+q|+(1-\alpha)|z|).
$$
Folding all class sequences adds at most $Nh_0 W(\{-q,0,z\})$ by the ordinary sum inequality. This is a geometric upper bound only. No such restriction has been placed on the finite-prime witnesses.

Take $z=t\nu-\alpha q$. The width is at most $t+\ell$ by the triangle inequality. The weighted mean of the two distances is at most their quadratic mean $\sqrt{t^2+\alpha(1-\alpha)\ell^2}$. Now $z\cdot\nu=t+\alpha\Delta$ and $C=RA-\alpha R\Delta+B_0$. Substitution in (4) proves (9). Bound the difference of the square root and $t$ by $\alpha(1-\alpha)\ell^2/(2t)$ for $t>0$ and optimize, or minimize (9) directly for the sharper value. Limit cases follow by continuity.

For the single-cut test of [24b](one-cut-formula-for-the-full-mixed-determinant.md), (10) gives an $o(\log m)$ error per row if there is such a partition into $m^{o(1)}$ classes. Indeed apply it at a supporting multiplicity of the underlying scores, take all column prices one and use 24b (6). The estimate is uniform over the multiplicities. This does **not** close 24b in general. In the permutation orbit of [24c](rectangular-cuts-at-one-supporting-direction.md), both individual names can distinguish exponentially many sequences. A new estimate would be needed to control the common information there.
