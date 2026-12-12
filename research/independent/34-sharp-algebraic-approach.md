# IR32 — Sharp separation at the symmetric shape on any fixed algebraic relation

BN-07. We use the high-dyadic semistable rational Frey extension of [IR30](32-cubic-hodge-obstruction.md) and [AHE14](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/fe71dd9a85feb4555cd7dfcdb8b4047f8706126f/research/arithmetic-hodge-extension/07-frey-shadow-grid-and-certified-density.md). The argument combines the residue condition of the actual integral lift, a differential identity on the parameter line, and qualitative Diophantine approximation. In particular it allows arbitrarily deep primes, including the prime of depth $n+1$ in IR30.

Let $L,R,H=L+R$ be the primitive positive gaps with even gap of dyadic valuation at least four. Put $t=L/H$. For any specified integral lift with raw grid coordinate $u$ put $z=u/H$. The full physical size is

$$
 S=\frac{|f(t)-z|}{w(t)}
$$

with the functions of IR30 §2. We use the same height normalization. At all primes the grid implies

$$
 \operatorname{rad}(L)\mid u,\qquad
 \operatorname{rad}(R)\mid H-u,\qquad
 \operatorname{rad}(H)\mid u .
 \tag{1}
$$

These necessary conditions follow from the three possible colliding pairs and the dyadic modulus $4$ or $8$. The full grid is retained for statements about the minimum.

**Theorem.** Fix a proper algebraic subset of the $(t,z)$-plane over $\overline{\mathbb Q}$. Suppose $H\to\infty$ along a sequence of the specified lifts in that subset, with $t\to t_*$ algebraic. Then

$$
 \limsup\frac{-\log S}{h_F(E)}
 \ \le\
 \begin{cases}
 0,&t_*=0\text{ or }1,\\
 2/3,&t_*=1/2,\\
 1,&0<t_*<1,\quad t_*\ne1/2 .
 \end{cases}
 \tag{2}
$$

The result applies to the actual minimum when the selected minimizing lifts satisfy the fixed relation. For the symmetric limit $1/2$ the coefficient $2/3$ is sharp for specified integral lifts. Indeed IR30 has $t=B^3/(A^3+B^3)$ and $z=B/(A+B)$, so $t/(1-t)=(z/(1-z))^3$, with equality of the limiting rate by IR30 (3). The theorem supplies no universal relation for minimizing lifts.

## 1. The archimedean order at an algebraic point

It suffices to study subsequences with $S\to0$. Then $0<z<1$ by the exterior estimate of AHE14, or the Legendre identity in IR30 §3. Also $z\ne t$ by (1) and $\gcd(L,H)=1$. We may take a fixed irreducible curve component on which $t$ is nonconstant. A constant $t$ fixes the primitive gaps. The curve is defined over $\mathbb Q$ since it contains infinitely many rational points and distinct conjugates intersect in finitely many points. Use its smooth projective normalization $Y$, omitting finitely many singular images. Pass to a subsequence converging on $Y(\mathbb R)$ to a point $P_*$ over $t_*$. This point is algebraic, since $t$ is nonconstant.

If $t_*=0$, the bounded function $z$ along the sequence either tends to a nonzero constant or vanishes to positive order at $P_*$. In the second case $z=O(t^\alpha)$ for some $\alpha>0$. We have $f(t)=w(t)+O(t)$ and $w(t)\asymp1/\log(1/t)$ from the defining integrals and Legendre's identity. Indeed $K(t)$ stays bounded above and below, while the singular part of $K(1-t)$ is comparable to $\int_0^1 (t+x^2)^{-1/2}dx$. In either case $S$ cannot tend to zero. Reflection treats $t_*=1$. Here $h_F(E)\to\infty$ since the same integrals give $h_F(E)=\tfrac12\log H+O(\log(2+\log H))$.

Now suppose $0<t_*<1$, and write $z_*=z(P_*)=f(t_*)$. Both values are algebraic. Put

$$
 e=\operatorname{ord}_{P_*}(t-t_*),\qquad
 \ell=\min(e,\operatorname{ord}_{P_*}(z-z_*)),
$$

using infinite order for an identically zero difference. In any local algebraic parameter $v$ at $P_*$,

$$
                        S\asymp |v|^\ell .
 \tag{3}
$$

Here an equal-order cancellation is a genuine issue. We prove that $f'(t_*)$ is transcendental. The derivative formula for $g$ in IR30 gives

$$
 f'(t)=\tfrac12+\frac{(f(t)-t)^2+w(t)^2}{2t(1-t)}.
$$

