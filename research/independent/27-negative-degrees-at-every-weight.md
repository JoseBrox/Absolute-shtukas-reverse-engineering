# IR25 — Simultaneous negative degrees at the original weights

BN-01 and BN-06, F0.5c. Use the actual all-channel indexed lattice, period and mixed comparison inputs of IR21 and IR22. At every retained even weight let $I_k$ be the index of the actual CB98 finite boundary lattice in the full scaled dual, and let $\mathcal D_k=\widehat{\deg}D_{\rm Deligne,k}$ be its degree with the original CB100 norm. Write $h=\log c$, $W=\log\operatorname{rad}(abc)$ and $K=\lfloor(1+h)^{1/5}\rfloor$ as in IR21. [IR21](23-abundant-positive-degrees.md) · [IR22](24-index-at-every-weight.md) · [Main pin a26553bc](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/a26553bc902baaeecc984869e18ca43cecc0be38) · [C39 pin 3a87dff](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/3a87dff68e9fc4bae46e994df17c5521a24142a9) · [A32 pin c79e72d](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/c79e72d0aa6e0c1473897feede7d03ab0b49c654)

**Theorem IR25.1, on the pinned arithmetic inputs.** For integers $D,m\ge5$, put

$$
P=2^m+3,\qquad a=3^D,\qquad c=P^D,\qquad b=c-a.
$$

Uniformly for even $4\le k\le\min(K,D-1)$, the actual degree satisfies

$$
\mathcal D_k\le -\frac hD
+O\left(\sqrt{1+h}\log(2+h)+k\log(2+k+h)\right).
\tag{IR25.1}
$$

In particular there are triples of arbitrarily large height on which every retained weight has negative degree and the sum of those degrees is at most $-(1/2-o(1))h$.

## The radical and a lower bound for the actual index

The integers $3,P$ are coprime, so $(a,b,c)$ is primitive, with $1\le a\le b$ and $c>32$. Since $P\equiv3\pmod{2^m}$, one has $2^m\mid b$. Thus the dyadic contact is active because $v_2(b)\ge5$, and the odd support of $a$ and $c$ supplies active contacts on those channels. All three channels are active. The odd part of $b$ is at most $b/2^m$, which gives $\operatorname{rad}(b)\le 2b/2^m$. As $\operatorname{rad}(a)=3$ and $\operatorname{rad}(c)=\operatorname{rad}(P)$,

$$
W-h\le\log\operatorname{rad}(P)-m\log2+\log6.
\tag{IR25.2}
$$

We show that the contribution $\log\operatorname{rad}(P)$ is paid by the finite index, up to the stated errors. Let $S_k$ be the normalization-exceptional set of CB47, with $\sum_{p\in S_k}\log p=O(k\log(2+k))$. For each prime $p\mid P$ the depth is $d=d_p=Dv_p(P)\ge D\ge k+1$. Retain the primes with $p\notin S_k$ and $p>2d$. At these primes A32 applies in its primitive-valuation chamber since $p\nmid 2d$, and both residues $d$ and $2d$ satisfy its excluded-node conditions. Put $M=k+1$ and let $j=j_{p,k}$ be the raw cyclotomic order, with $j=\infty$ when the bottom vanishes. The good-normalization multiplier on the bottom is a unit. A32's primitive-residue formula gives $b_{p,k}=1+\min(j,2d-M)$, with the possibility of one additional unit of order when the two leading contributions cancel. In particular $b_{p,k}\ge1$. [CB47 normalization set](../grh-comparison/28-cyclotomic-inverse-mass.md#cb47-all-noncyclotomic-exceptional-allowances-are-summable) · [A32 primitive-residue formula](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c79e72d0aa6e0c1473897feede7d03ab0b49c654/research/kummer-frobenius/A32/odd-primes.md#a-closed-order-formula-on-primitive-valuation-residues)

