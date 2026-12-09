# AP112. A family with a controlled inverse at every active prime

The triples constructed here have three finite contacts of order comparable to height and a real cusp height comparable to height. Every remaining prime has depth below a chosen threshold. On the local comparison inputs of CB39/47 and AP70 this controls the full mixed active-place inverse simultaneously across weights and primes. The radical deficit estimate is one-sided. A positive deficit on these triples and the large-prime tail on the distinct CB55 logistic triples remain open.

## Arithmetic construction

Let $m\to\infty$, $a=3^m$, $X=a^2$, and $H=\log X$. Take an integer $D=D(H)\to\infty$ with $D\le H^{1/5}/8$ for large $m$. Set

$$
 Y=\tfrac12(H-2H/D),\quad u=\lfloor Y/\log 2\rfloor,\quad
 v=\lfloor Y/\log 5\rfloor,\quad B=2^u,\quad C=5^v.
$$

In $X\le b\le2X$ take the single residue class

$$
 b\equiv B\pmod{2B},\qquad b\equiv-a+C\pmod{5C},\qquad b\equiv1\pmod3,\qquad c=a+b.
$$

The moduli are coprime. Their product $Q=30BC$ has $\log Q=H-2H/D+O(1)$. The number $N$ of candidates is $X/Q+O(1)\asymp \exp(2H/D)$. Each triple is primitive since $\gcd(a,b)=1$. Its exact contact valuations at the three fixed primes are $v_3(a)=m,\ v_2(b)=u,\ v_5(c)=v$. In particular all three channels are active for large $m$.

**Counting claim.** A proportion $1-o(1)$ of the candidates satisfies $v_p(abc)<D$ for every $p\ge7$. For each such prime $p$, the two bad residues of the progression parameter modulo $p^D$, for $p^D\mid b$ or $p^D\mid b+a$, are distinct since $p\nmid aQ$. At most $2(N/p^D+1)$ candidates lie in them. A contributing prime is at most $(3X)^{1/D}$. Hence the discarded fraction is at most

$$
 2\sum_{n\ge7}n^{-D}+
 \frac{2(3X)^{1/D}}{N} = O(6^{1-D}+e^{-H/D}).
$$

This bounds all growing primes at once. It supplies infinitely many triples and an elementary deterministic construction by testing a finite progression.

Write $h=\log c=H+O(1)$. The real cusp height $\log(c/\min(a,b))=h/2+O(1)$. The corrected contact depths at the fixed primes are $d'_2=u-4,d'_3=m,d'_5=v$ in the CB55 convention. Each $d'_p\log p=(1/2+o(1))h$ there. At every other active place the depth is less than $D$, by primitivity and the counting claim. Also

$$
 \operatorname{rad}(abc)\le 30\,bc/(BC),\qquad
 h-\log\operatorname{rad}(abc)\ge-2H/D-O(1).
$$

This uses $\operatorname{rad}(a)=3$, $\operatorname{rad}(b)\le2b/B$, and $\operatorname{rad}(c)\le5c/C$. Every prime divisor is active for this triple, including $2$ since $u>4$, so $R_*=\operatorname{rad}(abc)$. The lower bound allows either sign for the deficit.

## Intrinsic orders and active-place inverse costs

The CB62 intrinsic orders $j^0_{p,k}$ vanish at $p=3,5$ for every positive even $k$. All even weights at 3 lie on its trivial tame branch. For 5 the trivial branch likewise has order zero. The only other even branch is 2 modulo 4. Its mod-5 intrinsic specialization is a unit by the CB62 irregular-index test at $p-1-b=2$, since $B_2/2=1/12$ is a 5-adic unit. Equivalently CB53's alternating sum at that branch is $\tfrac12\sum_{r=1}^4(-1)^r r^{-3}=1\pmod 5$, and 5 does not divide $2^k-1$ on this branch. Thus the raw orders at 3 and 5 are exactly $v_p(2^k-1)$ by CB62. Their combined weighted cost is at most $k\log 2$. At 2 the raw order is always zero by CB53's separate dyadic input.

Use the original AP20 cutoff $K_*=\max(2,\lfloor(1+h)^{1/5}\rfloor)$. For every even $2D\le k\le K_*$ let $S_k$ be exactly CB47's normalization-exceptional set. For large $m$ the three fixed primes already lie in $S_k$. At each active prime outside $S_k$ the good-normalization and shallow-depth hypotheses of CB39 hold, since $2d'_p<2D\le k$. The reduced inverse order is zero there, regardless of cyclotomic vanishing. At the exceptional primes apply (47.1) and the independently summed ordinary allowances (47.2). The residual contribution satisfies

