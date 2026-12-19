# Mixed depths on the same marked CP391 carrier

**Proved and independently reviewed on the native common-compensation step (G‑005 / B‑003).** The returning Astra foundations pair constructed the exact common finite record; a separate hostile pass checked its kernel and transport. Parallel Ultra checks supply the chart-intersection and support obstructions below. The result gives one genuine all-prime marked seam using the **same integral carrier** as G‑001 and G‑003. It does not identify the full CP391 real grades, the projective or coefficient-ring constructions, or Frobenius.

## The physical readings

On each actual descriptor the source and all three low rows share one coefficient in the common compensation step. High rows are independent. In the fixed source-0 sector the six coefficients are the native copy-zero tags
`0123,0132,0213,0231,0312,0321`, with three pairs grouped by arm and 18 high coordinates. The carried mask $C$ keeps words $0,01,03$; the fixed-name mask $F$ keeps $0,02,03$. These are [G‑003's literal drops and named observations](B-002-carried-frozen-G003.md). Every retained source or source-resolved endpoint aggregate is the **sum of all six** descriptor coefficients, including the foreign lows. Only two tags in a retained arm are native copy-zero tags; that does not make the aggregate a two-term sum.

Fix a prime $p$. A depth $e$ means reduction modulo $p^e$, with depth zero a trivial read. Keep the caps on the actual named reads: an endpoint word can be shallow even when another copy of its aggregate is deep. For each of $C,F$, only the **maximum** of its repeated aggregate depths matters when computing its kernel. The named records in the next section are outputs formed on the integral common graph and then clipped. Reading them from previously clipped physical rows is a different question.

## The exact common record at unequal depths

Let $S_1,S_2$ be the totals of the two private tag pairs, let $b,d$ be the common arm-3 tags `0312,0321`, and let $H_3$ be the six common high coordinates. These are the old primitive integral quotient $Q$ from G‑003, and $A=S_1+S_2+b+d$ is the repeated aggregate. Denote the maximal aggregate caps in $C,F$ by $a_C,a_F$, the smaller cap of each private pair by $m_1,m_2$, and the two side-specific caps of a common mark $t$ by $c_t,f_t$. Put
$$
k=\min\{m_1,m_2,\max(c_b,f_b),\max(c_d,f_d)\},\qquad
T=S_1+\sum_{t\in\{b,d\}: f_t<c_t}t.
$$
The largest common finite record is the **image** of the following reads on $Q$ (not necessarily their entire product):

| Read | Depth |
| --- | --- |
| $A$ | $\min(a_C,a_F)$ |
| Each of $b,d$ and each common high | The smaller cap on that mark |
| $T$ | $\min(k,a_F)$ |
| $A-T$ | $\min(k,a_C)$ |

The last two forms are derived tests, not new physical tags or changes to the given cap profile. Shared marks can have one physical cap, or be clipped to different depths by the two observers. At uniform depth $n$ this record is exactly the old rank-10 quotient reduced modulo $p^n$.

**Proof.** Let $K_C,K_F$ be the two finite observer kernels on the common integral sector. The old kernel of the map to $Q$ is contained in $K_C+K_F$, since it was already the sum of the uncut kernels. Split an element of $Q$ as $x_C+x_F$ with $x_C$ erasing the $C$ record and $x_F$ erasing the $F$ record. For a common tag $t$, the $F$ part must be zero modulo $p^{f_t}$ and its difference from $t$ zero modulo $p^{c_t}$. This requires the smaller-modulus congruence, and leaves the class $\mathbf1_{f_t<c_t}t+p^{\max(c_t,f_t)}\mathbb Z$ for the $F$ part. Common highs are identical coordinate calculations. The $F$ part of $S_1$ varies through $S_1+p^{m_1}\mathbb Z$ and that of $S_2$ through $p^{m_2}\mathbb Z$; each subtotal freedom comes from the actual shallower entry of its pair. Therefore $A_F$ varies through $T+p^k\mathbb Z$. The two aggregate requirements are $A_F\equiv0\pmod{p^{a_F}}$ and $A_F\equiv A\pmod{p^{a_C}}$. All three residue requirements have nested prime-power moduli. They admit a common value exactly when their pairwise congruences agree on the smaller modulus, which gives the three displayed tests on $A,T,A-T$. The term with freedom at depth $k$ fills the required multiple; no denominator is used.

The resulting equal-kernel description is the quotient by $K_C+K_F$, so it is universal for common named factors. Two individually realizable finite records lift jointly exactly when they agree there: the difference of chosen lifts then splits in the two kernels and can be removed. Lowering caps grows the kernels and induces the unique restriction on these same integral representatives, even when the displayed form $T$ changes. The physical swap $(1\ 2)$ interchanges masks and subtotals, interchanges `0312,0321`, and permutes the actual highs. It carries the depths **with** their marked names. Thus transport and cap restriction commute, and two laps restore the original record. Freezing unequal caps is a different operation.

### Two small marked controls

- Keep the shared source and arm-3 aggregate marks at depth 1, each view's private arm aggregate at depth 2, and all tags at depth 1. The native vector with just $u_{0123}=p$ is zero in the old split quotient at depth 1, yet both views recover its aggregate modulo $p^2$ on their different private endpoints. Neither clipping the old split coordinates nor looking only at common shallow word labels gives the right common record. Its deeper derived total does not raise a shallow physical cap.
- Give shared tag `0312` cap 2 and `0321` cap 1, with source aggregate cap 2 and other tag caps 1. The signed native vector $u_{0123}=-p, u_{0321}=p$ is zero in both records. Its carried image puts $p$ in `0312` and is nonzero if the depths are **frozen**. When the depths also move with their named reads, it is again zero.

## Three operations that must stay separate

**Reading a sum after physical clipping.** In a given literal mask let $D_j$ be the maximum retained physical depth among the equal source/low copies of descriptor $j$. On the true diagonal image the aggregate factors at depth $e$ iff $e\le\min_jD_j$; a tag requires only its own $D_j$. A literal sum using only that endpoint's six clipped rows instead requires $e$ at most the minimum of those six **local** depths. Necessity follows by changing the first forgotten digit of one contributing descriptor; sufficiency uses a sufficiently deep retained representative for every descriptor. For example, give the source rows depth 1 and one retained arm depth 2 across all six descriptors. The true graph determines the source total modulo $p^2$ from those arm copies, but its source rows alone do not. If one descriptor has no retained depth-2 copy, the deeper full total is no longer determined.

**Intersecting after reducing separately.** On one descriptor write $h_0$ for the source depth and $h_i$ for the three low depths (zero for a dropped row). Intersecting the separately reduced charts forces low $i$ to agree with the source only modulo $p^{\min(h_0,h_i)}$. Reducing the true common graph also forces each pair of lows to agree modulo $p^{\min(h_i,h_j)}$. These conditions agree iff the second-deepest low is no deeper than the source. Otherwise one deeper low can take $p^{h_0}$ while another is zero. Actual positive-chain depths $(1,2,2,1)$ at source 0 give the first positive-depth example. The indicated foreign or native low can carry the extra digit even when the endpoint sum is computed correctly from all six rows. Carrying the caps with the physical rechart preserves the counterexample.

**Strict support versus dropping coordinates.** On a proper G‑003 mask the integral strict condition kills the whole diagonal of each star, since at least one of its four words is removed. Literal coordinate drop merely discards that word. If one reduces the full coordinates first and then demands zero outside, with largest outside and inside depths $h_{\rm out},h_{\rm in}$, the spurious inside group is $p^{h_{\rm out}}\mathbb Z/p^{h_{\rm in}}\mathbb Z$ when $h_{\rm in}>h_{\rm out}$, otherwise zero. In the first seam a forgotten descriptor with coefficient $p$ vanishes outside at depth 1 but contributes $p$ inside at depth 2; two omitted copy-zero tags are no reason to remove their actual contributions. Testing just the deleted word's own named tags and total is also weaker than physical support, even integrally: two foreign lows with coefficients $1,-1$ have total zero and are not its native tags. These are differences between admissibility operations on the same physical marks, not differences of rank or choices of coordinate names.

## Verification

The returning pair recorded its [construction](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/5f09380f30ee67caea245e272ccb7ca9e50490ee/mailbox/replies/B-003-G-005-depth-seam-construction.md) and [independent hostile proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/dbaa8828aabe4a1cddae1c16b26ffb0c90907f2a/mailbox/replies/B-003-G-005-astra-hostile.md) separately. The chart and support checks in this integrated note come from the parallel Ultra review.

The [construction replay](check_B003_G005_native_mixed_depth.js) tests 272,680 kernel memberships at $p=2,3$ on genuine named observations. The [independent hostile replay](check_B003_G005_hostile.js) checks 572,628 finite subgroup memberships, native row incidence and transport controls. The [chart-seam replay](check_B003_G005_chart_seam.js) tests the separate-chart and strict-support formulas at both primes. These finite checks supplement the integral proofs; none is a Lean certificate.
