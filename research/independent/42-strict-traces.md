# IR40 — Strict Kummer sums surviving a zero raw trace

**BN-03/04.** We combine [IR39](41-prismatic-trace.md) with a calculation of the actual weighted sums over the strict roots. In particular at $p=5$ both nontrivial Frobenius endpoints in [AP171](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3a87dff68e9fc4bae46e994df17c5521a24142a9/research/additive-period-geometry/105-five-finite-gauge-and-exterior-defect.md) give a class obstruction even when one requires agreement only on the integral trace. The individual original inputs in [IR36](38-supported-map.md) are no longer needed for these tests.

## 1. Local statement and scalar support input

Let $p\ge5$, $M=p^n$, $n\ge1$. Choose compatible roots in

$$
 L_n=\mathbb Q_p(\zeta_{p^n},r_n,H_n),\qquad
               r_n^M=p,\qquad H_n^M=1+p .
$$

Write $O_n$ for its integers and $\pi_n$ for any uniformizer. We work over the completion $L'$ of

$$
                  \bigcup_{m\ge n} L_m(\pi_n^{1/p^m}).
 \tag{1}
$$

For $c\in\mathbb Z_p^\times$ take compatible $V_n^M=c$ in $L_n$ using the Teichmüller decomposition and the generator $1+p$ of principal units. Explicitly take $c=\omega(1+p)^\alpha$ with $\omega^{p-1}=1$, $\alpha\in\mathbb Z_p$, and $V_n=\omega H_n^\alpha$. Raising the principal unit $H_n$ to $\alpha$ is defined by continuity. In particular the automorphism acting only on roots of unity fixes $V_n$. Write $\mathrm{prim}(c)$ for $c^{p-1}\not\equiv1\bmod p^2$.

For an integer contact $v\ge2$ consider the raw and strict equations

$$
 C_M=O_n[Z]/(Z^M-p^v c),\qquad
 D_M=O_n[V]/(V^M-c),\qquad Z=r_n^v V.
$$

Put $j=i-1$, $2\le i\le p$. The two tests reduce the original coefficients modulo $p$, sum the generic branches and restrict to $L'$. The raw input is any element of $H^1_{\rm syn}(C_M,\mathbb Z/M(i))$. The strict input has values at $V=V_n\zeta_M^b$ given by

$$
            [\zeta_M]_M^{\,j}\,b^j\cup K_M(1-r_n^v V_n\zeta_M^b).
 \tag{2}
$$

Here the bracket is a degree-zero Tate section. Multiplication by a scalar prime to $p$ does not change the test.

**Theorem IR40.1.** Suppose $v\ge i$. With the normalized ordinary monic transition of [AP164–166](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3a87dff68e9fc4bae46e994df17c5521a24142a9/research/additive-period-geometry/100-finite-power-row-gauge-transfer.md) for $n>1$, every raw input has zero image. The strict input has **nonzero** image exactly in the following cases.

| Weight and contact | Unit condition |
|---|---|
| $2\le i=v\le p-2$ | all $c$ |
| $i=v=p-1$ | $\mathrm{prim}(c)$ |
| $i=p-1,\ v=p$ | all $c$ |
| $i=v=p$ | $\mathrm{prim}(c)$ |

A zero refers only to the indicated test over $L'$. It does not construct an integral preimage. For $n=1$ the local assertion uses only the sum of ordinary substitutions, without a monic transition.

At $p=5$ take the actual root, first Frobenius and second Frobenius depths $d=1,5,2$ and $v=d\ell$. In the notation of [IR35 §1](37-branch-periods.md), $c=\varepsilon u_d^\ell$, where the subscript now denotes the depth. Choose $U_n^M=u_d$, the splitting root $T=U_n^2$ and $V_n=\varepsilon U_n^\ell$ compatibly. The point $V^4/T^{2\ell}$ is $\zeta_M^{4b}$ on the indicated branch, including the component wrap. Thus (2) is multiplied by