If $f'(t_*)$ were algebraic, $w(t_*)$ and $g(t_*)=f(t_*)-w(t_*)$ would be algebraic. This contradicts the linear independence over $\overline{\mathbb Q}$ of $K(t_*)$ and $E(t_*)$.

For the last fact take the elliptic curve $y^2=x(1-x)(1-t_*x)$ and the two differentials $dx/y,(1-t_*x)dx/y$. They give a de Rham basis. The latter has a double pole at infinity and no residue, and subtracting a multiple of the first cannot make it exact, since a primitive would have a single simple pole. Their periods on the nonzero cycle going out and back over $[0,1]$ are $4K(t_*),4E(t_*)$ by $x=\sin^2\theta$. The subgroup theorem for 1-motives of [Huber–Wüstholz, Theorem 9.7 and §12.3](https://arxiv.org/abs/1805.10104v8) gives the claimed independence. Indeed for $[0\to E]$ the subobject carrying a nonzero rational homology class is the whole object by simplicity, so the annihilator of that cycle in de Rham cohomology is zero. This also covers CM. Since the leading coefficients in the algebraic parameter are algebraic, the derivative cannot cancel a leading term of $z-z_*$. This proves (3).

## 2. At most two exceptional branches

Call a point of $Y$ exceptional if one of the following rules fails.

* At a zero of $t$ require $z=0$, and at a point with $t=1$ require $z=1$.
* At a pole of $t$ require $z/t=0$ on the branch, i.e. vanishing of the quotient.
* Elsewhere require $z$ regular.

The set $\Sigma$ of exceptional points is nonempty. Otherwise $z\,d\log(t/(1-t))$ has poles only over $t=1$, with residues the negative orders of $1-t$. At a pole of $t$ of order $b$ the logarithmic differential vanishes to order $b-1$ and the pole order of $z$ is at most $b-1$. The sum of residues would be $-\deg t$, a contradiction.

The given points are integral off a fixed finite set of places with respect to $\Sigma$. Here are details. At finite places $|z|_p\le\max(1,|t|_p)$, since $L/H$ is reduced and $u$ integral. On reduction to $t=0,1,\infty$ the three conditions (1) force reduction to $z=0,1$ or $z/t=0$, respectively. For the last case $L$ is a unit. Over a fixed number field splitting $\Sigma$, spread out $Y$ and the maps $t,z,z/t$ to projective lines. Outside finitely many places every failed rule still fails at the reduction of its point, since a nonzero finite value remains a unit. The given points must therefore avoid those reductions. Any rational function with poles only in $\Sigma$ takes $S'$-integral values for a fixed finite set $S'$ of places after adding the places needed to spread out that function.

Choose such a function with a pole at every member of $\Sigma$ by Riemann–Roch. [Siegel's theorem in the formulation of Levin, Theorem 1](https://arxiv.org/abs/1109.6070v2) implies $Y$ has genus zero and $1\le|\Sigma|\le2$. Since it has rational points it is a projective line over $\mathbb Q$.

In fact $z$ has no pole above finite $t$ and has no pole worse than $t$ above infinity. Such a point would be exceptional. At every fixed finite place the bound $|z|\le\max(1,|t|)$ prevents approach to it, and at infinity the real bounds $0<t,z<1$ do the same, also after extension of the field. Taking a rational function with a pole only at this point, its values would therefore be bounded at the finitely many places of $S'$ and integral elsewhere. This bounds their absolute height, contradicting the nonconstant map and the unbounded height of $t$. All statements at individual places concern the specified rational points viewed in the fixed field, so no varying-field approximation assertion is needed.

## 3. Rational parameters and approximation

Write $d=\deg t$. In any fixed projective coordinate $x$ on $Y$ over a fixed number field, $\log H=h(t)=d h(x)+O(1)$ for the absolute logarithmic height. On our compact shapes $h_F(E)=\tfrac12\log H+O(1)$. The following two consequences of the qualitative Subspace Theorem will suffice. We use the normalization of [Evertse–Ferretti, §1.1, (1.1)](https://arxiv.org/abs/1008.2340v1).

If there are two exceptional points, take them to zero and infinity by a coordinate $x$ over a fixed number field. Then $x$ is an $S'$-unit after enlarging $S'$, and its limit $\alpha=x(P_*)$ is finite, nonzero and algebraic. Thus

$$
               -\log|x-\alpha|=o(h(x)).
$$

Indeed use the forms $X-\alpha Y,Y$ at the chosen infinite place and $X,Y$ at the other places in $S'$ on $(x,1)$, adjoining $\alpha$ to the field. The product of numerator norms is the normalized local norm of $(x-\alpha)/x$, by the unit property. The product of the denominators is $\exp(2h(x))$. Exponential approximation of any fixed positive rate in $h(x)$ gives only finitely many projective ratios by the theorem. This proves (2) with upper bound zero in this case.

With one exceptional point it is rational. Take it to infinity in a rational coordinate $x$. Then $x=a/b$ in lowest terms, $b>0$, has denominator supported on finitely many fixed primes, and $\alpha=x(P_*)$ is finite and algebraic. For every $\epsilon>0$ eventually

$$
                -\log|x-\alpha|\le(1+\epsilon)h(x).
 \tag{4}
$$

Use the same two real forms on $(a,b)$ and the coordinate forms at the allowed finite primes. The numerator product is at most $b|x-\alpha|$ and the denominator product is $\exp(2h(x))$. For algebraic $\alpha$ one may pass to a fixed Galois field, using at each infinite place the conjugated coefficient giving the prescribed real value. The local degree weights add to one and the inputs are rational. This proves (4). These qualitative arguments do not give effective height cutoffs.

## 4. The single exceptional branch forces a degree bound

Use the parameter $x$ of (4). The exceptional point at infinity lies over $t=0,1$ or $\infty$ by §2. Permute the marked roots to put its $t$-value at infinity as well. The transformations are generated by

$$
       (t,z)\longmapsto(1-t,1-z),\qquad
       (t,z)\longmapsto(1/t,z/t).
$$

They preserve the three rules at the special fibers and the pole-order restriction. At $P_*$ they are regular with regular inverse. They preserve $d,e,\ell$, and if originally $t_*=z_*=1/2$ the transformed point still satisfies $z_*\in\{0,1,t_*\}$. Use $t,z$ for the transformed pair throughout this section. The analytic calculation (3) was in the original coordinates.

Write $t=A/C$, $1-t=B/C$, where $A+B=C$ are pairwise coprime polynomials and $\deg A=\deg B=d>\deg C$. Since $z$ has no worse poles than $t$, write $z=U/C$ with $\deg U\le d$. None of $U,C-U,U-A$ is identically zero, because in the original coordinates $0<z<1$ and $z\ne t$. For a polynomial $F$ let $\rho(F)$ be its monic squarefree part over the algebraic closure, with degree zero for a nonzero constant. The three rules at all finite points imply

$$
 \rho(AC)\mid U,\qquad \rho(BC)\mid C-U,\qquad
 \rho(AB)\mid U-A .
 \tag{5}
$$

There is also a differential identity. The form $z\,d\log(A/B)+d\log B$ has no finite pole. At a root of $A$ the coefficient $z$ vanishes and at a root of $B$ it equals one. At roots of $C$ use the same order check as in §2. At infinity $A/B$ tends to $-1$ with order of approach equal to the pole order of $t$. Hence the form has at most a simple pole there. It is zero on the projective line. Consequently, writing $\omega=d\log(A/B)$,

$$
       d\log A=(1-z)\omega,\qquad
       d\log B=-z\omega,\qquad
       d\log C=(t-z)\omega .
 \tag{6}
$$

In particular all three polynomials are nonconstant. At $x=\alpha$ they are nonzero and $\omega$ vanishes to order $e-1$ because $t_*$ is away from $0,1,\infty$. Each of the three logarithmic derivatives therefore vanishes to order at least $e-1$. For any nonconstant polynomial $F$ the numerator of $F'/F$ over the denominator $\rho(F)$ has degree $\deg\rho(F)-1$, as is seen by summing simple fractions. Thus

$$
       \deg\rho(A),\ \deg\rho(B),\ \deg\rho(C)\ \ge e .
$$

Equation (5) now gives $d\ge2e$. In the original symmetric case, one of $U,C-U,U-A$ vanishes at $\alpha$ to order at least $\ell$, in addition to its squarefree divisor in (5), which is a unit there. This gives the stronger inequality $d\ge 2e+\ell\ge3\ell$.

Both the divisibility and the contact count can be seen in the sharp example itself. On the curve of IR30 take $x=z$ and $A=x^3,\ B=(1-x)^3,\ C=1-3x+3x^2,\ U=xC$. Then $U-A=x(1-x)(1-2x)$, so the two roots required by $\rho(AB)$ and the additional symmetric root exhaust degree three. The branch at infinity is exceptional, with $z/t\to3$. The finite points satisfy all three rules.

Finally (3)–(4) give $\limsup(-\log S)/h_F(E)\le 2\ell/d$, proving (2). The bound is uniform in the limiting exponent over fixed algebraic relations. The exceptional points, approximation thresholds and other constants may depend on the relation. In particular this argument leaves open a changing algebraic relation, a transcendental limiting shape, and sequences of lifts escaping every fixed curve. [CP-IR32](../../checkpoints/CP-IR32-sharp-algebraic-approach.md) records the inputs and scope.
