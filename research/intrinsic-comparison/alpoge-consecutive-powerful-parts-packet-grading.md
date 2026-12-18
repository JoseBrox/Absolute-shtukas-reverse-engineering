# Consecutive powerful parts: exact packet grades and the missing global radical input

**Status.** On the actual consecutive-integer configuration in Alpöge's further `ExplicitAbcConsequences` theorem, the marked packet fragment recovers an exact prime/depth overlap, including its Smith group and a sharp global correction to the source's elementary product inequality. This does not recover the source's height-to-radical lower bound. Even exact hidden-correlation profiles at all primes and comparable height can coexist with a large gap in the powerful parts and in the radical.

## 1. Actual sources and the separate hypotheses

Use [Sutherland's verified Further theorem, `ExplicitAbcConsequences`](https://math.mit.edu/~drew/alpoge-anon-claude/further/index.html#explicitabcconsequences) and the readable primary source at commit `91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14`. The [definition of `IocCondition`, lines 87–89](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/further/statements/ExplicitAbcConsequences.lean#L87-L89) and [actual theorem assembly, lines 12–15 and 32–40](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/05-szpiro-fueter-polya-faltings-cosets/src/P/AbcPolynomialMethod/TowerConstants/AbcStatementTower.lean#L12-L40) concern the product of the **individual** powerful parts of \(n+1,\dots,n+k\) (not the powerful part of their product). The exact proof chain inspected is:

1. [`HprodPrimeFactors.lean`, lines 12–42](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/05-szpiro-fueter-polya-faltings-cosets/src/P/ExplicitAbcCorollaries/PowerFreeValueCounts/HprodPrimeFactors.lean#L12-L42), Git blob `01e9104b82e0fc5959926e373f8d87b3b828e4da`: compares the two powers of each individual prime.
2. [`IocMemIoc.lean`, lines 12–21](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/05-szpiro-fueter-polya-faltings-cosets/src/P/ExplicitAbcCorollaries/PowerFreeValueCounts/IocMemIoc.lean#L12-L21), blob `3fd9d68fce6d179ebf9cf15c7e0c0fbe1b38be92`: multiplies the individual inequalities and replaces a product of radicals by the radical of the product.
3. [`IocNaturalRadical.lean`, lines 25–60](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/05-szpiro-fueter-polya-faltings-cosets/src/P/ExplicitAbcCorollaries/PowerFreeValueCounts/IocNaturalRadical.lean#L25-L60), blob `6b55e556d474777558747f8c2312d1f106a5c6fb`: applies a **separate** radical lower bound and the elementary upper bound for the product. [`ArithmeticExplicitInequalities5.lean`, lines 16–25](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/05-szpiro-fueter-polya-faltings-cosets/src/P/ExplicitAbcCorollaries/PowerFreeValueCounts/ArithmeticExplicitInequalities5.lean#L16-L25), blob `7fd43f3f382ba79857c281da7de7846e622966b6`, visibly imports this lower bound from the supplied arithmetic condition via the falling-factorial polynomial.

These are actual proof bodies rather than names from the Further list. We did not replay the Lean verification. The comparisons below refine the finite elementary steps 1–2, not the global arithmetic condition from step 3.

## 2. Exact hidden correlation at each prime and each depth

Write \(x_i=n+i\) for \(1\le i\le k\), and \(P=\prod_i x_i\). Put \(v_i=v_p(x_i)\), \(m_j=m_{p,j}=\#\{i:v_i\ge j\}\), and fix a cap \(H\) with \(a_i=\min(v_i,H)\). The local evaluations \(x_i\) depend on **one** input \(n\): changes of \(n\) translate all slots by the same diagonal change. At the marked congruence depths \(a_i\), the joint noise image is the diagonal in \(\prod_i\mathbf Z/p^{a_i}\). Thus the exact difference between freely independent slots and the common diagonal packet is the quotient
\[
 W_{p,H}=\Big(\prod_i\mathbf Z/p^{a_i}\Big)\big/\Delta(\mathbf Z/p^{\max_i a_i}). \tag{1}
\]
This is an actual finite quotient/noise observation in the sense of [the marked packet fragment](glazer-finite-packet-quotient-fragment.md); its coordinate marginals have no visible quotient. Translation offsets \(i\) do not change its group. A marked maximum slot \(i_0\) splits the diagonal: subtract its reduction in every other slot, yielding exactly \(\prod_{i\ne i_0}\mathbf Z/p^{a_i}\), compatibly as the cap \(H\) varies when one full-depth maximal slot is retained. Thus the lost length at depth \(H\) and its grade increments are
\[
 \ell_p(W_{p,H})=\sum_i a_i-\max_i a_i
   = \sum_{j=1}^H(m_j-1)_+. \tag{2}
\]
In particular the **first** grade is precisely the exponent of \(p\) in the multiplicity overlap \(\prod_i\operatorname{rad}(x_i)/\operatorname{rad}(P)\). Higher grades are genuine additional overlap of deep congruences; they must not be charged to the radical, which discards multiplicities.

The count in a block gives \((m_j-1)_+\le\lfloor(k-1)/p^j\rfloor\), so in full depth
\[
   \sum_p\ell_p(W_{p,\infty})\log p\le\log((k-1)!),
   \qquad
   \frac{\prod_i\operatorname{rad}(x_i)}{\operatorname{rad}(P)}
        \mid \prod_p p^{\lfloor(k-1)/p\rfloor}. \tag{3}
\]
Both are sharp, with all finite prime-grade bounds jointly attained, by \(n+1=(k!)^2\) when \(k\ge2\). For \(p\le k-1\), this first entry has valuation strictly larger than every \(1\le i-1\le k-1\); therefore \(v_p(n+i)=v_p(i-1)\) for the remaining slots. For \(p>k-1\) no prime can divide two slots. This is one genuine global integer block, not independently fitted congruence marginals. In contrast the maximizing *slot* in the Smith splitting need not be the same at every prime (already the block \((2,3)\)); there is no unmarked right to use a single physical endpoint as the maximal-depth pivot everywhere.

## 3. Sharp block correction to the source's elementary inequality

Let \(P_2(m)=\prod_{p:v_p(m)\ge2}p^{v_p(m)}\) and \(P_{2,\rm block}=\prod_i P_2(x_i)\). The per-prime calculation in source step 1 is an exact identity with slack: for a single exponent \(v\),
\[
      2v-2\,\mathbf1_{v\ge1}-v\,\mathbf1_{v\ge2}=(v-2)_+ .
\]
Consequently the ratio in source step 2 is exactly
\[
 \frac{P^2}{P_{2,\rm block}\operatorname{rad}(P)^2}
       =\prod_p p^{\,2(m_{p,1}-1)_++\sum_{j\ge3}m_{p,j}}. \tag{4}
\]
The first term is twice the known packet overlap of depth one; the second is the full high-multiplicity tail, including primes that occur in only one slot. In particular it is not expressible purely through (1). The exact grading readout for \(P_{2,\rm block}\) itself is \(2m_{p,2}+\sum_{j\ge3}m_{p,j}\); crossing the square threshold activates two units, unlike the radical's first-grade readout.

Consecutive slots give \(m_{p,j}\ge\lfloor k/p^j\rfloor\). Thus the source's elementary inequality has the improved sharp form
\[
 P_{2,\rm block}\operatorname{rad}(P)^2\le P^2/D_k,
 \qquad D_k=\prod_p p^{\,2(\lfloor k/p\rfloor-1)_++\sum_{j\ge3}\lfloor k/p^j\rfloor}. \tag{5}
\]
This is a divisor statement before it is an inequality. The sharpness for positive \(n\) follows from the bounded-powerful packet family below: it attains equality for infinitely many \(n\). Inserting (5) into the actual proof in source step 3 improves its explicit block prefactor by \(D_k\), **conditional on that same external radical lower bound**. It does not reprove that bound or change the source exponent.

## 4. Same finite observations and comparable height are insufficient

Fix a block length \(k\ge1\) and any finite set of prime/depth cutoffs. Choose \(Y\ge k,2\) covering those primes and with \(k\sum_{m>Y}m^{-2}<1/4\). Put \(M=\prod_{p\le Y}p^{h_p}\), taking \(h_p\) at least the requested depth and \(p^{h_p}>k\). In the packet \(n\equiv0\pmod M\) all \(p\le Y\) valuations of \(n+i\) are exactly those of \(i\). All sufficiently large real intervals \([X,2X]\) contain a member of this packet with **no** squared prime \(p>Y\) in any slot. Indeed each bad condition \(n\equiv-i\pmod{p^2}\) gives at most \(X/(Mp^2)+1\) candidates by CRT, and \(p\le\sqrt{2X+k}\). Their total is at most \(X/(4M)+k\sqrt{2X+k}\), whereas the packet has at least \(X/M-1\) members. This proves the claim without a conjectural tail estimate.

For these flat members the powerful product is the fixed \(\prod_iP_2(i)\), and the ratio \(P/\operatorname{rad}(P)\) is the fixed \(k!/\operatorname{rad}(k!)\). Also \(m_{p,j}=\lfloor k/p^j\rfloor\) for \(p\le Y\), and at other primes there is neither an overlap nor a cube. This proves the sharpness of (5) for infinitely many \(n\).

For contrast choose one prime \(q>Y\) and arbitrarily large exponents \(r\ge2\) divisible by \(\varphi(M)\). The peaked integer \(n=q^r-1\) belongs to the same packet, but \(P_{2,\rm block}\ge q^r=n+1\) and \(\operatorname{rad}(P)\le q(n+k)^{k-1}\). Take the flat member in \([n,2n]\). The two genuine blocks have all requested finite prime-depth data equal (even the full valuations at primes through \(Y\)), and heights in the same factor-two window. More strongly, their exact **hidden-correlation profiles at every prime and depth** are equal: up to \(Y\) all valuations are fixed; outside \(Y\) every correlation grade is identically zero for a consecutive block. Yet their powerful products differ by an unbounded factor at least linear in \(n\), and their radicals differ by an unbounded factor of order at least \(n\) for the fixed \(k,M,q\). The peaked versus flat contrast therefore hides a one-slot prime support/valuation tail, not a cross-packet correlation. Even perfect overlap transport cannot provide the source's global height-to-radical input.

**Verification.** The standalone exact checker computes finite diagonal quotient sizes independently, filters actual consecutive blocks through every relevant prime grade, tests simultaneous sharpness and source slack, and constructs exact same-record peaked and flat blocks. The analytic density argument above is elementary; the numerical controls neither prove nor replay the external global theorem.

[Exact checker](../../computations/check-alpoge-consecutive-powerful-parts-packet-grading.py).
