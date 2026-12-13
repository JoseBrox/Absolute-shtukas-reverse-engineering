# SC6 — An explicit reduction for Ridout and a moving rank-two lattice

The targets here are the propositions in `EffectiveSubspace.lean`, `EffectiveRidout.lean` and `EffectiveRoth.lean` from [Alpöge’s statement bundle](https://alpo.ge/statements_only.tar.gz), SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`. The first result is conditional. The lattice translation and the quadratic calculation are unconditional. See [CP-SC03](../../../checkpoints/CP-SC03-effective-approximation.md) for the source pins.

## 1. An implication with explicit constants

**Theorem SC6.1 (conditional).** Assume `exists_hyperplane_of_singleBound` in `EffectiveSubspace.lean`. Then the full `ridoutWith_explicit` in `EffectiveRidout.lean` follows. In fact for degree $d\ge2$, parameter $t\ge0$, $u=t+1$, $B=d+t+2$, it suffices to take the following smaller coefficient in the threshold for $\log y$.

$$
C=2^{B^{344+14d}}B^{d+4}+289+2u .
 \tag{1}
$$

**Proof.** Let $f\in\mathbb Z[X]$ have degree $d$ and be irreducible over $\mathbb Q$. Take a real root $\alpha$, coprime integers $x\ne0,\ y>0$, and a finite set $S$ of rational primes. Put

$$
M=\sum_i|f_i|,\quad A=1+\log M+\sum_{p\in S}\log p,\qquad
 H=\max(|x|,y),\quad P=\prod_{p\in S}|xy|_p.
$$

Assume $\log y\ge CA$ and

$$
|\alpha-x/y|P\le y^{-2-1/u}.
 \tag{2}
$$

Every complex root has absolute value at most $M$, by isolating the leading term for roots of modulus greater than one. Also $P\ge1/(|x|y)$. If $|x|>2My$, the left side in (2) exceeds $1/(2y^2)$, contradicting $y^{1/u}>2$. Thus $H\le 2My$. In fact

$$
\log H\le (1+1/u)\log y
$$

since $\log y\ge u\log(2M)$.

Let $K\subset\mathbb C$ be the splitting field of $f$, $D=[K:\mathbb Q]\le d!$. In two variables take the list of $d+2$ forms

$$
X,\quad Y,\quad X-\beta Y\qquad(\beta\text{ a root of }f).
$$

At an infinite place represented by $\sigma$, choose the frame $X-\sigma^{-1}(\alpha)Y,\ Y$. This is available by normality and works for both members of a complex pair since $\alpha$ is real. At every finite place over $S$ use $X,Y$. These frames are independent. Denote the finite set of such places by $T$.

For the vector $(x,y)$, the source's `affineHeight` equals $\log H$. It uses the projectively invariant product of sup norms. The finite sup norms are one by coprimality. Each $p\in S$ contributes its factor to power $D$ by $\sum_{v\mid p}e_vf_v=D$. Consequently the normalized expression called `leftHandSide` there is

$$
\left(|\alpha-x/y|(y/H)^2P\right)^D
 \le (H^{-2}y^{-1/u})^D
 \le \exp\big(-(2+1/(u+1))D\log H\big).
$$

Thus one can use precision parameter $n=t+1$. The choice of conjugate frames is crucial for the exponent $D$.

At the infinite embeddings $|\beta|\le M$, and $f_d\beta$ is integral. Hence the height of every listed form with the scalar $1$ appended is at most $2\log M$. To bound the field discriminant, the algebraic integers $\gamma_i=f_d\beta_i$ have archimedean absolute values at most $M^2$. Their monomials with exponents $0\le e_i<d$ span $K$ by reduction modulo monic equations. The integer span of $D$ independent such monomials has finite index in $\mathcal O_K$. By Hadamard on their embedding matrix,

$$
\log|\operatorname{Disc}K|\le D\log D+4Dd^2\log M.
$$

Since $\sum_{v\in T}\log Nv\le D\sum_{p\in S}\log p$,

$$
1+\operatorname{listHeight}+\log|\operatorname{Disc}K|
            +\sum_{v\in T}\log Nv\le B^{d+4}A .
$$

Indeed $D\le B^d$, $\log D\le B^2$ and $10B^{d+2}\le B^{d+4}$.

For $r=2,\ R=d+2,\ n=t+1$, the base-two logarithm of `singleBound` equals

$$
(16(d+5))^{76}(D+1)^7(u+1)^6
       \big(\lfloor\log_2((D+1)(u+1))\rfloor+1\big)^7 .
$$

It is at most $B^{344+14d}$ since $16(d+5)\le B^4$, $D+1\le B^{d+1}$, $u+1\le B^2$ and $\lfloor\log_2 m\rfloor+1\le m$ for integers $m\ge1$. Hence (1) gives the strict threshold required by the assumed proposition.

The resulting nonzero form vanishing on $(x,y)$ has projective log height at most $4^2\cdot3^2(1+\operatorname{listHeight})\le288A$. Every such form is proportional to $(y,-x)$ and has height $\log H$, a contradiction. This proves the strict reverse of (2).

Finally $C<2^{B^{346+14d}}$. The exponent of two in the specified `ridoutExplicit` is

$$
\left(B^{(2d+4)^{24u^2+2}}+2\right)^{16000}
 \ge B^{16000(2d+4)}>B^{346+14d}.
$$

This proves the numerical implication. $\square$

Taking $S$ empty still leaves a splitting field potentially of degree $d!$. The threshold proved conditionally here does not give the much smaller separate Roth threshold.

## 2. A single exceptional point and a short vector

For an irrational real $\alpha$ give $\mathbb Z^2$ the moving norm

$$
\|(p,q)\|_t=\max(e^t|p-q\alpha|,e^{-t}|q|),\qquad t\ge0.
$$

The two forms have determinant one. Let $\lambda(t)$ be the first minimum. For $\epsilon>0$ put $\theta=\epsilon/(2+\epsilon)$. An exceptional approximant $q\ge1$, $|\alpha-p/q|\le q^{-2-\epsilon}$, gives

$$
\lambda(t)\le e^{-\theta t},\qquad t=(1+\epsilon/2)\log q.
$$

Conversely, if $t>0$ and $\lambda(t)\le e^{-\theta t}$, choose a corresponding nonzero vector with $q\ge0$. Necessarily $q>0$, and

$$
q\le e^{(1-\theta)t},\qquad
 |p-q\alpha|\le e^{-(1+\theta)t}\le q^{-1-\epsilon}.
$$

Neither implication requires coprimality.

For the above $f,\alpha,M$, if $|\alpha-p/q|\le1$ then

$$
|p-q\alpha|\ge q^{1-d}/\big(dM(M+1)^{d-1}\big).
 \tag{3}
$$

Indeed $q^d f(p/q)$ is a nonzero integer, and the derivative on the intervening segment is bounded by $dM(M+1)^{d-1}$. If all exceptional approximants have $\log q<T$, it follows that $\lambda(t)>e^{-\theta t}$ whenever

$$
(1+\theta)t\ge(d-1)T+\log(dM(M+1)^{d-1}),\qquad t>0 .
$$

In the other direction a lower bound $\lambda(t)>e^{-\theta t}$ for $t\ge T'$ excludes exceptions with $\log q\ge T'/(1+\epsilon/2)$. A finite count of exceptions alone would give no such effective time.

**Corollary SC6.2 (unconditional quadratic case).** For $d=2$, the printed `EffectiveRoth.lean` threshold suffices. Put $u=n+1$. Its coefficient is

$$
2^{\,2^{64}u^6(\lfloor\log_2(2u)\rfloor+2)^5}>3u .
$$

Thus at the required threshold $(\log q)/u>\log(2M(M+1))$, since the latter is at most $\log4+2\log M$. Apply (3), with the case of distance greater than one immediate. This proves the claimed strict inequality for arbitrary integral numerator and positive denominator. In degree three (3) already loses the required exponent for large $u$.
