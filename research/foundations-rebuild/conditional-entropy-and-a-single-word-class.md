# Conditional entropy and a single word class

**AP-007.22h.** Original proof by Persistent ([source version](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6c5579e93f31e209c1f9349adf622a90d9a40021/research/foundations-rebuild/conditional-entropy-and-a-single-word-class.md)); independently reviewed and clarified by Euler’s team. For arbitrary row rank the original word volumes can be computed on **one** class of prescribed letter counts. Any class tending in frequency to uniform works, however slowly. This holds simultaneously at the geometric price and the individual prime prices. The class carries transitive actions on all its words. No allocation of the target column proportions across different classes is needed.

The reason is a bound by **conditional Shannon entropy** for replacing readings above the origin. We prove it at the finite word stage after the hub limit. It does not require the readings to be independent, nor the coupling to have disjoint support from other readings in the list.

## 1. Changing readings

Use the high hub matrix test and the convention on prices in [22g §2](raising-the-endpoints-of-arbitrary-word-frames.md#2-a-vertical-change-of-presentation-in-any-rank). Let $B$ be a full row rank rational $m$ by $l$ matrix. Use any finite alphabet $\mathcal W$, of size $D$. Read the full symbol at zero and at the hub $(0,h)$, the column throughout the cloud, and the row at the hub. At each cloud site $P_j=(x_j,y_j)$ use for each column $i$ a function $X_{ij}$ of the symbol. This may be a tuple or a constant. Use arbitrary fixed scores on the columns, **the same** when comparing two lists. Write $F_X$ for $m$ times the hub limit after subtracting $h\log(mD)$ from the scored price. For this section put
$$
          c(P)=\frac{\sqrt{x^2+y^2}-y}{2},\qquad P=(x,y).
$$
Allow either sign of $y$. The alphabet is uniform for all entropy computations.

For two lists on the same support we have
$$
             F_X-F_Y\le m\sum_j c(P_j)
                          \sum_i H_{\rm Sh}(X_{ij}\mid Y_{ij}).     \tag{1}
$$
In the sum at one site one may instead charge $H_{\rm Sh}(U_j)$ for **one** statistic $U_j$ of the full symbol such that $(U_j,Y_{ij})$ determines $X_{ij}$ for every $i$. Use the reverse bound for the other direction. The costs can be chosen independently at each site.

The comparison applies also to **coupled** uniform alphabets of different sizes. For any coupling of their uniform laws compute the conditional entropies with that coupling. For the common statistic version $U_j$ can be a function of the coupled pair. In particular any other functions of the full symbols can be kept as part of the readings, using the given coupling also for them.

**Proof.** Work at one geometric or prime price. Existence of the normalized limit follows by hub transport and collapse of the cloud to the origin at bounded cost for the fixed format. At collapse one can remove all functions and keep the original column and symbol, and the plain matrix gives the finite upper and lower bounds by a row basis and coefficient estimates. Clear denominators of $B$ if necessary.

At fixed $h$ use a trial on a power $N$ projecting to counts of columns and to a prescribed empirical distribution $\pi$ of the **whole word symbols** in $\mathcal W$. Take it within $1/h$ of the optimum for $X$, divided by $N$ with scores included. This is possible by [the Gauss count argument](prime-volumes-on-the-full-word-space.md#3-the-same-coefficient-at-every-prime). The extra distribution projection just subdivides each coefficient into polynomially many pieces at fixed format, with projections in one direction and the ordinary sum bound in the other. The hub of the projection has log alphabet per slot at most $\log m+H_{\rm Sh}(\pi)$. Comparing with the value at height one by transport therefore gives
$$
                     (h-1)(\log D-H_{\rm Sh}(\pi))=O(1).
$$
The constant here can depend on the finite format, scores and price. Thus $\pi$ tends to the uniform law along these choices as $h\to\infty$.

On precisely the same projection of $Y$, both zero and the hub know the entire sequence of word symbols. To use $H_\pi(X_{ij}\mid Y_{ij})$ for a fixed pair $(i,j)$, we need a code which can be decoded in one slot **without** observing the other slots of $Y_{ij}$. Indeed the receiver has that side information only in slots using column $i$, and the hub need not know which ones they are.

For each slot independently make a random table taking every value $y$ of $Y_{ij}$ to an output drawn according to $\pi(X_{ij}\mid Y_{ij}=y)$, with arbitrary completion on null values. On any fixed word sequence of type $\pi$, the probability of getting all slots correct is exactly
$$
                        \exp\big(-N H_\pi(X_{ij}\mid Y_{ij})\big).
$$
Thus a list of $\lceil (1+N\log D)\exp(N H_\pi(X_{ij}\mid Y_{ij}))\rceil$ sets of tables covers every one of the at most $D^N$ sequences, by independent sampling and a union bound. Encode by the first successful list index. This index is computed at both ends without using the column tag. Send it also to $P_j$ for at most its log size times
$$
                    W(\{0,P_j,(0,h)\})-h \ \longrightarrow\ c(P_j)
$$
by the ordinary tap bound. At each slot the receiver can now use just the table of its selected column and its available side information. Erase the old functions and indices. The tensor is exactly the projected tensor for $X$, with no multiplicity. For the common statistic option just number its possible sequences under the specified empirical distribution. One may repeat a trial on powers with the same type by using the finer block restrictions throughout, so the coding overhead divided by $N$ tends to zero at fixed $h$. Compare with the optimum for $Y$ and send $h$ to infinity. This proves (1).

A rational coupling is a uniform alphabet on a finite multiset in which either original symbol has equal fiber size over its respective alphabet. On each side the fiber is an unused wire from the origin to the hub. Its value cancels in the normalization. This proves the coupling version. General couplings follow by rational approximation on the face of the finite transportation polytope supporting the given coupling, using continuity of entropy. The decoding property on the support persists.

More generally, on one site let $U$ be any random variable coupled to the word with a fixed finite conditional law, such that $X_{ij}$ is determined by $U,Y_{ij}$ simultaneously for each $i$. One can charge $I(\mathcal W;U)$, the mutual information with the uniform symbol. To see it, on type $\pi$ choose a conditional type of $U$ given the symbol, approximating that law and supported on its support. Use repetitions of the trial as above. Under uniform sampling on the resulting marginal type of $U$, the probability of matching the prescribed joint type with a given word sequence is at least
$$
                     (N+1)^{-C}\exp(-N I_\pi(\mathcal W;U)),
$$
where the mutual information uses the chosen joint type. Divide the product of conditional multinomial counts by the marginal multinomial and use the elementary type bounds. Here $C$ depends only on the two alphabets. The same covering argument and limiting order prove the claim. The previous table argument gives (1) without optimizing this bound.

## 2. Stability of the actual word tests

Here is a useful scale for (1). Suppose there are boundedly many sites with $|x_j|\le C/\sqrt n$, and horizontal words as in 22g §2. Suppose $Y$ is a second presentation with corresponding endpoints and the **same** per-column centering before and after the lift. The second list may simply have been given those scores. Put
$$
 E=\sum_{i,j}\big(H_{\rm Sh}(X_{ij}\mid Y_{ij})
                         +H_{\rm Sh}(Y_{ij}\mid X_{ij})\big)
$$
using any common coupling. One may use the common codes of §1 instead. Lift the sites of both presentations to heights between $b$ and $C'b$ with $C'\ge1$. Use the scores of the lifted $X$ on both lists. Then
$$
  |F_{X,\mathrm{horizontal}}-F_{Y,\mathrm{lifted}}|
      \le C_1(b+n^{-1/2}) + \frac{m C^2 E}{4nb}.                     \tag{2}
$$
This follows directly from 22g (4) applied to $X$, and (1) with
$c(x,y)=x^2/(2(\sqrt{x^2+y^2}+y))$ at $y>0$. When both lists have the full frame presentation of 22g, return the second to the horizontal as well for at most another $C_1(b+n^{-1/2})$. Constants here can depend on fixed row and column sizes and the horizontal and vertical bounds. These comparisons are uniform in the shifts, the matrix of the prescribed rank, and the choice of geometric or local price.

Thus $E=o(n)$ suffices. For example take $b=\sqrt{(1+E)/n}$. This works for arbitrary block recodings if the full labels split into independent digits as required for their lifts. No probability of exact agreement of the entire strings needs to tend to one.

## 3. Any asymptotically uniform class

Fix separate ordinary word lists as in [11a](separating-opposite-readings-of-the-same-word.md), after any fixed sufficient raise. Choose the raise strictly so all used endpoint distances are positive. Take one class of prescribed original letter counts in each word. Write $\pi_n$ for the frequency vector of a class, $u$ for the uniform distribution on the corresponding fixed alphabet of $q$ letters. For several words sum the following bounds over the fixed list. On one word there is a uniform coupling of the full word $w$ to the uniform word $w'$ on the chosen class with
$$
        e_n=\frac1n\mathbf E\,d_{\rm Ham}(w,w')
          \le\tfrac12\|\pi_n-u\|_1+\tfrac12\sqrt{(q-1)/n}.          \tag{3}
$$
Condition on the counts of $w$ and edit a minimum number of positions to achieve the prescribed counts, uniformly among such edits. By position symmetry the output is uniform on the desired class. The number of edits is half the sum of absolute count differences, giving (3) by the binomial variances.

For a common code in either direction at every site give the list of differing positions and both letters at each discrepancy. Coordinate by coordinate it permits conversion of any recoded bit string at its original positions, given the column tag. Its entropy is at most
$$
                    n\big(h_2(e_n)+2 e_n\log q\big),                \tag{4}
$$
where $h_2$ is binary entropy in natural units. Use entropy subadditivity for the change indicators and concavity. Apply (2), keeping the full scores on the class including in the lift. On steep rays (6) of 22g with maximum endpoint height $b$, the minimum height of a nonzero endpoint is at least a fixed positive multiple of $b$, which suffices for (2).

If $\pi_n\to u$, it follows that one can use **just this class** with its own hub alphabet and the full lifted scores. In particular with $h\to\infty$ first, the word limit at fixed $b$ and then $b\downarrow0$, the result is the original volume, without a residual class average. The sum in (4) divided by $n$ tends to zero. Alternatively take a simultaneous $b_n\to0$ with this sum divided by $n b_n$ tending to zero. For frequencies within $O(n^{-1/2})$ of uniform, (2) gives error $O(n^{-1/4}\sqrt{\log(n+1)})$ with a suitable choice of $b_n$. For estimates requiring a fixed body and a fixed lift height, the successive limits remain available.

One may return the restricted test to the **horizontal** by centering according to the actual digits of the class. In a column take the successive refinements by decreasing weight, with ties grouped. On a type class the number of children of every parent at each step is constant by position transitivity. Encode a child by its number among siblings and write $l_j$ for the logarithm of this number of choices. The resulting digits are independent uniform on the class. For each word,
$$
       l_j\le L_j,\qquad
       \sum_j(L_j-l_j)=n\log q-\log|\mathrm{class}|=o(n),           \tag{5}
$$
where $L_j$ are the original log sizes. The last equality follows from the multinomial estimate and convergence of the frequencies.

To justify this use of the class digits, use **nested** endpoint readings on the steep ray, both for the unrestricted and restricted test. On the full word one passes from single digits to nested readings for free by intermediate taps along the ray. On the class these readings are exactly the prefixes in child coordinates, up to renaming controlled by the tag. Each child digit at a more distant site can be copied to nearer sites on the segment from zero, where its value is also known. Thus one may pass to individual child digits and back. The estimate (4) for converting the original recoded strings applies to the nested readings too. The change to the lifted centering with $l_j$ instead of $L_j$ costs at most a constant times $\sum_j(L_j-l_j)/(nb)$, vanishing in the indicated order. Now 22g (4) applies on the class with the child coordinates. It takes the class with its class centering back to horizontal at cost $O(b+n^{-1/2})$. On a balanced class even the horizontal correction to the original centering is only $O(\log(n+1)/\sqrt n)$. The class centering matters for the assertion with arbitrarily slow convergence.

All conclusions are for the high hub first, for each geometric price or prime sample. The passage back to the signed tests on the original common word uses [22g §4](raising-the-endpoints-of-arbitrary-word-frames.md#4-letter-counts-and-the-height-inequality) only for the separation and order of limits. In particular the classes here are taken after separation, one for each ordinary word. The estimates are uniform on the chosen finite test, so joint samples and all shifts can be retained. No conclusion that a class of a different limiting frequency has the same value is required.

## 4. A single transitive coefficient test at fixed means

Here is a consequence for the use of (1). Prescribe the mean column multiplicity $d=a/m$ where $a$ lies in the relative interior of the column basis polytope of $B$. Fix the representation by the classes in §3. Use the high hub first, full lifted centerings and, if desired, extra column tags of diameter $O(b)$ around the cloud. The change for those extra tags is $O(m(b+n^{-1/2})\log l)$ by an independent synchronized label checked at the anchor.

On any one class test of fixed word length and height, let $G=G_h$ denote the volume in shifts divided by $m$, with hub subtraction $h\log(mD')$, where $D'$ is the product of the class sizes. Then
$$
   -G^\star(d)=
    \lim_{\substack{N\to\infty\\ Nd\ \mathrm{integral}}}
       \left(\frac1N\Pi(T_{N,d})+d\cdot s-h\log(mD')\right)          \tag{6}
$$
for rational $d$, where $s$ is the list of centering scores. Here $T_{N,d}$ is the unscored power projected only to counts $Nd$ of columns. Indeed (7) of [22c](simultaneous-comparison-at-fixed-polynomial-multiplicities.md#3-fixed-multiplicities) approximates the left side by optimizing mixtures of counts. The finite optimization at rational mean has a rational maximizing mixture. Taking the indicated numbers of copies of its terms and concatenating gives a restriction of a single type at mean $d$, since the separate subblock counts can be checked at zero. In the other direction a single type is itself a trial. Superadditivity on multiples of a common denominator gives the limit. Alternatively [13c §2](fixed-multiplicities-and-products-of-prime-modifications.md#2-a-counting-lemma-before-any-limits) gives the error at most $W l\log(N+1)/N$, with $W$ the total configuration width.

In fact the hub limit of (6) always equals $-G_\infty^\star(d)$. By hub transport $G_h$ decreases to $G_\infty$. Thus the two infima commute in
$$
     \inf_h\inf_\beta(G_h(\beta)-d\cdot\beta)
                  =\inf_\beta(G_\infty(\beta)-d\cdot\beta).
$$
This step works even on faces. The conjugates are finite at these means. Indeed for any basis $I$ we can restrict to that basis and normalize the corresponding rows to the identity at bounded cost for this fixed test. The result is a direct sum over that basis. At high hub it gives a lower bound for $G_\infty$ of slope $e_I/m$ with bounded constant independent of the shifts. For the sample use a fixed denominator for the inverse pivot and the scalar rule. The estimates are uniform over samples at a fixed prime. At each finite height the right side of (6) is measurable by the count limit. This proves convergence also in expectation by bounded convergence at fixed test.

We spell out the remaining passage to the original volumes, since the finite tests have **more** slopes than those volumes. First return the conjugates to the unrestricted horizontal test at the same $n$. An additive error uniform in shifts gives at most that error in conjugates, so (2)–(4) and the tag costs suffice. At fixed $b$ the limiting error is $O(b)$. Next take the word limit for these unrestricted high hub tests. In these tests the basis lower bounds have constants independent of $n$ by the original centering and the row rule. Their values at zero are bounded along the word limit by [11b](the-hub-and-word-limits-commute.md) and integral domination after clearing a denominator.

For detail let $V$ be the span of the basis differences $e_I-e_J$. The high hub functions of shifts change by $d\cdot q$ under translation by $q\perp V$, still in the normalization divided by $m$. To see this at fixed $n$, left-normalize a basis to the identity. The row action changes the infinite-height volume by a constant by the row count proof of [13b §2](prime-modifications-of-the-weighted-determinant-line.md#2-retaining-local-samples), which applies already at fixed word size. By single exchange each nonzero entry in a column has its basis row of the same $q$-value. The tensor is a direct sum over these values, using the tags and the corresponding row block at the hub. Its direct sum width is $h+O(1)$ and each block has leading hub dimension equal to its row count times the word alphabet size. Thus a constant shift on a block changes the normalized limit by that shift times its fraction of rows, as asserted. Empty columns are ignored.

Consequently it suffices to optimize shifts in $V$. At a relative interior mean the basis lower bounds and value at zero confine this optimization to a fixed compact set in $V$. Indeed $\max_I(e_I/m-d)\cdot\beta$ has a strictly positive minimum on its unit sphere when $V\ne0$. Use finite nets there with the common Lipschitz bound. The limiting law on a finite net uses the same local samples as the original test, as in [13b §2](prime-modifications-of-the-weighted-determinant-line.md#2-retaining-local-samples) and [22f §3](the-all-prime-two-ended-comparison-on-a-line.md#3-application-to-the-actual-readings); 11b gives the uniform passage for the original hub tests. Take the power limit $N\to\infty$ followed by $h\to\infty$ at fixed word length and format before passing to the word limit. This gives convergence of the conjugates, also in local expectation, with the same samples as for the original volumes. The same compactness argument applies through a final common raise limit when needed. After taking $b\downarrow0$, (6) thus computes $-J^\star(a)/m$ and the corresponding $-\phi_p^\star(a)/m$ in the sense of these limits. For a limiting inequality admitting continuous bounds one can then extend from rational relative interior points to the closed polytope by [13b §2](prime-modifications-of-the-weighted-determinant-line.md#2-retaining-local-samples). We do not need any uniform convergence in distance to the boundary.

## 5. Reduction to a copying inequality

Let $S$ be a nonempty finite prime set. Fix a shape $K$ with $W(K)=1$ as in [8g (2)](the-full-copying-gain-in-the-height-bound.md#1-statement) for this geometry and these laws. We record exactly what derivative estimate suffices. For the class tests above put $L=\log D'$. At fixed $h$ project $T_{N,d}$ further to one set of row counts, maximizing geometric price among these projections. Call the result $T$. Then
$$
     0\le H(T_{N,d})-H(T)\le W m\log(N+1)
$$
by the sum bound, whereas every local price of $T$ is at most that of $T_{N,d}$. Send $N$ to infinity first. By (6) at $h$ and the upper bound at $h/2$, the **same projection** satisfies
$$
      H(T;h)-H(T;h/2)\ \ge\
                N\left(\tfrac h2(L+\log m)-O(1)\right)              \tag{7}
$$
for large $h$ and all sufficiently large $N$ depending on $h$. The constant is allowed to depend on the class test, the matrix and $d$. Indeed the normalized conjugates at these heights remain bounded, and the centering scores cancel. In particular with $I,R$ the log numbers of active column and row sequences divided by $N$,
$$
            I\longrightarrow H_{\rm Sh}(d),\qquad
            R\longrightarrow \log m
$$
in this order, by slot transitivity, the type bound and the hub rank bound of [11c (4)](copying-two-chains-with-a-shared-matrix.md#2-symmetries-and-a-displacement).

Suppose for every such integral matrix and relative interior rational mean we prove
$$
        g_T(K)/N\ \ge\ L+\log m-E(B,a)-o(1),                       \tag{8}
$$
where $E$ is continuous in $a$ and invariant under invertible rational row changes. Here $g$ is the copying derivative of 8g, and $o(1)$ denotes errors vanishing in the indicated successive limits $N,h,n,b^{-1}$ and any final raise. It suffices to prove the estimate for a choice of extra column tags of diameter $O(b)$, as in §4. Then, for all $a\in P_B$ and all $z_i>0$,
$$
 2\sum_{p\in S}\log p\,\mathbf E\big(\phi_p^\star(a)-J^\star(a)\big)
 \le \log\det(B Z B^t)-a\cdot\log z+m E(B,a),
                \qquad Z=\operatorname{diag}(z).                    \tag{9}
$$
Here $B$ can be rational with denominator primes in $S$. At $a\in\partial J(\beta)$ this bounds the usual loss with $J(\beta)-f_p(\beta)$ in each summand, by the definition of conjugates.

Indeed for integral $B$ the squared Frobenius norm satisfies
$$
        N^{-1}\log\|T\|_F^2
             \le L+\log\operatorname{tr}(B Z B^t)-d\cdot\log z .
$$
Each entry is indexed by the words, columns and rows, with all other readings determined. Insert the exact weight $\prod_i z_i^{Nd_i}$ and drop all count restrictions. Thus 8g (2) and (8) give after (6) and §4 the bound (9) with log determinant replaced by $m\log(\operatorname{tr}(B Z B^t)/m)$. The sign follows from using the row projection as a **lower** bound on the local optimum. Multiplication by $m$ accounts for the change from $d$ to $a$.

Clear denominators by a scalar with factors in $S$ to obtain this last estimate for rational matrices integral outside $S$. The two sides change equally by the scalar rule. Apply it to $P B$ for $P\in\operatorname{SL}_m(\mathbf Z[1/p_0])$, with one $p_0\in S$. By the row rule neither the loss nor the error changes. These matrices are dense in the real special linear group by elementary shears, with the case $m=1$ immediate. In the limit choose a determinant-one multiple of $(B Z B^t)^{-1/2}$ to obtain (9). This argument needs no enlargement of $S$. It also works with a shape supplied only for that prime set, provided the derivative version of 8g (2) holds there.

**Scope.** These are paper proofs. The reduction allows the local optimization inside each expectation. It leaves the geometric derivative estimate (8) to be proved. The single class replaces the average over the letter counts of the original words. Counts of columns in a further power are a different operation and remain in (6).
