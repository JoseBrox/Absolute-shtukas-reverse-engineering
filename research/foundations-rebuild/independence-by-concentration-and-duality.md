# Independent products from concentration and duality

*Source and credit: Persistent Astra 6.3, [original AP-007.1b packet](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f7caea00ff25e56639e22f10f1bca4935170b796/research/intrinsic-comparison/independence-by-concentration-and-duality.md). The independence deduction uses the common power bounds and the complementary orientation; it is not an existence proof for their inputs.*

**AP-007.1b.** A growth bound on powers of a linear map, for two complementary volumes, forces multiplicative ranks on the spaces of solutions of **all** disjoint systems. The inputs are numbers for rectangular matrices. No operators on the solutions, product on subobjects, or splitting of three filtrations is assumed.

The proof has two steps. The growth bound forces a one-sided inequality on the mean after imposing any disjoint constraint. A zero covariance and rank-nullity then turn the inequality into equality, first for cuts and then for images. Applying this argument in the other orientation treats two kernels. We include the last passage to general systems to specify the exact class of products recovered.

## 1. Scalar hypotheses

Use the hypotheses and notation of [AP-007.1a](differentiating-homogeneous-volumes.md) for a volume $J$. Use finite supports, with arbitrary renamings and extensions by unused positions preserving the tests. On disjoint supports use an associative symmetric sum $X\oplus Y$ of labels, with zero as unit. It commutes with positive scaling. We require that for disjoint $X,Y$
$$
           F_{X\oplus Y}=F_X\star F_Y,\qquad
                  \operatorname{Cov}(X,Y)=0.                        \tag{1}
