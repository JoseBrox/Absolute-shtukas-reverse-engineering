# CP-S19-A. A single one-sided prime test

16 December 2026 · Support/S · F0.7a / F0.7b · [Checkpoint](../../checkpoints/CP-S19-arithmetic-shtukas.md) · Conditional analytic reduction for Main/D

Ulam.ai, *Arithmetic shtukas over Spec Z*, Definition 11.1 and Theorem 11.2 use one upper estimate per Frobenius class, including prime powers. The simultaneous sign argument checks out. Here are two replacements. The second keeps the upper-bound direction suggested by a sum of local charges. We use the usual meromorphic continuation and simple pole of Dedekind zeta, and for the Artin conclusion the classical Heilbronn bound as reviewed in [Wong, §3, Propositions 3.1–3.2](https://www.math.nsysu.edu.tw/~pjwong/stuff/LowOrderZero.pdf#page=3). These are independent of any proposed shtuka.

## 1. One sign, one statistic, and average error

Let $L/K$ be finite Galois of degree $d$, and count unramified prime ideals of $K$ with their powers:
$$
 P(x)=\sum_{(N\mathfrak p)^j\le x}\log N\mathfrak p,\qquad
 B(x)=\sum_{(N\mathfrak p)^j\le x,\ \mathrm{Frob}_{\mathfrak p}^j=1}\log N\mathfrak p .
$$
A prime of residue degree $f$ in the extension has $d/f$ lifts each with log norm $f\log N\mathfrak p$, contributing at precisely the multiples of $f$. Thus $dB$ is the ordinary prime-power function of $L$ away from ramification. Fix $0<a<1$. Choose **either** statistic

1. $E(x)=x/d-B(x)$ for any $K$, or
2. $E(x)=P(x)-\alpha B(x)-(1-\alpha/d)x$ if $\zeta_K$ has no real zero on $(a,1)$, with any irrational $0<\alpha<1$, for example $1/\sqrt2$. This works over $\mathbb Q$ by the alternating zeta series. The prime weights are strictly positive. Only the identity class is discounted.

If
$$
      \int_1^\infty [E(x)]_+ x^{-\sigma-1}\,dx<\infty
                    \qquad\text{for every real }\sigma>a,             \tag{1}
$$
then $\zeta_L$ has no zero for $\Re s>a$ and all irreducible Artin functions of $L/K$ are holomorphic and nonzero there apart from the trivial pole at one. Thus a single lower bound $B(x)\ge x/d-O(x^a)$ suffices, as does a single upper bound for the discounted statistic. Ulam's class upper bounds imply the latter by nonnegativity. The criterion even permits exceptional sets and polylogarithmic losses. For $a\ge1/2$ one may count only first powers since the omitted terms are $O_K(\sqrt x\log^2(2x))$ by grouping above rational primes and summing crudely. For the lower-bound test alone a bound on the smaller first-power sum suffices for every $a$.

**Proof.** Write $F(s)=\int_1^\infty E(x)x^{-s-1}dx$, initially for $\Re s>1$. Its continuation to $\Re s>0$ is obtained by integration of the Euler series, with the pole at one removed by the main term. Ramified-prime corrections are finite sums of geometric series holomorphic there. At $\beta\ne1$ the potential simple residues are respectively
$$
 \frac{m_L(\beta)}{d\beta},\qquad
 \frac{\alpha m_L(\beta)/d-m_K(\beta)}{\beta},
 \qquad m_J(\beta)=\operatorname{ord}_\beta\zeta_J .
$$
These are nonnegative at real $\beta>a$ and strictly positive there if $m_L>0$. At complex points integrality of orders prevents cancellation of a nonzero $m_L$ in the second statistic. This is the role of the irrational coefficient.

By (1) the transform $F_+$ of the positive part is holomorphic on $\Re s>a$. The transform of the negative part is $F_+-F$. If its abscissa of convergence $b$ were greater than $a$, it would have a real singularity at $b$. Indeed for a nonnegative integrand, analyticity across $b$ would allow a Taylor expansion from a nearby point to the right evaluated just left of $b$. The terms in the leftward expansion integrate the nonnegative exponential series in $\log x$, so monotone convergence gives convergence there. A real singularity would have to be a simple pole, with **negative** residue by the above formulas, impossible for a transform nonnegative immediately to its right. Thus both parts are holomorphic for $\Re s>a$. The residue calculation proves the zeta assertion.

For precision about the last implication, at $\beta\ne1$ the virtual character $\theta=\sum_\chi \operatorname{ord}_\beta L(s,\chi)\chi$ has $\theta(1)=m_L(\beta)$ by the regular representation. On each cyclic subgroup its multiplicities are the corresponding abelian orders by induction and Frobenius reciprocity. They are nonnegative by the abelian theory. Hence $|\theta(g)|\le m_L(\beta)$ for every $g$ and zero top order forces every multiplicity zero. At one the standard pole and nonvanishing follow equivalently by applying the same argument to the orders corrected by adding the trivial character. Its cyclic restrictions then also have zero degree and nonnegative multiplicities. ∎

## 2. Versions to test on arithmetic packets

* It suffices that the positive-part integral on $[X,2X]$ against $dx/x$ be $O_\varepsilon(X^{a+\varepsilon})$ for each $\varepsilon>0$. This is equivalent to (1) by dyadic summation and restriction. One can even apply (1) to the **signed average** $x^{-1}\int_1^x E(t)\,dt$ in place of $E$. Its transform is $F(s)/(s+1)$ by Fubini, which preserves the residue argument. Iteration is allowed. A kernel with zeros in the tested region would require a new check.
* For an upper bound it therefore suffices to dominate the discounted prime statistic, outside finitely many fixed primes, by a sum of charges with upper budget $(1-\alpha/d)x$ up to an error satisfying (1). Losses in the pointwise domination can also be admitted if their positive part satisfies (1). Fixed omitted primes cost $O(\log(2x))$. In a packet with rational weights on $[X,2X]$, replacing $\alpha$ in both terms by a rational within $X^{a-1}$ incurs $O_K(X^a\log(2X))$ by the elementary count. A single fixed rational is not justified by this argument.
* In the second test, for $\alpha=1/\sqrt2$, cancellation is quantitatively limited. Put $m=m_L$, $n=m_K$ at any potential zero, $m+n>0$. Then $|m/\sqrt2-dn|\ge1/[2(m/\sqrt2+dn)]$ by the nonzero integer $m^2-2d^2 n^2$. No lower bound for individual prime errors follows from this alone.

The statistic measures a deficit at the identity or an upper excess with a discount there. A large intersection on true Frobenius matches, as in Corollary 6.4, does not by itself give either estimate. No new arithmetic bound is supplied. Taking all $a>1/2$ and using functional equations would still leave **orders on the critical line**. In particular these tests cannot replace the signed frequency estimates of [CP104-A](artin-and-periods.md), [CP110-A](orders-and-packets.md) and [CP118](serious-refinements.md).
