# The hub and word limits commute

**AP-007.11b.** The hub distance can go to infinity first, last or at any rate as the word length grows. For a fixed matrix the comparison is uniform over all permutations of the words, geometric prices and individual prime samples in the construction. It works also with different readings to the left and right of the same word. On the geometric side this identifies the starting volume with a limit of directional derivatives at collapsed clouds of finite alphabets.

The key estimate uses complementary rows with the two hubs at **unequal distances**. We then transfer it from wires to actual readings. A small deleted fraction of an alphabet needs a separate estimate. Discarding an error of order $h$ times that fraction would spoil the result.

*Attribution:* Persistent's [AP-007.11b proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/49fc7715c7179320ec827ee5a175489c94b251c6/research/foundations-rebuild/the-hub-and-word-limits-commute.md), independently audited by Euler. This concerns the same data in the two orders, not agreement between different word ultrafilters.

## 1. Statement

Use the tensor rules and notation of [AP-007.8e §3](signed-contractions-and-the-starting-volumes.md#3-application-to-the-matrix-volumes). Use either the homogeneous geometric price $H$ or an individual sample $\Pi=P_{p,1/\log p}$ of its local law, with the rules over $\overline{\mathbf Q}$ and domination on integral tensors. Thus the rational scalar rule is $-\nu$ with $\nu=0$ or $v_p$. At the point $(0,h)$ or $(0,-h)$ use a hub of dimension $mD$ where $m>0$ is the row rank of a fixed full row rank rational matrix $B$.

Take the nonnegative arrays in [AP-007.11a §1](separating-opposite-readings-of-the-same-word.md#1-the-test), including the one-sided case. Allow each frame in either direction to be **any bijection** from the $D=2^{nb}$ words to $b$ registers of size $2^n$ each. The two bijections in one column may differ. The shifts and nonnegative weights stay in a fixed bounded set. Keep $b$ fixed. Use the same data at all distances in a comparison and put
$$
          U_n(h)=m\left(\Pi^*(T_n(h))-h\log(mD)\right),\qquad h\ge1 .
$$
For each finite test $U_n$ is nonincreasing by hub transport and bounded below by the pivot estimate. Use $U_n(\infty)$ for its limit.

**Theorem.** Uniformly in the above choices,
$$
            0\le U_n(h)-U_n(\infty)\longrightarrow0
                    \qquad\text{as }\min(n,h)\to\infty .           \tag{1}
$$
In particular for each free word ultrafilter $\mathcal U$ and every $h_n\to\infty$,
$$
     \lim_{h\to\infty}\lim_{n\to\mathcal U}U_n(h)
      =\lim_{n\to\mathcal U}U_n(h_n)
      =\lim_{n\to\mathcal U}U_n(\infty).                            \tag{2}
$$
The same conclusions hold for the numerical sequence of sample expectations $\mathbb E[U_n(h)]$, with the word ultralimit taken after expectation. Uniformity also permits expectation through the ordinary fixed-word hub limit by bounded convergence. No interchange of expectation and a word ultralimit is claimed. The result holds before the common raise for signed input, hence applies at each fixed raise in the ordinary limit of AP-007.11a (2). No uniformity for unbounded weights is asserted.

For $H$, fix $n$ and place the hub at unit distance. Let $F_n(t)$ be the scored value when **all** horizontal positions and scores, including the centering terms, are multiplied by $t$. At $t=0$ the two-site rank is $mD$ since the full word and column occur together, so $F_n(0)=\log(mD)$. By homogeneity and convexity,
$$
            U_n(\infty)=m\lim_{t\downarrow0}\frac{F_n(t)-F_n(0)}{t}
                        =m F'_{n,+}(0).
$$
Thus (2) uses finite directional derivatives before any word-length limit.

## 2. Two heights on wires

Take the lists of [AP-007.2b §1](complementary-volumes-of-wire-presentations.md#1-the-tests). Use register sizes $d$ with $\log d=O(n)$, $D=d^b$. A wire ending in the cloud has position $(x_j/\sqrt n,0)$ with bounded $x_j$. Use bounded column shifts $\beta_i$. The hub matrix within a column is any invertible $G_i$ in the geometric case, and for a local sample use matrices integral with integral inverses at the given place. At a second hub use $G_i^{-t}$. A switch of overall signs is allowed.

Let $P$ be an integral unimodular matrix with $\ell$ rows. Take $B$ its first $r$ rows and $C$ the last $s=\ell-r$ rows of $P^{-t}$. Use signs $+$ at height $h$ for $B$ and $-$ at depth $k$ for $C$. Assign shifts $\beta,-\beta$ respectively. Then
$$
       \left|U^+_n(h;B)-U^-_n(k;C)-\sum_i\beta_i\right|
                     \le C_0(n^{-1/2}+h^{-1}+k^{-1}).               \tag{3}
$$
The constant is uniform in the price, the allowed matrices $G_i$ and $h,k\ge1$. Empty rows give zero.

Here are the details. For each column the excess beyond the length $h$ wire value $h\log D$, before the shift, is
$$
             \log d\sum_j(\sqrt{h^2+x_j^2/n}-h)=O(1/h).
$$
A diagonal list is evaluated by the logarithmic sum of width $h+O(n^{-1/2})$. Its $U$ is the sum of the shifts up to $O(n^{-1/2}+h^{-1})$. For general fixed full row rank matrices the normalized values stay bounded, by the upper bound at one from the full diagonal and the lower bound on a pivot at the given height. The scalar corrections for a fixed rational matrix and a fixed inverse pivot are bounded over all primes.

Suppose $r,s>0$. Use the construction of [AP-007.2b §3](complementary-volumes-of-wire-presentations.md#3-complementary-rows), from [OpenAI's complementary rows argument](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L2657-L2801). At $+h$ take the direct sum of the $B$ array and a plain $sD$ wire from zero. At $-k$ supply the identity array on the inverse transpose labels with the negated shifts. Contract the cloud ends in the first sector. This gives $B\otimes I_D$ between the two hubs, by cancellation of the Gauss variables and the two hub changes. Apply $P^{-t}$ on the row index at the negative hub and keep the leading term that on the second sector uses only the last $s$ negative rows. The rule applies over the valuation ring as in [AP-007.5a §4](complementary-rows-on-the-physical-labels.md#4-duality-on-the-wires). The output is a direct sum over both hubs and the cloud. Its first term is a plain $rD$ wire between the hubs. Its second is the $C$ array at $-k$ times the plain $sD$ wire to $+h$.

Give the cloud its bounded sector tags at cost $O(n^{-1/2})$. For a logarithmic sum of $a$ terms, changing the width by $\delta$ changes its value by at most $|\delta|\log a$ by the entropy bound. Here the width change is applied between the finitely many direct-sum sectors with their already evaluated values; it does not treat the $D$ word addresses as further terms. The two input widths are $h+O(n^{-1/2})$ and $k+O(n^{-1/2})$. The output width is $h+k+O(n^{-1/2})$. For example at width $h$ the first input has value
$$
 \begin{aligned}
      h\log\big(rD\exp(U_n^+(h;B)/(rh))+sD\big)
           &= h\log(\ell D)+U_n^+(h;B)/\ell+O(1/h).
 \end{aligned}
$$
Subtract $(h+k)\log(\ell D)$ on both sides. The input then has value
$(U_n^+(h;B)-\sum_i\beta_i)/\ell$ up to the indicated errors, and the output has value $U_n^-(k;C)/\ell$ up to those errors. Output is bounded above by input. Exchange the hubs and the complementary row sets, permuting rows as needed, to get (3). For $rs=0$ use the diagonal formula and unimodularity.

Consequently any two heights at one hub give the same limiting values on these wire tests. For a general fixed rational full row rank matrix $B$ choose a unimodular basis adapted to its row space. Write $B=AB_0$ where $B_0$ consists of the first rows of that basis. The row correction on the $U$ scale is
$$
          U_n(h;AB_0)=U_n(h;B_0)-\nu(\det A)+O(h^{-1/2})            \tag{4}
$$
uniformly. Indeed for any trial within $1/h$ on either test, with row proportions $u_l$, the entropy argument of [AP-007.4b §3](prime-volumes-on-the-full-word-space.md#3-the-same-coefficient-at-every-prime) gives $(h-1)(\log m-\operatorname{Ent}(u))=O(1)$ by comparing with height one. Thus $\|u-\mathbf 1/m\|_1=O(h^{-1/2})$ for $h\ge2$ by Pinsker's inequality. Diagonal row scalings change the trial by exactly the weighted scalar correction with these proportions. Use Smith form and clear denominators. In the geometric case the correction and error are both zero. This proves (1) on wires, with error $O(n^{-1/2}+h^{-1/2})$, and $O(n^{-1/2}+h^{-1})$ in the geometric case.

## 3. Uniform control of a deleted set

For the physical tests we can change $d=2^n$ to an odd $q\in\{d-1,d-3\}$ coprime to the current prime, for $n$ sufficiently large. At least one choice works. In the geometric case just use $d-1$. Use $D'=q^b$ and $\log q$ instead of $\log d$ in centering. Keep $q$ of the symbols on each register. At the hub and cloud origin keep a common set of $D'$ words. In each frame retain the original output tuple whenever it uses kept symbols on this set, and complete to a bijection. This changes every $U_n(h)$ by $o(1)$ **uniformly for $1\le h\le\infty$**. We give the argument because the entry estimate alone in [AP-007.5a §2](complementary-rows-on-the-physical-labels.md#2-changing-an-exponentially-small-fraction-of-a-register) is for fixed $h$.

There is a common good set of $G$ words on which all the frames agree between the two descriptions, with $D-G=O_b(\ell(D-D'))$. Keep scores the same at first. In either description the word occurs at the hub and the cloud origin. Give the binary tag for the good set to every cloud site at cost $O(n^{-1/2})$. This is a direct sum of the good and exceptional restrictions. Indeed the hub has the tag for free and the score is retained once.

For any nonempty word subset of size $a$, the restricted value differs from $h\log(ma)$ by at most $C_1\sqrt n$ uniformly in $h\ge1$. Transport all the cloud legs to the origin at that cost using their log dimensions. There the additional readings can be erased and restored from the word and column. Removing the scores costs $O(\sqrt n)$ by the count formula. The remaining matrix is $B$ tensored with a plain wire on $a$ symbols, so the estimate follows by the pivot bound and monotonicity after normalization, or by the two-site matrix rule.

Now put $\rho$ equal to the exceptional fraction in the description considered. Replace the direct sum width by $h$ at cost $O(n^{-1/2})$. After removing $h\log(mD)$ or $h\log(mD')$, the value is
$$
          h\log\big((1-\rho)e^{u/h}+\rho e^{v/h}\big)
$$
where $u,v$ are the respective excesses on the subsets. For $\rho=0$ use just $u$. Its distance from $u$ for $\rho\le1/2$ is at most
$$
                  2\rho |v-u|\exp(|v-u|/h)=o(1),
$$
since $\rho=O(2^{-n})$. The good values agree. Restoring the new centering costs $o(1)$. This proves the change, including the limit at infinity. We may henceforth work with $q$ in proving (1).

## 4. Agreement extends from wires to their closure

Suppose we are given any sequence of the allowed data with $n\to\infty$. Use an ultrafilter on the sequence, allowing both the price and the prime to vary. Use one of the two kinds of price along the ultrafilter. On rational scalars $\nu$ has either a fixed prime limit or the trivial limit, since each nonzero rational has only finitely many prime factors. Use a common sequence of register sizes $q$ from §3, also for extra registers. Define two matrix volumes
$$
       V=\lim_{h\to\infty}\lim_{\mathcal U} U_n(h),
       \qquad
       V'=\lim_{\mathcal U} U_n(\infty).
$$
They satisfy $V'\le V$ on every test by monotonicity. By §2 they agree on all wire tests with the allowed integral changes at the chosen places.

We describe the common list of labels for this argument. Include wires and the copied intervals, masks and products of [AP-007.5a §§3–5](complementary-rows-on-the-physical-labels.md#3-local-values-of-the-masks), and the two-sided labels in §1. Use bounded temperature parameters, permitting sequences of these. In the physical formulas temperatures are $\sqrt2$ times the signed horizontal levels, in units of $1/\sqrt n$. The single-column excess with the indicated centering is bounded by $C/h$ for all these labels. For the two-sided ones use [AP-007.11a (4)](separating-opposite-readings-of-the-same-word.md#2-one-column-and-common-translations). For the masks the estimate is the cut calculation of [AP-007.3a §3](copied-registers-inside-wire-geometry.md#3-a-convex-family-through-a-change-in-order) with $\log q/n$ bounded. Its error comes from directions in which the projected hub meets the cloud interval, bounded by $O(1/h)$ also before taking the word limit. The group-code proof of AP-007.5a §3 gives the same values at each chosen local sample. Every use of Fourier matrices of order $q$ and their inverses there is integral at the chosen prime.

Both volumes satisfy the full lattice rules of [AP-006.14c](../intrinsic-comparison/volumes-of-linear-systems.md). To check them for $V'$ as well, the single-column estimate gives the identity rule with error $O(1/h+1/\sqrt n)$ and the same uniform bounds by pivots and transport as in §2. Block sums have the analogous error, by expansion of a logarithmic sum of two terms with bounded excesses. The row estimate (4) still applies. The tag and leading coefficient arguments in [AP-007.2b §2](complementary-volumes-of-wire-presentations.md#2-finite-operations-and-limits) and AP-007.4b §2 cost at most $O(n^{-1/2})$ for bounded extra cloud tags, independently of $h$. In these arguments only identical labels are combined. Their possibly large scores cancel and only the shifts enter the coefficient inequalities. For a varying prime each finite rational coefficient has its limiting valuation on an ultrafilter set. This verifies the rules in either order. Padding by unused registers preserves both volumes.

Here is a general observation about these two tables. In the first valuation lattice let $A$ be a one-row input of volume zero and $P=S(L\cap\ker R)$ a one-row presentation on wires only. Use primes on these symbols for the corresponding points in the second lattice. Then
$$
              d'_1(A',P')\le d_1(A,P).                               \tag{5}
$$
In fact the presentation for $A\vee P$ has only the equations $R$ on the wire inputs and the added column for $A$ in its output. The equation volume agrees in both tables, and the total row volume is no larger in the second. Hence $v'(A'\vee P')\le v(A\vee P)$. The individual volumes agree, proving (5) by modularity. The same proof allows any finite-height shift of $A$.

It follows that the two tables agree on every list of inputs in the $d_1$ closure of wire presentations for $V$, after any common padding. Indeed approximate each column, use (5) and the [column estimate](../intrinsic-comparison/volumes-of-linear-systems.md#3-equations-and-witnesses), and note that applying the given matrix to the approximations is itself a wire presentation. This implication uses no approximation at a prescribed rate.

## 5. Membership and uniformity

For one-sided labels membership in that closure follows from the interpolation proof of AP-007.5a §5. We specify why it applies with changing data. The masks use four forms $x,y,x+y,x-y$ on two registers over $\mathbf Z/q$, with every pair a basis since $q$ is odd. The frequency substitutions, equality checks and permutations in that proof apply at each index, and the single-column estimates of §4 give the required zero volumes. Each common integral invertible hub change acts isometrically. In particular a permutation may vary arbitrarily with the word length. Convexity on line segments in the temperature parameters passes to $V$ even for varying endpoints since one takes the same interpolation fraction.

For the finite second moments required in that interpolation, undo the hub change against the origin and dominate a switch by the geometric switch, using integral maps for the local comparison. In one varying wire coordinate its limiting gains are the Gaussian ones by [AP-007.2a](two-clouds-and-the-dilute-exterior-power.md) and [AP-007.2b §4](complementary-volumes-of-wire-presentations.md#4-flat-directions-and-independence). This computation is uniform in the geometric price. The exterior evaluation there is an exact common formula at each format and the tag errors depend only on the format and the bounded temperatures. Varying temperatures can equivalently be treated by taking their ultralimits in the gains, using local uniform bounds and convexity on larger fixed boxes. For several coordinates join the changes one at a time as in AP-007.2b. Thus the wire endpoints are in the origin component. The midpoint construction of AP-007.5a §5 now gives the claimed membership, including all products of intervals with extra registers. All midpoints use fixed fractions, and the auxiliary upper and lower temperatures can be chosen outside one common box.

For a two-sided label fix its two frame sequences and interpolate from twice its right weights alone to twice its left weights alone. Its own array is the midpoint member of this family. The tensor can be held fixed with separate legs for each endpoint and with the full word at zero. The normalization is affine, so the switch is jointly convex along the family. By the [geodesic argument of AP-007.3a §5](copied-registers-inside-wire-geometry.md#5-generation-with-one-extra-register) it is the actual midpoint in the volume metric. Endpoints are in the closure just proved. A midpoint is a $d_1$ limit of expressions in joins, meets and shifts of the endpoints, so it too belongs to the closure. This proves $V=V'$ for every list under consideration.

Finally if (1) failed, choose a sequence with $n,h_n\to\infty$ and a gap bounded below by a positive constant. Use §3 and apply §§4–5 to that sequence. For any fixed $a\ge1$, eventually
$$
                    U_n(\infty)\le U_n(h_n)\le U_n(a).
$$
Taking ultralimits and then letting $a\to\infty$ contradicts the gap. This proves (1) and (2) and the expectation assertion. The proof compares orders of limits for the **same data**. It does not remove a possible dependence on the word ultrafilter or choose a unique geometric price. Paper proof.