$$
 \sum_{p\in S_k,\ \mathrm{active}}\min(j_{p,k},d'_p)\log p
 \le k\log 2+D\sum_{p\in S_k}\log p
 =O\big(k+Dk\log(2+k)\big).
$$

The CB41 comparison with the original indexed source costs $O(\log D_k+\log G_*+1)$, with $\log D_k=O(k\log(2+k))$ and $\log G_*=O(\log(2+h))$. In passing from the reduced inverse to the actual mixed integral images, AP70.5 adds at most $\log D_k+\log M'$, where $M'$ is the lcm of all the positive $d'_p$. Here

$$
 M' \mid (u-4)mv\,\operatorname{lcm}(1,\ldots,D),
 \qquad \log M'=O\big(\log(2+h)+D\log(2+D)\big).
$$

This pays the local mixed cost even at good shallow primes. On these project inputs, the full active-place inverse operator cost satisfies

$$
 B^-_{k,\mathrm{act,mix}}=O\big(k^2\log(2+k)+\log(2+h)\big)
 = O\big(h^{2/5}\log(2+h)\big)
 = o\big(\sqrt h/\log(2+h)\big).
$$

The constants are uniform over these triples and retained weights. The unnormalized sum of these inverse bounds over every retained even weight is $O(h^{3/5}\log(2+h))=o(h)$. These statements concern the active finite places and their specified source comparison. They leave the inactive-place arithmetic comparison and the independent adelic lower bound open.

For $D=\lfloor H^{1/5}/8\rfloor$ all even weights in $[K_*/2,K_*]$ satisfy $k\ge2D$, and the deficit lower bound is $-O(h^{4/5})$. One may take this top band directly. Its middle-depth window is empty for every fixed $A\ge2$ and all sufficiently large $m$, since all ordinary depths are $<D<K_*/4+O(1)$ and the three fixed depths grow linearly in $h$. An even integer lower endpoint $L=2\lfloor K_*/4\rfloor$ gives the same conclusion for the even band $[L,2L]$. Choosing $D\to\infty$ with $D=o(H^{1/5})$ instead retains a fraction $1-o(1)$ of the even weights through the original cutoff and gives deficit at least $-o(h)$. On the top band, at any prime cutoff tending to infinity and $A\ge2$, the entire CB66/AP101 deep high-order tail is eventually zero. The comparison estimate is deduced directly place by place.

**Verification and references.** The progression theorem, the error estimate and the radical bound follow from the elementary proofs above. No numerical experiment is used for their asymptotics. The actual cohomological order and metric interpretation uses the pinned [CB47](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/7993b45df84958334d1f552ddeb80c40e0359a21/research/grh-comparison/28-cyclotomic-inverse-mass.md), [CB53](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/7993b45df84958334d1f552ddeb80c40e0359a21/research/grh-comparison/31-coleman-orders-effective-abundance.md), [CB55–56](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/7993b45df84958334d1f552ddeb80c40e0359a21/research/grh-comparison/32-logistic-exterior-benchmarks.md), [AP70](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/bc9ac8605ebba27c851a911944584b6e4ae51ebf/research/additive-period-geometry/43-mixed-coefficient-quotient.md) and [AP105/CB62 unsmoothing](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/bc9ac8605ebba27c851a911944584b6e4ae51ebf/research/additive-period-geometry/58-class-number-averaging-and-marked-lifting.md). No independent comparison-theorem or kernel verification is claimed.
## An arbitrary prescribed growing prime as the sole unbounded tail term

The same construction isolates one variable prime on actual arithmetic triples. Fix any prime $p\ge7$ and $d\ge1$ along a sequence with $H=2d\log p\to\infty$. Take $a=p^d,\ X=a^2$, the same $D,B,C$, and the same two progression conditions at 2 and 5. Omit the congruence at 3. Since $p\nmid10BC$, the proportion of progression candidates with $p\mid b$ is at most $1/p+1/N$. Delete these to ensure primitivity. At every $q\notin\{2,5,p\}$, including $q=3$, exclude $q^D\mid bc$ as before. The bound by $2\sum_{n\ge3}n^{-D}+2(3X)^{1/D}/N=o(1)$ is uniform in $p,d$. Consequently at least a proportion $1-1/p-o(1)$ realize the exact joint properties

$$
 d'_p=d,\quad d'_2=u-4,\quad d'_5=v,\quad d'_q<D
 \ \text{at every other active prime},\qquad h=2d\log p+O(1).
$$

All three channels are active and the real cusp height remains $h/2+O(1)$. Now $\operatorname{rad}(abc)\le10p\,bc/(BC)$. Thus the deficit is at least $-2H/D-\log p-O(1)$. With $D=\lfloor H^{1/5}/8\rfloor$ and $d\gg H^{1/5}$ this is $-O(h^{4/5})$.

On any actual same band $W=[L,2L]\cap2\mathbf Z$ with $D<L/2$ and $d\ge AL$, take a prime cutoff $5<B_0<p$ and integer layer threshold $t\ge0$. The normalized AP101 higher-layer mean is exactly

$$
 \frac{T_t(W)}h
 =\frac{d\log p}{h}\frac1{|W|}\sum_{k\in W}
             \frac{(\min(d,j^0_{p,k})-t)_+}{d},\qquad
 \frac{d\log p}{h}=\tfrac12+O(1/h).
$$

The equality follows term by term since every other prime above the cutoff has depth $<D$, including on any weights where its intrinsic class vanishes. It gives a necessary one-prime test for a uniform bound on all triples and all such admissible bands. At the top band the three designated contacts lie at or above its deep threshold for large $H$ when the selected $p$-depth satisfies $d\ge AL$ and $A$ is fixed. For the CB58 fixed-tolerance selection one can instead choose $D=o(H^{1/5})$ and $d\ge AK_*$; every one of its finitely many candidate bands then has $D<L/2$, and the equality applies simultaneously to each. In a formulation allowing an existential choice of band this tests the existence of a suitable band for the prescribed prime. No lower bound is claimed for its actual intrinsic tail. In particular these triples isolate the arithmetic difficulty without furnishing a counterexample to the sought uniform bound.

## AP113. Exact interpolation and the information in the class-number anchor

[CB71](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6dc5482bccb8d4d33c7baf922f5de291d8227606/research/grh-comparison/46-cyclotomic-finite-twist.md) already gives the arbitrary-weight, arbitrary-precision test using a shared Bernoulli table through index $r(p-1)$. The additional conclusions here are the factorial gain in precision from the same ordinates, its optimality for integral bounded measures, and the obstruction from one-point anchors.

The following finite-precision calculation applies at every odd prime, on every nontrivial even branch, for every positive even weight. It also gives an obstruction to using the one-point class-number data alone to bound the unrestricted tail.

On branch $b\ne0$ use the intrinsic unsmoothed measure $\nu_b$ of AP105a/CB62, normalized by $G_b(-1)=B_{1,\omega^{-b-1}}$. With the natural action convention, the Iwasawa algebra of $1+p\mathbf Z_p$ is $\mathbf Z_p[[T]]$, with $[1+p]=1+T$. The tame component is one copy of this algebra. Thus a single $A_b(T)\in\mathbf Z_p[[T]]$ gives $G_b(s)=A_b(t_s)$ for $t_s=(1+p)^{-s}-1$. This uses the inverse character of CB53. On any nontrivial even branch the minimum of $v_p(A_b(t_k))$ and a requested depth is exactly the corresponding truncation of $j^0_{p,k}$.

**Sharp one-point bound.** Write $C_b=B_{1,\omega^{-b-1}}$, $a_b=v_p(C_b)$, and let $k>0$ be even in branch $b$. Among all bounded integral measures on that branch with this exact anchor, the possible evaluations at $k$ are precisely

$$
 C_b+p^{1+v_p(k+1)}\mathbf Z_p .
$$

Indeed $t_{-1}=p$, and $A(T)-C_b=(T-p)Q(T)$ for some $Q\in\mathbf Z_p[[T]]$. Dividing at a point in $p\mathbf Z_p$ is integral by the difference-of-powers identity and coefficientwise $p$-adic convergence. Conversely every constant $Q\in\mathbf Z_p$ occurs. The odd-prime lifting-the-exponent formula gives $v_p(t_k-p)=1+v_p(k+1)$. Hence the actual order $j^0_{p,k}$ equals $a_b$ whenever $a_b\le v_p(k+1)$.

For $p>2L+2$, each even weight in $[L,2L]$ has a distinct nontrivial tame branch and $p\nmid k+1$. For any branch with $a_b\ge1$ one may select a linear $A(T)$ attaining zero at that weight and keeping the exact anchor at $-1$. For every branch with $a_b=0$ the order must be zero. Tame idempotents allow all these choices at once. In particular the entire ordinary-irregular subset of that band can have identically zero specializations in a family of measures with the exact same class-number anchors and integral measure structure. These choices are realized even among norm-coherent local elements. Sharifi's Coleman exact sequence over $\mathbf Q_p$ has kernel $\mu_{p-1}\times\mathbf Z_p(1)$ and cokernel $\mathbf Z_p(1)$; the prime-to-$p$ factor disappears after pro-$p$ completion and $-1$ acts by $-1$ on the latter two terms. Each even component is therefore an integral isomorphism as in CB53. Add the inverse Coleman images of the nontrivial-branch differences to the original uniformizer tower in its completed Kummer module. This preserves its valuations and trivial tame component. The construction changes the distinguished element $(1-\zeta_{p^n})_n$; it is an obstruction to deduction from the one-point data, and gives no vanishing claim about the distinguished element. [Sharifi, Theorem 5.4.31](https://www.math.ucla.edu/~sharifi/notes/iwasawa-ch05.html)

**An ordinary Bernoulli test at arbitrary precision.** Choose any $r\ge1$ and put

$$
 J=\left\lfloor\frac{k}{p-1}\right\rfloor+1,\quad
 N=J+r-1,\quad n_j=j(p-1)-k,\quad g=(1+p)^{p-1}.
$$

For $J\le j\le N$ all $n_j$ are positive even integers at most $r(p-1)$. With the above sign,

$$
 A_b(t_{-n_j})=(1-p^{n_j-1})\,B_{n_j}/n_j=:V_j.
$$

This follows from the actual smoothing identity of AP105a and the negative-argument alternating moment (CB54.1). At $s=-n_j$, its smoothing factor is $2^{n_j}-1\ne0$. Cancelling this factor in the characteristic-zero equality gives the stated unsmoothed ordinates, which are integral because they are values of $A_b$. No fixed-precision division by an Euler factor is necessary.

Define rational weights

$$
 w_j=\prod_{\substack{J\le i\le N\\i\ne j}}
              \frac{1-g^i}{g^j-g^i},\qquad
 E=r+v_p\!\left(\frac{N!}{(J-1)!}\right).
$$

Then for every positive even $k$ on a nontrivial branch,

$$
 \boxed{\quad G_b(k)\equiv\sum_{j=J}^N w_j V_j\pmod{p^E}.\quad}
$$

In particular one ordinary rational Bernoulli table through $r(p-1)$ suffices for all weights at the prime and precision at least $r$, even for arbitrarily large $k$. The trivial branch has $j^0=0$ separately. Shared tables can be used across several primes by taking the largest index needed.

To prove the formula, divide successively at the distinct $t_{-n_j}\in p\mathbf Z_p$. Newton interpolation gives an integral polynomial $P$ of degree $<r$ with these ordinates and

$$
 A_b(T)=P(T)+\prod_{j=J}^N(T-t_{-n_j})\,Q(T),
 \qquad Q\in\mathbf Z_p[[T]].
$$

Since $1+t_{-n_j}=(1+t_k)g^j$, Lagrange interpolation gives $P(t_k)=\sum_j w_jV_j$. The error product has valuation exactly $\sum_j(1+v_p(j))=E$, by the odd-prime power valuation formula. Each $w_j$ is independently integral. Indeed the same power valuation formula cancels the $r-1$ constants in numerator and denominator and leaves

$$
 v_p(w_j)=v_p\!\left(\binom Nj\binom{j-1}{J-1}\right)\ge0.
$$

Adding any constant multiple of the monic product to $P$ preserves the exact ordinates and ranges over the full disk $P(t_k)+p^E\mathbf Z_p$. Thus the displayed precision is sharp for integral bounded measures given precisely those $r$ anchors. More information about the distinguished cyclotomic measure can give more precision. The congruence computes any specified finite layer of the genuine large-prime statistic; it supplies no asymptotic estimate on the frequency of large valuations.

**Independent computation.** The accompanying standard-library script checks the exact rational Bernoulli interpolation against CB53's direct enumeration of the alternating residue-class measure, dividing out the smoothing factor at sufficient extra precision. Across nine odd primes from 5 through 37, 322 exact residue comparisons passed, including 16 with $E>r$, eight with nonunit smoothing and two with nonunit intrinsic result. Each Lagrange coefficient was independently checked against the binomial valuation formula. Run with Python 3 and the filename check_bernoulli_interpolation.py. The experiment checks the finite identities at those inputs. The general formula follows from the interpolation proof.

