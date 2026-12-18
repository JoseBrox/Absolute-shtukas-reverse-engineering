# The normalized integral Witt sectors of the packet category

F0.7a / F0.7b · D-019 · [Witt tower](../../manuscript/65-witt-frobenius.md) · [CP109-W](augmentation-face.md) · [packet category CP121-C](completion-boundary.md)

**What this adds.** The top augmentation layer of an actual truncated Witt object has a canonical inclusion, not a basis-dependent splitting. At the growth rate appropriate to that layer the inclusion becomes an isomorphism in the integral packet category. This gives a divided Frobenius and its retraction on the truncated objects in that category, including at the bad primes. It also gives an exact all-prime price identity for functorial coefficient maps. It does not construct an action on arbitrary placed subobjects or the common arithmetic degree.

## 1. Keep the growth rate with the object

Use the grade notation $\mathcal A_{b^s}$ for CP121-C's abelian category with stage normalizers $b_n^s$, where $b_n$ tends to infinity along the chosen ultrafilter. Stage groups have $O(b_n^s)$ generators; a sequence is zero if its normalized generator count over each fixed $\mathbf Z_{(p)}$ tends to zero. This condition does not require one uniform finite set of primes. In what follows input labels are sequences of **actual finite free** lattices $L_n$ of rank $O(b_n)$, with stagewise integral maps. This is not an assertion that the full abelian category is an ordinary tensor category with generator as its unit.

Use the covariant polynomial Hopf algebra $\Gamma(L)$ of Chapter 65, not the divided-power algebra on $L$. Let $I$ be its augmentation ideal. For weight $d$ and length cutoff $1\le s\le d$ define
$$
T_{d,s}(L)=(\Gamma(L)/I^{s+1})_d,\qquad
G_{d,s}(L)=(I^s/I^{s+1})_d.
$$
Write $c(d,s)=\binom{d-1}{s-1}/s!$.

**Integral length comparison.** The natural inclusion $j:G_{d,s}(L)\to T_{d,s}(L)$ is an isomorphism in $\mathcal A_{b^s}$. Both objects have normalized rank $c(d,s)r^s$, where $r=\lim_{\mathcal U}\operatorname{rk}(L_n)/b_n$. This is an assertion about functors from the stagewise free labels to the indicated quotient, not just equality of their real ranks.

In a basis of $L$, the algebra is a polynomial ring on $h_a(e_i)$, with weight $a$ per generator. Thus $j$ is a primitive monomorphism at a finite stage. Its quotient is free on the weight-$d$ monomials with fewer than $s$ factors. There are $O_d((1+\operatorname{rk}L)^{s-1})$ such monomials, hence the quotient is zero in this grade; the chosen basis is only used to count. The degree-$s$ augmentation algebra is built from the indecomposables, one copy of $L$ in each positive weight. As in CP109-W §1 this gives the integral functorial decomposition
$$
G_{d,s}(L)\simeq
\bigoplus_{\substack{\sum m_j=s\\\sum j m_j=d}}\ \bigotimes_{j=1}^d \operatorname{Sym}^{m_j}_{\mathbf Z}(L).
$$
For each multiplicity list the coefficient of $(\operatorname{rk} L)^s$ is $1/\prod_j m_j!$. Summing gives $c(d,s)$: ordering the $s$ positive parts of $d$ gives $\binom{d-1}{s-1}$ compositions, and a multiset has $s!/\prod_j m_j!$ orderings.

In particular $T_{d,d}=\Gamma_d$ and $j$ here multiplies the degree-one generators: $\operatorname{Sym}^d L\overset\sim\longrightarrow\Gamma_d(L)$ in grade $b^d$. These specific inclusions respect integral multiplication and graded coproduct before localization, since $h_1$ is additive and primitive. This statement concerns the growth-graded collection, not an isomorphism of the two Hopf algebras at a finite stage.

## 2. A split divided Frobenius with all primes retained

Let $m\ge1$. Both the Adams operator $A_m$ and the Verschiebung pullback $V_m^*$ preserve augmentation powers. In the first case weights multiply by $m$; the reverse map sends a generator $h_j(e)$ to $h_{j/m}(e)$ if $m\mid j$, and to zero otherwise. On $I/I^2$ the forward map at weight $j$ is multiplication by $m$ into index $mj$, by the integral calculation of [CP108-W §1](witt-placed-loss.md). Thus on $G_{d,s}$ the forward map is $m^s$ times the relabeling $u_m:G_{d,s}\to G_{md,s}$ of the displayed direct summands; $V_m^*$ projects back, killing summands with a part not divisible by $m$.

In $\mathcal A_{b^s}$ put $F^{(s)}_m=j_{md,s}u_m j_{d,s}^{-1}$ on the **truncated objects**. Naturality of $j$ with respect to the actual forward and reverse operations proves
$$
 A_m=m^s F^{(s)}_m,\qquad V_m^*F^{(s)}_m=1,\qquad
 F^{(s)}_m F^{(s)}_k=F^{(s)}_{mk}