The lower bound follows directly from the basis and uses no cancellation test. In the actual Hodge coordinates let $V$ be the integral moment basis of A32 and $S=V\operatorname{diag}(p^{-n})$, $1\le n\le M$. After removing row units, the reduced columns of $S$ are unit multiples of $A(1/n)$ with $A(x)=(1,x,\ldots,x^k)^t$. Apply $S^{-1}$ first and then divide coordinate $n$ by $p^n$ to get integral lattice coordinates. The AP65.1 leading terms put $p^{-d}X$ at the node $1/d$, $p^{-2d}Z_{\rm an}$ at $1/(2d)$, and the bottom at $\infty$, each up to a unit in the row-scaled Hodge coordinates. The last coordinate of $S^{-1}p^{-d}X$ is a unit: if $d=M$ it is the last basis node, and if $d>M$ the determinant replacing the last column by $A(1/d)$ is a nonzero Vandermonde determinant modulo $p$. Thus $\operatorname{ord}_{L_p}X=d-M$. The bottom has raw valuation $M+j$ when nonzero, since the rank-one integral bottom in these coordinates has exponent $M$ by the same last-column test at $A(\infty)$. In the $S^{-1}$ coordinates each entry of $Z$ is therefore divisible by $p^{M+\min(j,2d-M)}$. In particular $Z$ is integral. The perturbation $H=X-r_pZ$ has the same order as $X$, since $v_p(r_p)=d$.

