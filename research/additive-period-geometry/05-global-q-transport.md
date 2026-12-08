# AP10 — A common q-difference transport and integral finite-jet descent

**Status:** explicit constructions and elementary proofs in a restricted formal category. No assertion that this is the sought absolute shtuka or a comparison at a varying rational point. Independent review, priority search and formal verification pending. See [CP-C03](../../checkpoints/F0-5c-C03-q-regulator.md).

## AP10a. Exact all-power descent before specialization

Let $q,t$ be formal variables, $B=\mathbb Q(q)[[t]]$, $[n]_q=(q^n-1)/(q-1)$ (a polynomial for positive integers), $\sigma(q,t)=(q,qt)$, and $\phi_m(q,t)=(q^m,t^m)$ for positive integers $m$. The latter denotes substitution on coefficients and the formal parameter, not ordinary restriction between Habiro stages. The two substitutions commute. Put
$$
D_{s,m}=\sum_{n\ge1,\ m\nmid n}\frac{t^n}{[n]_q^s},\quad s=1,2,\qquad
d_m=\operatorname{diag}(1,[m]_q,[m]_q^2).
$$
For $m=1$ the sums are zero. With $E_{ij}$ the matrix units, $b=q-1$, $a=bt/(1-t)$, define three separate rank-three q-difference systems $\sigma Y=A Y$ and transports $F_m=d_m G_m$:
$$
\begin{array}{c|l|l}
t&A&G_m\\\hline
x&I+aE_{21}+bE_{32}&I-D_{1,m}E_{21}-D_{2,m}E_{31}\\
1-x&I-bE_{21}-aE_{32}+b^2t/(1-t)E_{31}&I+D_{1,m}E_{32}+D_{2,m}E_{31}\\
1/x&I+(a+b)E_{21}-bE_{32}&I-D_{1,m}E_{21}+D_{2,m}E_{31}
\end{array}
$$
In each row, $t$ is an independent formal parameter around its own zero. There is **no claim of q-dependent transition maps identifying the three charts**. The first-order limit of $\sigma Y=A Y$ as $q\to1$ gives $t\,dY/dt$ equal to the corresponding connection coefficient in AP6; the reflection correction is second order in $q-1$. The first chart is already nontrivial as a regular formal q-difference module: at $t=0$ a regular invertible change of basis only conjugates $I+bE_{32}$, since $\sigma$ is identity there. It cannot turn it into the identity.

**Proposition.** In each chart separately,
$$
\sigma(F_m)A=\phi_m(A)F_m,\qquad F_{mn}=\phi_m(F_n)F_m.
$$
Thus the $F_m$ are actual compatible morphisms to the corresponding pulled-back difference systems, not unrelated numerical gauges.

**Proof.** Coefficientwise,
$$
(\sigma-1)D_{1,m}=b\left(\frac{t}{1-t}-\frac{t^m}{1-t^m}\right),
\quad(\sigma-1)D_{2,m}=bD_{1,m},\qquad \phi_m(b)=[m]_q b.
$$
Conjugating $\phi_m(A)$ by $d_m$ divides its $(i,j)$ entry by $[m]_q^{i-j}$ for $i>j$. These identities give the first subdiagonal equations. The remaining central equation in the first chart is $-\sigma D_2=-D_2-bD_1$, and in the inversion chart it is $\sigma D_2=D_2+bD_1$. For the reflection chart it is
$$
\sigma D_2-b\,\sigma D_1+b^2t/(1-t)=D_2+b^2t^m/(1-t^m).
$$
This explains why the quadratic correction in that chart is necessary. For the second assertion, partition the indices not divisible by $mn$ into those not divisible by $m$ and the remaining indices $mk$ with $n\nmid k$. Using $[mk]_q=[m]_q[k]_{q^m}$ yields
$$
D_{s,mn}=D_{s,m}+[m]_q^{-s}\phi_m(D_{s,n}).
$$
In each fixed chart the off-diagonal matrix units in $G_m-I$ multiply to zero, and conjugation by $d_m$ gives the weight factors in this formula. Multiplication proves the cocycle, including the identity at $m=1$. QED.

## AP10b. Integral p-Frobenius at the formal neighborhood of q=1