$$
                        \binom4j (2\ell)^{4-j}4^j .
 \tag{3}
$$

The units $u_d$ are all $23\bmod25$ and have fourth power $16\bmod25$. For the following rows the displayed factors and the unit tests therefore give a nonzero strict sum.

| Depth $d$ | Index $\ell$ | Contact | Copies $j$ of the bottom |
|---|---|---|---|
| $1$ | $2,3,4$ | $2,3,4$ respectively | $1,2,3$ respectively |
| $2$ | $1,2$ | $2,4$ respectively | $1,3$ respectively |
| $5$ | $1$ | $5$ | $3$ and $4$ |

In particular the contact-five endpoint can be detected with just three bottom copies, retaining one top label. Both $M=5$ and $M=25$ are covered, as is the same finite formula throughout the tower. The index-five projection with four bottom copies at depth one has **nonprimitive** $c$ and is not included.

For the support consequence we use exactly the scalar realizations in [IR36 §§2–3](38-supported-map.md). The single regular equation on the projective line has the [GT37](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a26553bc902baaeecc984869e18ca43cecc0be38/research/grh-comparison/62-vertical-cartier-endpoints.md) and [AP125–126](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3a87dff68e9fc4bae46e994df17c5521a24142a9/research/additive-period-geometry/69-absolute-cartier-residue-and-base-transfer.md) oriented scalar Thom comparison. After projection of the split coefficient, a lift at degree three and weight $i+1$ gives a class at degree one and weight $i$ on the entire raw Cartier quotient. Forgetting support and integrating gives its ordinary monic trace. On the strict side [AP177](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3a87dff68e9fc4bae46e994df17c5521a24142a9/research/additive-period-geometry/110-ambient-blowup-supported-row-transfer.md) §§1–3 prescribe the integral of the weighted cup. Thus the nonzero cases above obstruct even agreement **after evaluation on the unit of the proper source and integration**. We use only this necessary realization. Vertical corrections in the raw group are unrestricted. A full lift with the same realization and both marked homotopies would in particular pass this scalar test. An independently modified trace or a different support object need not satisfy it.

## 2. Reduction to $p$ and the extension field

The group of $L_n$ over $\mathbb Q_p$ is the semidirect product

$$
     (\mathbb Z/p^n)^2\rtimes(\mathbb Z/p^n)^\times
 \tag{4}
$$

with the units acting by scalars on the radical translations. Indeed $p,1+p$ are independent modulo $p$-th powers over the cyclotomic subfield. A putative relation with valuation nonzero modulo $p$ can be raised to a power invertible modulo $p$ and rescaled to a rational radicand of valuation one, giving an Eisenstein equation. A nontrivial power of $1+p$ alone gives an Eisenstein equation after translation by one. In either case a root generates a non-Galois extension of degree $p$ over $\mathbb Q_p$, since that field cannot contain $\zeta_p$. This contradicts containment in an abelian field. Kummer theory now gives all translations, as any proper subgroup would be contained in one of index $p$. Cyclotomic automorphisms lift fixing the two radicals. Commutators with a tame unit generate all translations. Any unramified subextension would therefore lie in the totally ramified cyclotomic subfield. In particular $L_n$ is totally ramified, of index $p^{3n-1}(p-1)$.

We record why a unit of $L_n$ which remains a non-$p$-th power in all $L_m$ stays so in (1). The kernel of restriction on $p$-Kummer classes from $L_n$ to the union of the $L_m$ is spanned by $r_n,H_n,\zeta_M$. Indeed every homomorphism of the higher Galois group over $L_n$ to $\mathbb F_p$ factors through level $n+1$ by (4), and that field adjoins precisely their three $p$-th roots. All three have integer uniformizer valuations divisible by $p$. In particular the valuation of $r_n$ is $p^{2n-1}(p-1)$. In the union, with all $p$-power roots of unity, adjoining roots of $\pi_n$ can kill only the line of $\pi_n$ by Kummer theory. A surviving unit cannot lie on this line since $\pi_n$ has valuation one in $L_n$. Finally completion introduces no new root of such a unit, since a sufficiently close algebraic approximation in a finite subextension gives a root there by Hensel's lemma.