Every raw minor of $X\wedge Z$ has order at least $d+M+\min(j,2d-M)$. Passing from these coordinates to lattice coordinates divides a minor by at most $p^{2M-1}$, the greatest product of two distinct column denominators. The quotient order is the wedge order minus the order of $H$, because $H\wedge Z=X\wedge Z$ and the $H$-line is saturated before quotienting. This proves $b_{p,k}\ge1+\min(j,2d-M)\ge1$, including for primitive or vanishing bottom. [IR22 local coordinate convention](24-index-at-every-weight.md#2-a-constant-error-at-good-primes-above-twice-the-depth) · [AP65.1 at C39](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3a87dff68e9fc4bae46e994df17c5521a24142a9/research/additive-period-geometry/39-faithful-marked-quotient.md#ap65a-the-two-actual-vectors-and-cancellation-at-2) · [AP69 marked-kernel normalization](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3a87dff68e9fc4bae46e994df17c5521a24142a9/research/additive-period-geometry/42-all-active-inverse.md#ap69a-normalize-the-actual-marked-kernel-including-at-2)

The sum of $\log p$ over discarded primes of $P$ with $p\le2d_p$ is $O(\sqrt{1+h}\log(2+h))$. To see this, split at $Y=\sqrt{1+h}$. The primes up to $Y$ contribute at most $Y\log(2+Y)$ by counting integers. For larger primes under this constraint, $d_p>Y/2$, so their log sum is at most $2\sum_{p\mid P} d_p\log p/Y=2h/Y$. Hence the retained primes account for

$$
\log\operatorname{rad}(P)-O\left(\sqrt{1+h}\log(2+h)+k\log(2+k)\right)
$$

of the log radical. No distribution estimate for the prime factors of $P$ is used.

Write $Q_p^0=p^{a_{p,k}}\mathbb Z_p\bar z$ in the rational CB41 generator with $f(\bar z)=1$. By CB41.1, $a_{p,k}\ge-v_p(G_*)-v_p(u_0)$ with $u_0\in\{1,3\}$, and $\log G_*=O(\log(2+h))$. The actual local CB98 index exponent is $a_{p,k}+b_{p,k}^{\rm mix}$. The order $b_{p,k}^{\rm mix}$ in the full mixed lattice is at least $b_{p,k}$, since that lattice contains the zero-valuation quotient image. Thus each retained prime contributes at least $1-v_p(G_*)-v_p(u_0)$, while the actual index exponents at all other primes are nonnegative. It follows that

$$
\log I_k\ge \log\operatorname{rad}(P)
-O\left(\sqrt{1+h}\log(2+h)+k\log(2+k)+\log(2+h)\right).
\tag{IR25.3}
$$

This estimate uses the original indexed source and full mixed evaluation lattice, including the CB41 source allowance. [CB41.1](../grh-comparison/23-weight-four-real-quotient.md#all-place-rational-comparison-at-weight-four) · [CB49 mixed enlargement](../grh-comparison/29-mixed-extension-lower-bound-test.md#cb49-exact-order-in-the-full-mixed-integral-image) · [CB98 finite index](../grh-comparison/91-compact-support-and-jet-determinants.md#cb98-the-compact-support-detector-as-an-exact-common-rational-evaluation-line)

## The degree and simultaneous obstruction

On the real full-rank domain of IR21, the CB100 determinant identity with the original CB41/46 regulator gives the two-sided formula

$$
\mathcal D_k=W-h-\log I_k+O\bigl(k\log(2+k+h)+\log(2+h)\bigr).
$$

The real error includes the actual factor $-\log\|\eta\|$, and replacing the active radical by $W$ costs at most $\log2$. Substitute (IR25.2) and (IR25.3). The log radical of $P$ cancels and the main term is $-m\log2=-h/D+O(1)$, since $P=2^m(1+3\cdot2^{-m})$. This proves (IR25.1). [CB46 all-weight rank and norms](../grh-comparison/27-all-weight-real-rank.md) · [CB100 original Deligne norm](../grh-comparison/95-real-deligne-compact-support-and-second-digit.md#2-the-real-metric-obtained-from-the-dual-coefficient)

For any prescribed finite set of even weights at least four, fix $D$ larger than all of them and let $m$ tend to infinity. Eventually $K$ contains every prescribed weight, and (IR25.1) gives $\mathcal D_k\le-h/D+o(h)$ simultaneously on that set. In particular $D=5$ already contradicts a uniform $-o(h)$ lower bound at weight four. The same choice of a fixed $D$ just above any other fixed weight gives a linear negative degree at that weight.

To cover the whole weight interval on one sequence, let $D$ tend to infinity and take

$$
m_D=\left\lfloor\frac{(D-1/2)^5-1}{D\log2}\right\rfloor.
$$

Then $m_D\asymp D^4$ and $1+h$ differs from $(D-1/2)^5$ by at most $D\log2+o(1)$, because the floor costs at most $D\log2$ and $D\log(1+3\cdot2^{-m_D})=o(1)$. For all sufficiently large $D$ we have $(D-1)^5\le1+h<D^5$, so $K=D-1$ and $h\asymp D^5$. The error in (IR25.1) is $o(h/D)$ uniformly in $k\le K$. Thus every original even weight $4\le k\le K$ satisfies

$$
\mathcal D_k\le-(1-o(1))\,h/K.
$$

Summing over the $K/2+O(1)$ original weights gives at most $-(1/2-o(1))h$. A retained subcollection with at least $\delta K$ weights, for fixed $0<\delta<1/2$, has sum at most $-(\delta-o(1))h$. This excludes a uniform unnormalized $-o(h)$ lower bound for a positive fraction of the original degrees. It also excludes uniform positivity after selecting even one weight freely from the whole interval.

## The cost of a rational section of the squared detector

Use the actual finite lattices as unit balls and the CB100 real norm at infinity. For every $v\ne0$ in the rational line $D_{\rm Deligne,k}^{\otimes 2}$, the product formula gives

$$
\sum_{p\le\infty}\log\|v\|_p=-2\mathcal D_k,
\qquad
\sum_{p\le\infty}\log^+\|v\|_p\ge-2\mathcal D_k.
\tag{IR25.4}
$$

Indeed the sum of the signed logarithms is independent of the rational generator, and is the negative degree of the squared line. If $v$ is integral at every finite prime, the finite logarithms are nonpositive and $\log\|v\|_\infty\ge-2\mathcal D_k$. At a fixed weight the constructed family therefore forces total positive logarithmic cost at least $(2/D-o(1))h$ for any nonzero rational section. For the tensor product of the squared lines over a retained set of at least $\delta K$ weights in the growing sequence, the same argument gives at least $(2\delta-o(1))h$, by additivity of degree. For the product of the unsquared lines the corresponding constant is $\delta$.

For BN-01, a proposed rational cup projected into the squared line must retain the norms and degrees of its actual source. If a rational comparison $f$ sends a source vector $s$ to a nonzero section, then $\log^+\|f(s)\|_p\le\log^+\|f\|_p+\log^+\|s\|_p$ at each place, so (IR25.4) bounds the combined local costs from below. For a nonzero map from a metrized source line $S$, the signed sum of the local map logarithms is $\widehat{\deg}S-2\mathcal D_k$. A compensated comparison therefore requires its own control of source degrees and local map norms. [BN-01](../../BOTTLENECKS.md) · [CB100 squared-detector target](../grh-comparison/95-real-deligne-compact-support-and-second-digit.md#2-the-real-metric-obtained-from-the-dual-coefficient)

IR24 establishes simultaneous positivity at the original weights outside a counted exceptional set. The growing sequence constructed above lies in that exceptional set, and gives an explicit obstruction to replacing the exceptional count by uniform positivity. A per-weight uniform $-o(h)$ lower bound for weights tending to infinity and the abc inequality remain open. [IR24 simultaneous positivity](26-positive-degrees-at-every-weight.md)