For each prime $p$, set $I_p=(p,q-1)$ and use the $I_p$-adic completion of $\mathbb Z[q,q^{-1},t,(1-t)^{-1}]$. In this ring all $[n]_q$ with $p\nmid n$ are units. Since
$$
[p^k]_q=\prod_{j=0}^{k-1}[p]_{q^{p^j}}\in I_p^k,\qquad q^{p^k}\equiv1\bmod I_p^k,
$$
the coefficients $[n]_q^{-s}$ for $p\nmid n$ are periodic modulo $I_p^k$ with period $p^k$. For example, use $[n+p^k]_q=[n]_q+q^n[p^k]_q$. Therefore $D_{s,p}$ is realized in this completion as the limit of
$$
\frac{\sum_{1\le n<p^k,\ p\nmid n}t^n/[n]_q^s}{1-t^{p^k}}.
$$
The denominator is a unit modulo $I_p$ because $1-t^{p^k}=(1-t)^{p^k}$ in the residue ring. Compatibility modulo $I_p^k$ follows from the periodic coefficient calculation: expansion of polynomials localized at $1-t$ into formal power series is injective modulo $I_p^k$, as follows by clearing the denominator. The substitutions $\sigma,\phi_p$ act on the completion, since $1-qt$ and $1-t^p$ are units modulo $I_p$. Thus the displayed $G_p$ and their inverses are integral here. Specialization at $q=1$ recovers AP6's actual depleted series and its continuation (at each of the three admissible affinoids) and the original $p$-weight factors. This result is not continuation of all the $\phi_m$ on one global affinoid for arbitrary $m$.

**Cyclotomic obstruction to the unsaturated infinite construction.** At a primitive $d$-th root $\zeta_d$, $d>1$, take a prime $p\nmid d$. The coefficient of $t^d$ in $D_{s,p}$ has a pole of order exactly $s$ at $\zeta_d$, while $[p]_q$ is a unit there. Hence the displayed $F_p$ is not integral in that chart at the $d$-th cyclotomic component. Regular invertible source and target basis changes cannot turn a matrix with a pole into a regular one, because multiplying by their regular inverses would recover the original. The prime-to-$d$ substitution preserves the $d$-th component. This is a fixed-lattice obstruction to literal full Habiro descent of this presentation, not an obstruction to twisted or saturated lattices.

## AP10c. Exact finite-jet repair over the original coefficient ring

For $N\ge1$ put
$$
C_N(q)=\prod_{d=2}^{N}\Phi_d(q),\qquad L_N=C_N(1)=\operatorname{lcm}(1,\ldots,N).
$$
The empty product is 1. Cyclotomic factorization of $[n]_q$ shows that $C_N$ is the monic polynomial lcm of all $[n]_q$ for $n\le N$. Evaluating at 1 gives the stated integer lcm: the only cyclotomic factors with value greater than 1 are prime-power factors, of value that prime.

Work modulo $t^{N+1}$ and change to the enlarged basis $H_N=\operatorname{diag}(1,C_N^{-1},C_N^{-2})$ in each coefficient block. Then
$$
A_N'=H_N^{-1}AH_N,\qquad
F_{m,N}'=\phi_m(H_N)^{-1} F_m H_N
=\operatorname{diag}(1,\delta_m,\delta_m^2)\,(H_N^{-1}G_mH_N),
\quad \delta_m=\frac{[m]_q C_N(q^m)}{C_N(q)} .
$$
All entries lie in $\mathbb Z[q,q^{-1},t]/(t^{N+1})$. For $A_N'$ this is immediate; for the normalized $G_m$ it follows by clearing $[n]_q^s$ using $C_N^s$. For $\delta_m$, test every primitive $d$-th root with $2\le d\le N$. If $d\mid m$, then $[m]_q$ vanishes. Otherwise $\zeta_d^m$ has order $d/\gcd(d,m)$ in $[2,N]$, so $C_N(q^m)$ vanishes. The cyclotomic factors are distinct, and monic division gives an integral polynomial quotient. Its value at 1 is $m$. The two identities in AP10a survive the change of basis. Both the normalized matrix and its inverse are integral. The modification is injective over the indicated polynomial jet ring, and invertible after inverting $\delta_m$, since this is a nonzero polynomial. This gives a finite integral q-jet system with a genuinely global all-power Frobenius cocycle. Base change of its matrices to Habiro coefficients at a fixed $N$ is possible; neither nonzerodivisor assertions after arbitrary base change nor compatibility of the saturated lattices as $N\to\infty$ have been proved. In particular these are chartwise jet systems, not a glued q-curve.

