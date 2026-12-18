# A tagged integral atlas that matches the crossed pair test

**Scope.** This is an extension of the shared-bit integral atlas, conditional on its within-frame straightening and transfer lemma below. On one system it preserves all within-frame CP121-X generated readings and identifies the rational and fixed-depth readings of the **two separate ordered pairs** in CP113-Q §4. It does not identify their joint three-mark algebra, all other jointly chartable sublists (an explicit incompatible one appears below), or the real and summed prime-depth costs of arbitrary mixed rows.

## Input and convention

Let $h=\log 2$, $s=H_{\rm bin}(1/4)$, $p=s/(2h)$, $v=p(1-p)$. Use units $\sqrt h$ for all scores (thus covariances must be multiplied by $h$). Take a finite approximation to the shared-bit atlas for the three coordinate matchings. On this atlas the common four bit score coordinates $b_1,\ldots,b_4$ are diagonal and have limiting law four independent standard normals. For an edge $e=ij$, its native center is $D_e=b_i+b_j$. Its relative packet has three balanced colors, any two in opposite quantile position in the limit; the two bit colors are the positive and negative readings of $(b_i-b_j)/2$. The full balanced marks are $B_l=D_e/2+F_l$, with the relative color $F_l$ of variance $1/2$. Distinct edges of a matching use independent systems.

We use the integral bit-atlas approximation in the following precise sense: for every fixed grid one can identify each edge lattice with the two relevant common bit registers, after padding, carrying the two chosen bit colors and native center to these diagonal bit coordinates up to an arbitrarily small normalized generator discrepancy. It preserves any fixed within-matching rational or fixed-precision test. In particular any finite list of tests involving just two balanced colors on a native edge can be replaced at fixed precision by the center and a split pair of opposite scalar readings (CP121-X §4). The atlas itself may depend on the grid. The construction below does not require the unstated assertion that **three** relative colors have a common splitting.

## Central tags on each microsite