Reduce a raw input modulo $p$ and, for $n>1$, take the finite free monic transition from the equation for $Z_M$ to the equation for $Z_p=Z_M^{M/p}$ over $O_n$. The resulting absolute class lies on $O_n[Z_p]/(Z_p^p-p^v c)$. The generic normalization here is the **sum**, with no division by the monic degree. One can verify this as in IR36 §3 by localizing the unweighted monic trace at $v_1$, using module linearity and invariance under unit coordinate changes. The generic idempotents in a fiber have equal trace. The unweighted integral trace sends the unit to the degree $m=M/p$, so reduction of the trace at auxiliary coefficient precision $M^2$ forces each idempotent weight to equal one modulo $M$. The projection formula gives the same normalization on the indicated twist. This use of an unweighted identity at higher precision imposes no lift of the given input above $M$.

Write $\zeta=\zeta_p$ and $x=r_1^v V_1$. It has valuation $v/p\ge i/p$. The field (1) contains compatible roots of $\pi_n$ and all $x\zeta^b$. Apply IR39.1 to conclude raw vanishing.

In (2) the section after reduction depends only on $b\bmod p$. The product of the units on that fiber of the power map is $1-x\zeta^b$. Hence the strict sum after reduction equals

$$
 [\zeta]_p^{\,j}\cup K_p(A_j(x)),\qquad
               A_j(x)=\prod_{b=0}^{p-1}(1-x\zeta^b)^{b^j}.
 \tag{5}
$$

Since $\zeta$ identifies the twists over $L'$ we need only decide whether $A_j(x)$ is a $p$-th power. All the quantities tested are units.

## 3. Interior weights

Suppose first $1\le j\le p-2$ and let $\lambda=\zeta-1$. The sum $\sum_{b=0}^{p-1} b^j\zeta^b$ has valuation $1-j/(p-1)$. Indeed the coefficient of $\lambda^a$ is divisible by $p$ for $a<p-1-j$, by summing $b^j\binom b a$ over $\mathbb F_p$. At $a=p-1-j$ the leading term has nonzero sum and the lower terms vanish. The same holds for $\zeta$ replaced by $\zeta^s$, $1\le s<p$. Newton's identities on the multiset with $b^j$ copies of $\zeta^b$ show that all coefficients of degrees $1,\ldots,p-1$ in the polynomial $A_j$ have valuation at least $1-j/(p-1)$, with equality at degree one. Evaluated at $x$, the higher degrees from $p$ on have valuation at least $v$. In particular, if $i=v$ then

$$
                 \operatorname{ord}(A_j(x)-1)
                 =1-\frac{j}{p-1}+\frac vp
                 =\frac{p^2-v}{p(p-1)} .
 \tag{6}
$$

The field $K=\mathbb Q_p(x,\zeta)$ has degree and ramification index $p(p-1)$ as $v<p$. The index is divisible by $p$ from the valuation of $x$ and by $p-1$ from $\zeta$. These give the whole possible degree. The uniformizer order of $A_j(x)-1$ is $p^2-v$, prime to $p$ and less than $p^2$. A $p$-th power in $K$ congruent to one of order below $p^2$ must have order divisible by $p$, by expanding $(1+w)^p$ and comparing $p\operatorname{ord}(w)$ with $1+\operatorname{ord}(w)$. Thus this unit gives a nonzero class over $K$.

For $2\le i=v\le p-2$ the class survives in every $L_m$ by the tame action. In (4) the group over $K$ has translation subgroup given by $v t_1+\alpha t_2\equiv0\bmod p$ and cyclotomic subgroup $1+p\mathbb Z/p^m$. Its restriction kernel on $p$-Kummer classes from $K$ to $L_m$ is

