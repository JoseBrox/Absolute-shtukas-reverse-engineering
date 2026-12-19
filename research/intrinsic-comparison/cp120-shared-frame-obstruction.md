# Two native half cuts can rule out every shared integral frame

**Proved for an admissible sequence of CP120-S stages and independently checked.** There are two fixed, genuinely named harmonic half cuts for which **every** common integral coordinate frame gives divergent combined Euclidean and box heights. The obstruction is not the size of a particular change of basis: it is the raw index of the sum of the two primitive lattices. The construction permits the number of auxiliary colors to grow, as in CP120-S; it does not settle a fixed-size color family, arbitrary real metrics, or the existence of an abstract marked height.

## The invariant that a shared frame cannot change

Let $A,B\subset\mathbb Z^b$ be the two primitive cut lattices, $C=A\cap B$, and $T=(A_{\mathbb Q}+B_{\mathbb Q})\cap\mathbb Z^b$. Write $\Delta=[T:A+B]$. In any common integral frame,
$$
\operatorname{covol}(A)\operatorname{covol}(B)
\ \ge\ \operatorname{covol}(C)\operatorname{covol}(A+B)
\ \ge\ \Delta .
$$
For the first inequality extend a basis of $C$ in each group and project the added vectors orthogonally to $C^\perp$. The two projected lists together give the volume of $A+B$ divided by the volume of $C$, and their joint wedge norm is at most the product of their separate wedge norms. For the second inequality the primitive lattices $C,T$ have covolume at least one by integral minors. In particular at unit prices, both for Euclidean and for box height, the two heights sum to at least $b^{-1}\log\Delta$.

## Literal cuts at exactly half rank