For every edge $e$ and each of its four singleton partitions $u$ choose iid bounded scalar tags $T_{eu}$ with mean zero and variance $v$. Give each three-class partition $c$ with singleton classes $u,u'$ the tag
$$
 T_{ec}=\frac{p}{4v}(T_{eu}+T_{eu'})+S_{ec},
 \qquad \operatorname{Var} S_{ec}=\frac18-\frac{p^2}{8v}.
$$
Here $S_{ec}$ are independent centered bounded tags, independent of all the $T$'s, bits and packets. Positivity follows from $p<1/2$. Tags for different edges are independent. Use a scalar direct-sum register carrying these finite laws. Nonrational probabilities may be approximated arbitrarily closely by rational multiplicities.

Give the singleton $u$ score $(p+T_{eu})D_e$. Give $c$ score $\tfrac12D_e+\tfrac12 B_{l(c)}+T_{ec}D_e$. Use the actual balanced flag for $B_{l(c)}$; the remaining two terms are joint scalar shifts in the native edge chart. One may define the native shifted flag first and transport it; on incident bits one can replace the center by its grid approximation for diagonal marks. Products on **disjoint edges** add scores, and chain readings use the prescribed successive differences. Compare CP121-X §2 and CP112-X §4. An individual tag is scalar but its product with a shared event's discrete score is not a new scalar Gaussian independent of the bit diagram. Crucially it is one tag for the entire edge, not independent tags on its two endpoints.

On the atom of a matching in its native model, $D_e$ is independent of every relative packet. Put $N_{eu}=T_{eu}D_e$, $N_{ec}=T_{ec}D_e$. Centeredness gives zero pairing with $D_e$, and
$$
 \operatorname{Var}(N_{eu})=2v,\quad
 \operatorname{Var}(N_{ec})=1/4,\quad
 \operatorname{Cov}(N_{eu},N_{ec})=
 \begin{cases}p/2&u\text{ singleton class of }c,\\0&\text{otherwise.}\end{cases}
$$
Indeed the whole covariance table is the Gram matrix of the CP112-X vectors: $N_{ec}$ is $p/(4v)$ times the sum of its two singleton variables plus its private variable. Distinct singleton variables are uncorrelated; for two three-class marks their common singleton coordinates alone contribute. This verifies also the correlations not explicitly displayed.

Tensor $k$ independent microsites and add their scores with coefficients $1/\sqrt{k}$. At any fixed $k$, undo the bit transports **within one matching** for the purpose of computing its readings, leaving all other labels where they were for the full construction. Condition on all center and tag atoms. The relative part of each chain is then its native color with the **unchanged deterministic nonnegative amplitude**. The two edges of the matching remain independent. Multivariate CLT on the vectors $(D_e,N_{eu},N_{ec})$ gives the full native Gaussian scalar law as $k$ grows. These variables are independent of the native relative packets, not by a generic-independence guess but by the native factorization before transport. For each fixed $k$, choose the inner packet, grids and padding sufficiently fine for that finite tensor (including the outer score sums). This can be done by approximating inner center and step scores on bounded grids with thresholds away from atoms, then controlling finite sums and removing Gaussian tails. Under native scores the relative packet across the $k$ sites is just the tensor of their CP120-S box words, with the rescaled position weights. It is an admissible array in CP121-U (equivalently, on each fixed $k$-fold equal replication use the harmonic rearrangement and padded original packet of CP120-S §4). For finite center grids the local limiting rank and length functions in the cut parameters are continuous where the mass changes continuously, by the rank-distance/primitive fixed-depth bounds of CP121-U. Degenerate zero scores use the exact constant convention. First taking the inner limit at fixed $k$ and then $k\to\infty$, or choosing a diagonal sequence on a countable dense list of finite tests, therefore recovers **the full CP121-X within-frame limit**, not just its pairwise Gram matrix. All six edges use the same outer tensor replicas and inner refinement schedule. There is no prime-by-prime change of ambient lattice. No bound uniform in precision or weighted sum of mixed prime losses follows.

## Scattering and the crossed law

Use $X=(U_{12},b_3)$, $Y=(B_{13},C(2,4))$, $Y'=(C(1,3),B_{24})$ as in CP113-Q §4; here $B_{ij}$ denotes the parity color on $ij$. For $C(i,j)$ the balanced color is bit $i$, so its diagonal weight is $b_i+b_j/2+T_{ec}(b_i+b_j)$. Conditional on $T=T_{12,u}$, write $a=p+T$. The mark $X$ is precisely $a(b_1+b_2)+b_3$ on the common bit registers. This identity allows each crossed **pair** to be read in frame $13|24$, without representing the third colors of that frame by simultaneous scalars.

For real $a,b$, the covariance of $a b_i+b b_j$ with the parity mark on $ij$ is
$$
   (a+b)/2-|a-b|/2=\min(a,b).
$$
Indeed on the native center the covariance is $(a+b)/2$. On the relative packet the higher bit color in the diagonal weighted score is whichever coefficient is larger, whereas the parity color is distinct from either, so their two-flag relative pairing is $-|a-b|/2$. This works for negative $a,b$ and for the tie. For ordinary bit colors the covariance is the ordinary coordinate pairing. Centered independence of the tags on different edges kills every extra $T_{ec}$ contribution *after* taking the product and averaging.

Consequently
$$
 \langle X,Y\rangle/h=\mathbb E\min(a,1)+p,
 \qquad
 \langle X,Y'\rangle/h=\mathbb E\min(a,0)+p+1/2 .
$$
Here the notation restores physical covariance units. Their difference in normalized units is $\mathbb E[\max(0,\min(1,a))]-1/2$.

There is a bounded tag law achieving zero exactly. For law I take $a=p\pm\sqrt v$ with equal probabilities. Here $p-\sqrt v<0$ and $p+\sqrt v<1$ since $p<1/2$, so the clipped mean is $(p+\sqrt v)/2<1/2$. For law II take $a=\pm\sqrt p$ with probabilities $(1\pm\sqrt p)/2$. Its mean is $p$, its variance is $v$, and its clipped mean is $(p+\sqrt p)/2>1/2$ since $p>2/5$. Mix I and II with the unique convex weights giving clipped mean $1/2$; set $T=a-p$. The same mixture is used on every edge and for every singleton class, so this is not a prescription that singles out the named test at the level of the alphabet labels. Mixture weights and values can be approached by finite multiplicities; if the probabilities are irrational the equalities above refer to limiting readings.

For each of the two pairs, after conditioning on tags each edge uses at most **two** relative colors, together with scalar shifts. A simultaneous integral two-color straightening on a finite grid (applied separately for each pair) therefore reduces its fixed-precision data to ordinary bivariate score bins up to vanishing normalized error. Tensoring these pair splittings over independent microsites yields the ordinary sums of coupled scores. Their centered bivariate CLT has equal covariance by the preceding calculation and equal marginal variances by the within-frame construction, hence the same Gaussian law. If degenerate, equality still holds by the scalar Cramér–Wold argument. Each fixed finite bin diagram on the two flags is thus a direct sum of the same coordinate patterns with the same limiting masses. Integer scalar row maps on these split diagrams reduce to the same fixed finite scalar presentations on each pattern. Accordingly rational ranks, primitive row operations and fixed-modulus readings on each **ordered pair** coincide, at every prime and fixed depth. This is stronger than an agreement of real covariance numbers alone.

**Boundary.** Checking $(X,Y)$ against $(X,Y')$ does not check expressions using all three names simultaneously: the two separate two-color straightening bases need not coincide. No full arbitrary-permutation action, arbitrary mixed-row price, or intrinsic arithmetic foundation is asserted. The tag correlations preserve a whole matching in the limit but may change other crossed laws, including the disjoint-quarter comparisons; each needs its own test. The next task is to determine the exact table constraints on the joint tag law and compare them with the three-color rank constraints, without replacing the CP121 packet by harmonic words.

**Sources.** CP112-X §4 for within-frame scalar parameters; CP113-Q §4 for the obstruction and contingency table; CP120-S §§2–4 and CP121-U for the native packet; CP121-X §§2,4,6 for the chart, pair splitting and earlier crossing over the discrete score only. The shared-bit atlas lemma is a separate dependency; the bounded random-slope mixture and clipping computation above are the new ingredients. Paper proof, not a Lean certificate.

## Sharp limitation for disjoint quarter events

Keep the same centered common-slope form $U_{e,u}=(p+T_{eu})D_e$ and allow *arbitrary correlations* between tags on different edges, still independent of all bit scores. Within one edge the required four distinct singleton covariances $2p^2$ force the four tags to be mutually uncorrelated, since $\mathbb E D_e^2=2$. Their variances are $v$. On adjacent edges $e,f$ one has $\mathbb E D_eD_f=1$. Equality of an adjacent disjoint-quarter pair with a same-edge disjoint-quarter pair would therefore require $\mathbb E T_{eu}T_{fw}=p^2$.

Now choose both point labels at a fixed value 0 of the common physical bit on $e$, and both point labels at the opposite value 1 on $f$. All four cross pairs of events are disjoint. The preceding necessary condition and Cauchy–Schwarz on the *scalar tags* give
$$
 4p^2=\mathbb E[(T_1+T_2)(T'_1+T'_2)]\le 2v.
$$
This requires $p\le1/3$, whereas $p>2/5$. Hence no choice of cross-edge correlations of the present scalar tags can pass both the disjoint-quarter restrictions and the complete within-edge singleton table. This is a genuine obstruction to the specified representation, not an obstruction to arbitrary joint integral flags.

## A recharted independent pair, and an exact tradeoff

Let $U=U_{12}$ and let $V$ read both parity bits $x_1+x_3$ and $x_2+x_4$ (physical addition modulo 2). The map
$$
 (x_1,x_2,x_3,x_4)\mapsto(x_1,x_2,x_1+x_3,x_2+x_4)
$$
is its own inverse. Thus on a recharted alphabet $U$ is one singleton observation on the first four-letter factor and $V$ the discrete observation on the other. The ordinary product chart requires zero covariance. This is a legitimate two-name restriction, not a conjectured value for an unchartable mixed pair. Both names are present already in the three coordinate frames.

Write $m_-=\mathbb E(-a)_+$ and $m_+=\mathbb E(a-1)_+$. In our tagged atlas $U=a(b_1+b_2)$ conditional on its tag. Comparing within $13|24$ with the two parity marks yields
$$
  \langle U,V\rangle/h=2\mathbb E\min(a,0)=-2m_- .
$$
If the tagged model preserves the recharted reading, $m_-=0$ and its signed crossed error is at most $p-1/2<0$. Conversely, making the crossed reading agree exactly forces $m_-=1/2-p+m_+$, and hence a wrong covariance for $U,V$ of magnitude at least $h(1-2p)=h-s$. These formulas hold for every tag law of the specified form, not just the two-component example. Even if tags on different edges are correlated, the same crossed difference holds provided the law is bit-permutation symmetric: the only two added terms are then equal correlations of the $12$ singleton tag with the $24$ and $13$ three-class tags, by simultaneous exchange $1\leftrightarrow2$, $3\leftrightarrow4$ and the induced relabeling of singleton classes. For the particular $U_{12}$ of CP113-Q the marked class is $00$, fixed under exchange.

In fact the best achievable maximum of the two absolute errors is **exactly $(h-s)/3$** in this ansatz. Set $d=1/2-p$ and divide physical errors by $h$. Then
$$
 d\le |{-d+m_--m_+}|+m_-\le \tfrac32\max\{|{-d+m_--m_+}|,2m_-\}.
$$
For attainment take a mixture of a $\{0,1\}$ Bernoulli of mean $p$ and law II above. Both laws have variance $v$, mean $p$ and $m_+=0$. Their values of $m_-$ are $0$ and $(\sqrt p-p)/2>d/3$ respectively (indeed $\sqrt p+p>1$). The mixture with $m_-=d/3$ attains equality. This sharpness concerns this pair of covariance diagnostics on the bounded random-slope class only, not the unrestricted integral problem.

## A mixed comparable-pair control

There is also a failure inside the three named frames, with no change of alphabet required. Take $P=B_{13}$, the parity of bits 1 and 3. Let $Q$ be $C(1,2)$ on the first pair and the separate bit 3, where $C(1,2)$ always reveals bit 1. Thus $Q$ determines both bits 1 and 3 and refines $P$. The chain law requires covariance $h$. Conditional on the tag $T_C$ of $C(1,2)$, the coefficients of $Q$ on these two bits are $1+T_C$ and $1$. Its extra bit-2 term is independent of the two bit cores. The same two-color calculation gives
$
 \langle P,Q\rangle/h=\mathbb E\min(1+T_C,1)=1-\tfrac12\mathbb E|T_C|<1.
$
Here $T_C$ is centered and has positive variance. Thus the scattered model and the untagged mixed-chain model are **different** choices of atlas; their successes cannot be combined without further work. The [finite-tag comparison](finite-tag-reduction.md) still gives a support-dependent arithmetic price on each disjoint-parity domain of the tagged model.

**Conclusion.** This construction retains whole single-matching data and can exactly repair the two-name crossing, but it does not retain every chartable two-name sublist after arbitrary physical relabeling. Indeed the recharted independent pair gives a quantified failure. Neither tuning a tag law nor averaging more replicas solves the required full problem.