$$
The covariance uses their two-flag rank law. Both statements follow, for instance, from the Euclidean metric on the quadrant $sX\oplus tY$ in [AP-007.1a `5](differentiating-homogeneous-volumes.md#5-families-of-labels), with the axes orthogonal. This test uses only two-column volumes.

Write $B$ also for the data of its input labels and shifts. On the disjoint Kronecker product $B\otimes C$ the labels are $X_i\oplus Y_j$, the shifts $\beta_i+\gamma_j$. Write $[B\ I_s]$ for adjoining the identity with zero labels and constant shift $s$. For any full row rank $B$ with $m>0$ rows assume positive numbers $Z_\theta(B)$ for sufficiently small $\theta>0$ such that
$$
\begin{aligned}
           Z_\theta(B\otimes C)&=Z_\theta(B) Z_\theta(C),\\
              Z_\theta([B\ I_s])&\le Z_\theta(B)+m e^{\theta s},\\
        \frac{J(B)}m&\le\frac{1}{\theta}\log\frac{Z_\theta(B)}m
                              \ \longrightarrow\ \frac{J(B)}m .
\end{aligned}                                                        \tag{2}
$$
Use a common range of $\theta$ for all powers of a given test, including the displayed bounds for their augmentations at arbitrary levels. The multiplication rule can be restricted to powers if the corresponding identity $J(B\otimes C)=kJ(B)+mJ(C)$ is given separately for $C$ of $k$ rows.

Here is the second orientation. On the same labels put
$$
            J^-(C;X,-\beta)=J(B;X,\beta)-\sum_i\beta_i               \tag{3}
$$
for $C$ with rows a basis of $\ker B$, and conversely. This is well-defined by row invariance. Require (2) also for $J^-$ with its own positive numbers, using sums of labels and shifts as before. We will not need to verify any further hypotheses for $J^-$.

**Theorem.** For $S\le M^a$ and $T\le M^b$ defined on disjoint supports, let $S\boxtimes T$ in $M^{a\times b}$ impose $S$ in each column and $T$ in each row. Then
$$
                         r(S\boxtimes T)=r(S)\,r(T).                 \tag{4}
$$
This holds on the generated geometry of AP-007.1a and its completion on each support. In particular intersections with a fixed disjoint constraint preserve images under matrices on the first coordinate, including witness projections. If only (1)–(2) are available, we obtain (4) for two images of direct sums of cuts and for an image and a kernel on such sums. This part uses no second orientation.

## 2. Means on imposed subspaces

For a flag $A$ in $M^d$ write
$$
           w(A)=\int_{\mathbf R}(r(A(u))-d\,1_{u<0})\,du .
$$
Use the actual rank of the ambient subspace in place of $d$ for flags inside a subspace. We use flags with integrable tails and left-continuous upper cuts. For two flags in the same ambient space the flag $A\star A'$ is defined by addition in the two-chain calculation of AP-007.1a. Its mean is $w(A)+w(A')$, by adding cell masses on finite grids and then passing to the limit. The calculation works in an interval below any subspace, without choosing complements. A pointwise inclusion of flags of equal mean in the same space is equality. This follows by nonnegativity and then left continuity.

Let $F_B(u)=\sum_i B_i F_{X_i}(u-\beta_i)$ and likewise for $C$. Its mean is $J(B)$. Write bars for the extensions of these flags to the $m$ by $k$ array by imposing one in the columns and the other in the rows. Then
$$
                       F_{B\otimes C}=\bar F_B\star\bar F_C.         \tag{5}
$$
Indeed the left side is contained in the right by (1) on each input, since the image of an intersection lies in both images. Use levels from below for boundaries. The mean of the right side is $kJ(B)+mJ(C)$, which equals that of the left by (2).

Fix **any** disjoint constraint $T\le M^b$, of rank $q$. We prove
$$
        \int_s^\infty \left[r(F_B(u)\boxtimes T)
                              -r(F_B(u))q\right]\,du\le0              \tag{6}
$$
for all $s$. Replace $B$ by its augmentation at $s$ and subtract $s$ from all shifts. It suffices to prove (6) at zero when all heights are nonnegative. Put $\mu=J(B)/m$ for the modified test, let $B_n$ be its $n$-fold disjoint power away from $T$, and put $A_n=F_{B_n}$. All its heights are still nonnegative by (5). For every $c>\mu$, take $\theta>0$ with $Z_\theta(B)/m<e^{\theta c}$. By (2) and the extra identity at $cn$,
$$
\begin{aligned}
 \frac1{m^n}\int_{cn}^\infty r(A_n(u))\,du
   &=\frac{J([B_n\ I_{cn}])}{m^n}-cn\\
   &\le \frac1\theta\log\left(1+
                  \left(\frac{Z_\theta(B)}m e^{-\theta c}\right)^n\right).
\end{aligned}                                                        \tag{7}
$$

Now restrict this flag to $T^{m^n}$ in the last coordinate. Its mean $a_n$ is the integral from zero of $r(A_n(u)\boxtimes T)$. Equation (5) gives
$$
                  a_{n+1}\ge m a_n+m^n a_1.
$$
Indeed inside the common constraint the convolution of the two restricted flags lies in the restriction of their convolution. The two means on the smaller side of that inclusion count respectively $m$ copies of the first restriction and $m^n$ copies of the second. There is no distributivity assumption in this argument. Thus $a_n\ge n m^{n-1}a_1$. Up to $cn$ use the rank bound $m^n q$. Above $cn$ use $b\,r(A_n(u))$ and (7). Division by $n m^n$, followed by $n\to\infty$ and $c\downarrow\mu$, gives $a_1/m\le q\mu$, proving (6).

## 3. Sharpness

Write $\delta(S,T)=r(S\boxtimes T)-r(S)r(T)$. For single disjoint labels consider
$$
          H(s,t)=\int_s^\infty\!\int_t^\infty
                    \delta(F_X(u),F_Y(v))\,dv\,du .
$$
This is $\operatorname{Cov}((X-s)_+,(Y-t)_+)$ in the pair law. The two positive terms before subtraction are integrable by the second moments. By (6), $H\le0$, and applying (6) in both orientations of the **pair of supports** shows that $H$ is nondecreasing in each lower endpoint. As $s=t\to-\infty$ the covariance tends to zero by (1) and $L^2$ convergence after adding the constants $s,t$ back. Thus $H=0$. Rectangle differences and left continuity give $\delta(F_X(u),F_Y(v))=0$ everywhere.

Call $D$ a direct sum of individual cuts, allowing full and zero factors. A matrix $g$ on this sum gives $T=gD$ and $K=D\cap\ker g$. For any $S$ on the other support,
$$
                     \delta(S,T)+\delta(S,K)\ge\delta(S,D).         \tag{8}
$$
In fact the induced matrix on $S\boxtimes D$ has image contained in $S\boxtimes T$ and kernel exactly $S\boxtimes K$. Ordinary rank-nullity on $D$ gives (8).

First take $S=F_X(u)$. The right side vanishes by the previous paragraph and additivity on separate coordinates. Both terms on the left have nonpositive integral on every upper half-line by (6). Hence both integrals vanish on every such interval and both terms vanish pointwise. Next take $S=F_B(u)$. Now the right side vanishes by the first application with the supports exchanged, since $S$ is an image of a direct sum of cuts. The same proof gives zero for both terms. Every image of this kind can be used as $F_B(u)$ at one specified $u$ by adjusting shifts, completing the rows with an identity below $u$ if needed. This proves the one-orientation assertion.

## 4. The complementary volume

We spell out the duality needed here. Reverse the order of the subobjects in each arity, write $S^\perp$ for the corresponding object on the reversed side, and use
$$
                 r^-(S^\perp)=a-r(S)\qquad(S\le M^a).
$$
A matrix acts by taking the inverse image under its transpose before reversal. This is the ordinary dual calculus of linear subspaces. For example $(gD)^\perp=(g^t)^{-1}D^\perp$ and $(g^{-1}D)^\perp=g^t D^\perp$ in this notation. These operations have the subspace identities and rank-nullity. One may check the identities by taking algebraic annihilators in a rational realization, since a functional on a subspace extends to the whole space. The rank identities then follow directly from the primal ones. Completion is harmless since the distance is unchanged.

Use
$$
                  F^-_X(u)=F_X(>{-u})^\perp ,
$$
where a strict cut is the increasing limit of cuts at levels descending to the specified threshold from above. Its pair law reflects the two heights through zero. On two finite grids reversal carries the lattice of upper events to that of reflected complementary events, preserving intersections as sums and sums as intersections. Thus (1) holds in this orientation too, using left-continuous limits for general grids.

The mean for images in the reversed geometry is exactly (3). Indeed for $D=\bigoplus_i F_{X_i}(z-\beta_i)$, if $B$ has $\ell$ columns,
$$
                 r(BD)=r(D)-(\ell-m)+r^-(C D^\perp).
$$
To see this, parametrize $\ker B$ by $C^t$ and take the annihilator of $(C^t)^{-1}D$. Integrate the identity with the ambient ranks subtracted on the negative half-line. The last term uses the reflected variable $-z$ with shifts $-\beta_i$ up to the null set of atoms, and the integral for $D$ gives $\sum_i\beta_i$. This proves (3).

Apply ``2–3 to the second orientation. If $K=D\cap\ker g$, then $K^\perp=D^\perp+\operatorname{im}g^t$ is an image of a direct sum of dual cuts and full factors, or a limit of such images in case of atoms. For $K,L$ of this kind the dual image assertion implies $\delta(K,L)=0$. Indeed
$$
 r^-(K^\perp\boxtimes L^\perp)
              =ab-b\,r(K)-a\,r(L)+r(K\boxtimes L),
$$
by reversing the sum of the two cylinders in the array. This proves the missing case of two kernels.

## 5. Systems with witnesses

Here we use the elementary projection argument of Alpöge, Anonymous and Claude, [M14778, `w692983`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M14778.lean) and [M51586, `w081954`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M51586.lean). Fix $T$ for which (4) holds against all the images and kernels of `3. Every finite system on the other side has the form
$$
                  P=g(D\cap\ker f).
$$
Project $(D\cap\ker f)\boxtimes T$ by $g$ on its first index. Its kernel is $(D\cap\ker\binom fg)\boxtimes T$. Subtraction gives the lower bound in (4) for $P$. For the reverse bound put $S=\binom fg D$. The first projection of $S\boxtimes T$ contains the image of $D\boxtimes T$ by $f$, of rank $r(fD)r(T)$ by the kernel assertion. Its vertical kernel is $P\boxtimes T$, so the bound for $S$ gives the desired upper bound. Apply the result first against the two tested kinds, and then against any finite system. Rank continuity extends it to the completions.

For a general matrix acting on the first coordinate, subtract the exact product on its kernel from that on its source. This gives the full product on its image, so the inclusion of images used in (8) becomes equality. In particular sums also commute with imposing the second condition. For finite grids on disjoint factors this gives the usual lattice of increasing events with product probabilities. For example take a decreasing chain of cuts in the first factor and an increasing chain of sections in the others, and sum the corresponding rectangles. At each step the meet with the preceding sum is the rectangle on the current cut and preceding section, by containment in their respective cylinders. Rank differences give exactly the successive strips. Induction and limits give the assertion for arbitrarily many factors.

The argument obtains independence inside each fixed system satisfying (1)–(3). It requires no change of the starting volumes or selection of another rank.