$$
 H^1(\operatorname{Gal}(L_m/K),\mathbb F_p(1))
       =\operatorname{Hom}(\operatorname{Gal}(L_m/K),\mathbb F_p(1))
$$

by inflation-restriction. A tame scalar $u$ fixing the chosen radicals acts trivially on the translation homomorphisms since the scalar on the coefficient cancels conjugation, and by $u$ on the principal cyclotomic homomorphisms. Restriction to those two subgroups together is injective. But $A_j(x)$ transforms by $u^{-j}$ modulo $p$-th powers by reindexing $b$, and this character is neither of those for $1\le j\le p-3$. Section 2 now gives survival over $L'$.

If $v>i$ and $i\le p-1$, the same coefficient bounds imply triviality already in $L_1$ except possibly for $(i,v)=(p-1,p)$. Indeed

$$
              1-\frac{j}{p-1}+\frac{v}{p}
                      >\frac{p}{p-1}
$$

except at this pair, where equality holds. A unit differing from one strictly above this threshold is a $p$-th power by logarithm and exponential.

## 4. Weight $p-1$ and the unramified remainder

Now $j=p-2$, for which the tame character equals $u$. Put $c=\omega(1+p d)$ with $d\in\mathbb Z_p$. Use $\equiv_*$ for equality up to an additive error of valuation **strictly greater** than $p/(p-1)$. This is invisible on $p$-Kummer classes of units. At $v=p-1,p$ the first coefficient computation gives

$$
                       A_{p-2}(x)\equiv_* 1+\lambda x .
 \tag{7}
$$

Indeed $\sum b^{p-2}\zeta^b\equiv-\lambda\bmod\lambda^2$ and $2(p-1)/p>p/(p-1)$.

We use the following elementary test. If $\gamma\equiv\lambda\bmod\lambda^2$ in the cyclotomic field, then $\operatorname{ord}(\gamma)=1/(p-1)$ and $p/\gamma^{p-1}$ reduces to $-1$ by the cyclotomic equation. For a unit $u\in\mathbb Z_p^\times$, the unit $1+u\gamma^p$ remains a non-$p$-th power in all $L_m$. In fact any root must be $1+\gamma Y$ with $Y$ integral by comparing the leading valuations in a $p$-th power. Dividing by $\gamma^p$ and reducing gives $Y^p-Y=\bar u$ in the residue field $\mathbb F_p$, which is impossible. When $v=p$, $x=pV_1$ and $\lambda x\equiv_*-\omega\lambda^p$. Thus (7) survives for **every** $c$.

For $v=p-1$ put $w=p/x$, $w^p=p/c$, and $\pi=\lambda/w$. Then $\operatorname{ord}(\pi)=1/(p(p-1))$ and (7) is $1+p\pi$ to the indicated precision. The Artin–Hasse exponential

$$
 E(T)=\exp\left(\sum_{a\ge0}T^{p^a}/p^a\right)
$$

has integral coefficients by taking the logarithm of $\prod_{m\ge1,\ p\nmid m}(1-T^m)^{-\mu(m)/m}$. In particular $E(T)-1$ has an integral compositional inverse. Let $E(\gamma)=\zeta$ with $\gamma\equiv\lambda\bmod\lambda^2$. Since $\log\zeta=0$,

$$
 \gamma^p/p\equiv-\gamma\pmod{\gamma^{p+1}},\qquad
 (\lambda/\gamma)^p\equiv1\pmod{\gamma^p}.
$$

The first follows since the later terms of the logarithm have $\gamma$-order at least $p^2-2(p-1)>p$. The second is binomial expansion. Hence

$$
 \pi^p=c\lambda^p/p\equiv -\omega\gamma+d\omega\gamma^p
                        \pmod{\gamma^{p+1}}.