Use the [actual CP120-S matrices](shift-flags.md#2-a-finite-construction) with every direction tuple $d\in(\mathbb Z/m)^q$ included once, $k$ identical tensor sites, box length $L$ and the prescribed weights $(\ell H_k)^{-1/2}$. The first two colors are the tested pair. Write the box ring and phase module as
$$
R=\mathbb Z[x_{\ell,d}:1\le\ell\le k,\ d\in(\mathbb Z/m)^q]/(x_{\ell,d}^{L}),\qquad
\mathcal P=R^{(\mathbb Z/m)^k},\qquad b=\operatorname{rank}_{\mathbb Z}\mathcal P.
$$
The local matrix in color $i$ at site $\ell$ is $I+\sum_d x_{\ell,d}P_\ell^{d_i}$, with $P_\ell$ the phase shift in that coordinate. The global matrix is the product over the sites acting on their separate variables and phases. Let $J$ be the actual positive harmonic phase cut (the same set of indices before applying either color matrix).

Choose $k$ an odd prime and $m=48k+2$. Then no score is zero. After removing the common factor $\sqrt{2/H_k}$, all terms except the $k$th lie in $\mathbb Q(\zeta_m,\sqrt{1},\dots,\sqrt{k-1})$. This field is unramified at $k$: $k\nmid m$ and none of the quadratic discriminants of the earlier terms is divisible by $k$, and unramified local extensions remain unramified under compositum. The final term has nonzero cosine coefficient in the same field since $4\nmid m$, but $\sqrt{k}$ is not in the field by ramification. It cannot cancel the other terms. Simultaneous half-turn of the phases switches the sign, so $J$ and its complement have the same size. This uses the original cuts, not an assignment of zero-score ties.

## Rational rank: the distinguished shifts supply most pivots

At each site distinguish the $K=m^{q-2}$ directions with $(d_1,d_2)=(0,m/2)$. In the truncated ring on those variables let $Q$ be multiplication by their sum. Its nilpotent Jordan chains have a proportion $\beta$ of starting vectors, where $\beta$ is the middle coefficient of $(1+z+\cdots+z^{L-1})^K$ divided by $L^K$. For completeness, on one factor set $E x^a=x^{a+1}$, $F x^a=a(L-a)x^{a-1}$ and choose the positive diagonal inner product making $E^*=F$. Sum these operators over the $K$ factors. The commutator $EF-FE$ acts on weight $h=2\deg-K(L-1)$ by $h$. If $Ev=0$ at negative weight, then $h\|v\|^2=\|Fv\|^2$, which forces $v=0$. Dually $F$ is injective at positive weight, hence $E$ is surjective onto each positive weight. Telescoping the ranks of the graded raising map gives the middle coefficient as the number of Jordan chains. For fixed $L$ the middle probability tends to zero as $K\to\infty$ (by Fourier inversion and dominated convergence for the sum of $K$ uniform variables on $0,\dots,L-1$).

Use rational Jordan bases for the distinguished variables, retaining the other variables and phase labels. In color 1 the distinguished term is $Q$ with no phase change; in color 2 it is $Q$ with half-turn phase change at that site. All other terms preserve the position in the distinguished chain. For a target basis vector interior to its chain in every site, take its predecessor at every site in color 1 if its phase lies in $J$, or the antipodal predecessor in color 2 otherwise. The chosen source is always in $J$. Chosen sources are distinct within each color. Their image leading terms give the specified target with coefficient one; any other term has lower total chain position. Thus the rational sum rank is at least $b(1-\beta)^k$. After changing both columns to color 1 coordinates and projecting away its half, the remaining square matrix $M$ from color 2 has rational rank at least $b/2-k\beta b$.

## Residue rank: many primes see fewer pivots

For $p\ge L$, over $R/pR$ let $I$ be the ideal generated by the differences
$$
C_{\ell,a}=\sum_{d:d_2=a}x_{\ell,d}-\sum_{d:d_1=a}x_{\ell,d}.
$$
Their sum over phases $a$ is zero for each site, so at most $k(m-1)$ generators are needed. Each $C_{\ell,a}^p=0$ by the characteristic-$p$ power identity and $x_{\ell,d}^{L}=0$. Therefore $I^D=0$ for $D=1+k(m-1)(p-1)$. The two matrices agree modulo $I$, and their relative matrix differs from the identity by entries in $I$. Consequently its cross block $M$ from $J$ to the complementary half has all entries in $I$. Identify the two phase halves by any bijection; the square block is then nilpotent of index at most $D$ as an operator on a vector space of dimension $b/2$ over $\mathbb F_p$. It has rank at most $b/2-b/(2D)$, because chains have length at most $D$.

The literal sum lattice has the same torsion as the cokernel of that integer cross block: after applying the inverse first frame, the first half is coordinate and may be divided out. Therefore the prime $p$ contributes at least
$$
\left(\frac1{2D}-k\beta\right)\log p
$$
to the normalized raw log index whenever this bound is positive. This is a rank drop on one integer matrix, not a comparison of recoded lattices.

Choose successive primes $k\to\infty$ and take $L=k+2$. At stage $n$ choose a finite set of primes $L\le p\le P$ with $\sum\log(p)/p\ge4kmn$. Such a set exists by divergence of the reciprocal prime sum. Then choose $q$ large enough that $\beta\le1/(4k^2mP)$. Since $D\le kmp$, each displayed contribution is at least $\log(p)/(4kmp)$. Their sum is at least $n$. Thus $b^{-1}\log\Delta$ diverges, independently of the chosen common integral frame.

The proof uses primes growing beyond the local box length. It does not contradict a comparison that first fixes a prime and a truncation depth, nor does it rely on comparing real singular values of a particular pair of frames. The arithmetic obstruction specifically concerns retaining the **raw integral sum index**. The all-directions construction and growing auxiliary palette are essential to the proof given here.

## Why this certificate does not settle fixed color count

The integer cross block raises total box degree strictly: its constant term is zero. Its two phase halves have the same box-graded dimensions. The tail starting at any degree $d$ must map into the tail starting at $d+1$, so rational nullity is at least the largest grade dimension. For $N=km^q$ box variables the grade law is the sum of $N$ independent uniforms on $\{0,\dots,L-1\}$. Chebyshev puts at least $11/12$ of its mass in an interval of radius $L\sqrt N$, so its largest atom is at least $1/(4L\sqrt N)$. The unavoidable rational nullity divided by $b$ is at least $1/(8L\sqrt N)$.

For any prime $p$, put $P_p=p^{\lceil\log_p L\rceil}$. The nilpotence bound still holds with $D=1+k(m-1)(P_p-1)$ because each phase-difference generator has $P_p$-th power zero. Thus even with the true rational rank, the best positive first-layer rank gap certified by this bound is at most
$
\left[\frac1{2D}-\frac1{8L\sqrt N}\right]_+ .
$
For $q=2$ and $k\ge256$ this is zero for every prime: positivity would require $P_p<8L\sqrt N/[k(m-1)]\le L$. More generally at fixed $q$ the sum of all guaranteed contributions weighted by $\log p$ is $O_q((1+\log m)/(km))$. To see this, the primes $p\le L$ contribute at most $O(1/(km))$ by $D\gg kmL$ and the elementary Chebyshev bound on $\sum_{p\le L}\log p$. For $p>L$, positivity cuts off $p$ at $O(L\sqrt N/[k(m-1)])$, and each dyadic interval contributes $O(1)$ to $\sum\log(p)/p$. This is a limitation of the particular rank certificate **even if the rational rank is computed exactly**. It is not a bound on the actual raw index or on deeper Smith layers. The [prime-power box analysis](cp120-primepower-smith-depth.md) gives an independent quantitative comparison through growing depths and an explicit local unbounded-depth example, without claiming the harmonic fixed-color raw index.

Even the linear dependence on $m$ in the **nilpotence-index** estimate cannot simply be removed. In one local factor take $L=p=2$ and $m=2n$ with odd $n\ge3$, so the positive phases form a consecutive interval of size $n$. Keep just the variables $x_s$ of the actual directions $(d_1,d_2)=(0,n+s)$ for $s=\pm1,\dots,\pm(n-1)$, setting the other variables to zero. Identify the two phase halves by the half-turn. The linear part of the resulting cross block $C$ is $\sum_s x_s S_s$, where $S_s$ is the shift by $s$ truncated to $0,\dots,n-1$. The coefficient of $\prod_s x_s$ in entry $(0,0)$ of $C^{2n-2}$ is the parity of the closed walks from 0 that stay in this interval and use every signed step once; higher terms cannot contribute. Pair each walk with its reversed traversal. A fixed walk is determined by its first half, which uses each absolute step size once. Among first-half paths, reverse the loop at the first repeated vertex to cancel every path with a repeat: it is an involution with no fixed path because the step sizes are distinct. The remaining simple paths are exactly one: the largest step must go from 0 to $n-1$ first, and repeating this argument on the remaining interval gives the alternating endpoints. The coefficient is one. Thus $C^{m-2}\ne0$ already in a specialization of the literal matrix at fixed color count. The generic upper bound for this local nilpotence index is $m$, so a sublinear index bound is impossible in this model. This does not preclude a stronger rank estimate.

## Exact controls and scope

The [finite replay](../../computations/check_cp120_shared_frame_index.js) checks a small local rank drop directly and uses an exact central-binomial inequality to certify a nonzero drop in one literal all-directions box. These are finite checks of the mechanisms, not extrapolated evidence for the growth theorem. Independent proof passes verified the rational pivots, nilpotent cross block, literal half cuts and order of choices. No Lean verification is asserted.