## AP10d. Independent adelic slope and norm bounds for the finite jets

At $q=1$, use the rational coefficient space of dimension $3(N+1)$, with the original coefficient basis orthonormal at infinity. At finite places use the lattice
$$
U_N=\bigoplus_{j=0}^N t^j\left(\mathbb Z e_1\oplus L_N^{-1}\mathbb Z e_2\oplus L_N^{-2}\mathbb Z e_3\right).
$$
For any nonzero rational quotient of rank $r$, choose $r$ independent images of the original standard unit basis. They have norm at most one for the quotient Euclidean metric. Their covolume is at most one by Hadamard, and the quotient lattice contains them. Thus every quotient has nonnegative Arakelov degree, and the minimum quotient slope is at least zero. This argument uses a fixed Euclidean coefficient metric and an independently defined integral saturation, not the height deficit.

At every finite place the $q=1$ normalized $G_m$ and its inverse are lattice automorphisms, with operator norm 1. At infinity they are convolution operators, sums of shifts in the truncated coefficient basis; the triangle inequality gives
$$
\max(\|G_m\|_\infty,\|G_m^{-1}\|_\infty)
\le 1+\sum_{j=1}^N1/j+\sum_{j=1}^N1/j^2.
$$
The inverse just negates the off-diagonal part. Hence the logarithmic overhead is $O(\log(2+\log N))$, uniformly in $m$ and the chart. The raw diagonal Frobenius has not been declared norm-free as an isomorphism: at $q=1$ it still has factors $1,m,m^2$.

Compared to the ordinary integral jet lattice the index is $L_N^{3(N+1)}$; the reverse identity from the enlarged lattice to the ordinary one, with the same infinite metric, has total positive log operator norm $2\log L_N=O(N)$ (Chebyshev's bound for the lcm). In particular this **operator** loss is sublinear in $h$ if $N=o(h)$. It is not a bound for an evaluation at $t=a/c$: such an evaluation does not even define a homomorphism on the nilpotent jet ring over a field. No relation between $N$ and the AP4 tensor exponent or multiplicity has been established. Nor can a fixed polynomial $C$ remove the infinitely many different cyclotomic poles in AP10b. These are essential remaining boundaries.

## Actual literature comparison: what descent is and is not supplied

- P. Scholze (joint with G. Stefanich), [Geometry and Higher Category Theory, Gestalten notes](https://people.mpim-bonn.mpg.de/scholze/Gestalten.pdf), Lecture XIII, especially Conjecture 13.3, Proposition 13.4, Remark 13.5, Theorem 13.6 and Conjecture 13.7. The Habiro/p description in Prop. 13.4 and its adjoining discussion concerns the specified covering/coefficient setting; the full global Galois descent datum is explicitly left unexplored. Theorem 13.6 concerns the rational p-adic setting. Conj. 13.7 is about existence of compatible addition after covers of the non-Archimedean base. The discussion of Aoki's work and the vanishing of rational distinct-Tate-weight maps on the special locus are not an all-place norm theorem. We neither apply a conjecture as a theorem nor claim AP10's finite jet lattices descend through those covers.
- D. Lahoti and D. Manam, [Cohomology theories in the moduli of ring stacks, v3](https://arxiv.org/abs/2510.09582v3), Theorem 1.7.4 (fully faithful syntomification in the stated p-nilpotent setting and its essential-image condition), Remark 1.7.8 (q-Hodge direction), §5.4 and Conjecture 5.10. These are relevant to constructing an actual common category; the multi-leg direction is not an established Archimedean comparison and the authors explicitly distinguish the derived/ordinary ring-stack issues. No categorical hypothesis for descent of AP10 has been checked.
- The relative Habiro/q-Hodge literature in the project bibliography, including Wagner's [arXiv:2510.04782](https://arxiv.org/abs/2510.04782), gives relative comparison constructions or conjectural extensions with specific hypotheses. It does not by itself identify these explicit finite-jet Frobenius transports with a motivic regulator or supply its Archimedean metric.

**Exact next problem:** construct compatible chart and jet-refinement comparisons in an actual absolute coefficient category, or bypass the finite formal jets by a regulator with independently controlled arithmetic specializations. AP11–13 pursue the latter. The two constructions have not been identified.