$$

The formal identities $E(T)^p=E(T^p)\exp(pT)$ and $E(-\omega T)=E(T)^{-\omega}$ give

$$
 E(\pi)^p\equiv_*\zeta^{-\omega}(1+d\omega\gamma^p)(1+p\pi).
 \tag{8}
$$

For the perturbation by $d\omega\gamma^p$ the logarithmic derivative of $E$ at $-\omega\gamma$ is one modulo $\gamma$ by the integral series. Powers of $\zeta$ by $p$-adic integers are read via reduction. In the exponential of $p\pi$ only the constant and linear terms survive this cutoff. The cyclotomic factor becomes a $p$-th power at $m=2$, so the preceding residue-field test proves exactly the condition $p\nmid d$ in the table for $v=p-1$. If $p\mid d$, the residual factor is already trivial at the cutoff.

## 5. Weight $p$

Here $b^{p-1}$ is one modulo $p$ for nonzero residues and zero at zero. Thus in $L_1^\times/L_1^{\times p}$,

$$
                 A_{p-1}(x)=\frac{1-x^p}{1-x}.
$$

The numerator is a $p$-th power in $\mathbb Q_p$ since $x^p=p^v c$ and $v\ge p$. The denominator is a $p$-th power for $v\ge p+2$ by its valuation. If $v=p+1$, write $x=pw$ with $w^p=pc$. Then

$$
                       (1-w)^p\equiv_* (1-pc)(1-pw).
$$

Indeed $1+2/p>p/(p-1)$. Every unit of $\mathbb Q_p$ becomes a $p$-th power in $\mathbb Q_p(H_1)$. Thus this case is trivial as well.

Suppose $v=p$, so $x=pV_1$. Write $V_1=b_0 H_1^t$ with $b_0\in\mathbb Z_p^\times$ and $0\le t<p$. This is possible by separating the first digit of $\alpha$. If $p\mid\alpha$ the denominator is a rational unit and the class is trivial. Otherwise take $K=\mathbb Q_p(H_1)$, with uniformizer $h=H_1-1$. The unit

$$
                           U=(1-pV_1)/(1-pb_0)
$$

differs from one to $h$-order exactly $p+1$. It is a non-$p$-th power in $K$, since this is prime to $p$ and below $p^2/(p-1)$ in integer uniformizer units. In fact it lies outside the span of the two Kummer classes of $p$ and $H_1$. Every nonzero linear combination of these two is represented by a principal unit differing from one to order one or two. Indeed

$$
           p/h^p=\big(1-h-\tfrac{p-1}{2}h^2+O(h^3)\big)^{-1}
$$

by $(1+h)^p=1+p$. Its linear coefficient agrees with that of $H_1$, and their ratio has nonzero quadratic coefficient modulo $p$. This proves both independence and the asserted separation from $U$ by the same order test.

Those two elements span the kernel of restriction to the union of the $L_m$. In (4) the group over $K$ has translations $\mathbb Z/p^m$ on $r_m$ and $p\mathbb Z/p^m$ on $H_m$, acted on by the cyclotomic subgroup. The contribution from the latter to cohomology in degree one with coefficients in $\mathbb F_p(1)$ vanishes by the tame scalar action. Indeed a central element acting by a scalar different from one makes the cohomology zero. Restriction therefore injects this degree-one group into the homomorphisms from the two translation groups to $\mathbb F_p(1)$, of dimension at most two. Inflation-restriction gives the upper bound on the kernel, and both exhibited classes eventually acquire roots.

Thus for primitive $c$ the class survives over every $L_m$ and hence over (1). This proves the last line of the table and completes the proof.

The tests here concern a specified positive row and its projected trace. Combining signed theta terms, changing the support or allowing a scalar loss requires additional arguments. [CP-IR40](../../checkpoints/CP-IR40-strict-traces.md) records the inputs.