$$
with weight indices as required. No multiplicative inverse of $m$ in the ground ring was taken: the normalized map is defined by the summand relabeling. It is the unique such factorization because the target, represented by free groups, has no $m$-torsion. Reduction modulo any $p^h$ preserves the splitting; modulo $p\mid m$ the unnormalized map is zero in the quotient whereas the normalized map remains a split monomorphism. Its image is the multiples-of-$m$ part of the $s$-factor sector, not the whole weight $md$.

**A finite-stage obstruction to a stronger reading.** Take $m=d=s=2$ on one label. The identity $H(\sqrt t)H(-\sqrt t)=\sum_j (A_2 h_j)t^j$ gives
$$
 A_2 h_2=2h_4-2h_1h_3+h_2^2 .
$$
This is not divisible by $4$ even modulo $I^3$. Yet $A_2(h_1^2)=(2h_2-h_1^2)^2\equiv 4h_2^2\bmod I^3$ on the two-factor layer. Over growing rank, the quotient outside that layer in the weight-two source has one $h_2$ per label, of negligible rank at grade $b^2$. Thus the assertion about the *truncated object in the quotient* really differs from finite-stage divisibility. For a finite diagram the natural inclusions $j$ commute with all maps induced from the coefficient labels. They therefore identify the resulting image diagrams, their intersections and the fixed-depth reductions in the quotient. This does not identify a polynomial functor of a sum of distinct labels with a sum of the two functor values.

A useful check: at $q=1$ the two Chapter 65 modifications $D_m(1),B_m(1)$ act on $G_{d,s}$ by $m^d,m^s$, respectively. The same holds on $T_{d,s}$ in grade $b^s$ via $j$. For $s=d$ they coincide on the full weight in its highest-growth grade. For $s=d-1\ge1$ their difference on the truncated weight is the observable scalar $m^{d-1}(m-1)$. The truncation and its new growth rate are both necessary; the claim is not equality of the two finite untruncated matrices.

## 3. Fixed-depth Smith laws and the arithmetic price

For a sequence $f_n:L_n\to M_n$ of integral coefficient maps let $r_f$ be its normalized generic rank. At prime $p$ count the orders of its **nonzero** Smith entries (including orders zero) with weight $1/b_n$ per entry. Define the limiting measure $\mu_p$ of mass $r_f$ on $\mathbf N_0\cup\{\infty\}$ by the ultralimits of the counts at each finite order, placing the remaining mass at infinity. Equivalently test against bounded functions constant above a finite order, then use weak convergence on the one-point compactification. An atom at infinity denotes orders escaping to infinity, not a zero Smith entry. Use $D_{p,h}(f)=\int\min(h,x)\,d\mu_p(x)$ for the fixed-depth normalized saturation defect and $P(f)=\sum_p\log p\,\sup_hD_{p,h}(f)$ for the limiting all-prime price, possibly infinite.

For **each** $p$ the nonzero Smith measure of $T_{d,s}(f)$ in grade $b^s$ is
$$
                  c(d,s)\,\mu_p^{*s}.
$$
Indeed, integral Smith basis changes over $\mathbf Z_{(p)}$ act invertibly on each symmetric-power factor in $G$. On a monomial of distinct active labels the order is the sum of the input orders. Ordered injective $s$-tuples differ from all ordered tuples by $O_d((1+\operatorname{rk}L_n)^{s-1})$ terms; each multiplicity-list block counts each multiset of distinct labels $s!/\prod m_j!$ times. Repeated-label monomials contribute only $O_d((1+\operatorname{rk}L_n)^{s-1})$ more terms. Inactive label monomials map to zero and do not enter the measure. These counts suffice for every capped order, without bounding the largest order in a stage. Addition with infinity absorbing is continuous on the compactified set; alternatively convolution at any fixed cap is finite arithmetic on the capped orders. Finally $j$ identifies kernels and cokernels of the two induced maps in the quotient. More explicitly, saturation defect at depth $h$ is $h$ times the generic image rank minus the reduced image length, so is invariant under the natural source and target isomorphisms. Generic rank and all capped defect lengths determine the entire measure.

Consequently, if $r_f>0$,
$$
                 P(T_{d,s}(f))=c(d,s)\,s\,r_f^{s-1} P(f).
$$
This follows by monotone convergence and additivity of the first moment for the convolution of finite measures. If $r_f=0$, both prices defined from fixed depths vanish. These statements sum the already limiting nonnegative local prices; they do not justify replacing that sum by the limit of finite-stage total indices. For example orders or supporting primes can escape with the stage. There is no assumption of a bounded template or universally bounded source orders here. [CP108-W §5](witt-placed-loss.md) gave the prior collision argument and stronger finite-temperature derivative assertions under its bounded-template hypotheses.

**Scope and provenance.** The polynomial Hopf algebra, integral indecomposables and associated-graded Frobenius are the inputs of Chapter 65, CP108-W §1 and CP109-W §1. The contribution here is the natural comparison on actual truncated objects with their growth grade, its use to normalize Frobenius there, and the resulting fixed-depth/limiting all-prime formula. It supplies neither an identification between truncations at different grades nor a comparison for an unrestricted mixed placement. No analytic or Diophantine conjecture follows.

**Control.** `python computations/check_witt_grades.py` checks 420 finite fixed-depth cases using integer arithmetic, illustrating the capped convolution formula. It is not a substitute for the proof or a Lean certificate.
