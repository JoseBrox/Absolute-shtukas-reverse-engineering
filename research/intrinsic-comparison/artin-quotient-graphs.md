# Quotient ramification graphs, tame repair and the wild finite defect

**Scope.** This is a finite local comparison for the actual [ramified Galois graph of CP137](galois-graph-artin-local.md). It identifies the error in taking quotient graph intersections after reduction, proves a different-controlled repair, and records actual norm, trace and Frobenius behavior. It does not prove global Artin holomorphy, GRH, or an arithmetic prime-selection theorem.

Let $E/F$ be a finite Galois extension of nonarchimedean local fields of characteristic zero, let $G=\operatorname{Gal}(E/F)$, and put $A=\mathcal O_F$, $B=\mathcal O_E$, with $v_E(\pi)=1$ for an $E$-uniformizer. Let $H\le G$, $M=E^H$, $B_0=\mathcal O_M$, $e_H=e(E/M)$, and $d_H=v_E(\mathfrak D_{E/M})$. No normality of $H$ is assumed unless a quotient group is explicitly used. The local fields have finite residue fields; $B$-lengths below count each copy of the residue field of $B$ as one.

## 1. Integral intersection and its finite-precision correction

Write $V=B^G$ for the product of the labelled graph coordinates with right $H$-action $(R_hy)_\sigma=y_{\sigma h}$. Let $R$ be the image of the injective map
$$
 B\otimes_A B\longrightarrow V,\qquad b\otimes a\longmapsto (b\,\sigma(a))_\sigma .
$$
Let $S=V^H$ be the tuples constant on the cosets $\sigma H$, and $R_0$ the image of $B\otimes_A B_0$ in $V$. Then
$$
 R_0=R\cap S.
$$
Indeed the graph map is injective by separable generic splitting and $A$-flatness, and right $H$ acts on the second tensor factor. Taking invariants is a finite equalizer, which commutes with flat base change $B\otimes_A-$. Thus $R_0$ is saturated inside $R$; it need not be saturated inside $S$.

For $n\ge0$ put $R_n=\operatorname{im}(R\to V/\pi^n V)$. Since $H$ merely permutes slots, $(V/\pi^nV)^H=S/\pi^n S$. The extra integral classes seen by taking the quotient graph after reduction form
$$
 \begin{aligned}
 K_n&=R_n^H/\operatorname{im}(R_0)\\
    &\cong \frac{(R+\pi^n V)\cap S}{R_0+\pi^n S}
     \cong \frac{A_0\cap \pi^n T}{\pi^n A_0},
 \qquad A_0=S/R_0\subset T=V/R .
 \end{aligned}
$$
The last identification is by the map $S\to V/R$. Writing $C=T/A_0$, application of reduction to $0\to A_0\to T\to C\to0$ gives the exact length identity
$$
 \ell_B(K_n)
    =\ell_B(A_0/\pi^n A_0)+\ell_B(C/\pi^n C)-\ell_B(T/\pi^n T).
$$
The same correction is canonically
$$
 K_n \cong
 \ker\!\left(H^1(H,R\cap\pi^nV)\longrightarrow H^1(H,R)\right),
$$
by applying invariants to $0\to R\cap\pi^nV\to R\to R_n\to0$. This is a statement about the labelled finite quotient graph, not a full derived descent assertion. The largest graph Smith order in CP137 is $d_{E/F}$, so $K_n=0$ once $n\ge d_{E/F}$. At smaller $n$, the Smith profile of $T$ alone does not determine the correction: the formula also uses the intersection and projection quotients.

## 2. A different-controlled trace repair; equivariance and norms

The classical trace ideal identity is
$$
 \operatorname{Tr}_{E/M}(\pi^a B)
       = \pi_M^{\lfloor(a+d_H)/e_H\rfloor} B_0,\qquad a\in\mathbb Z .
$$
Indeed, containment in $\pi_M^k B_0$ is equivalent to $\pi_M^{-k}\pi^aB\subseteq \mathfrak D_{E/M}^{-1}$. The latter criterion uses the trace dual because multiplying by an element of $B$ preserves the ideal being tested. Taking the largest such $k$ gives equality.

Put $\Delta=d_H-e_H+1\ge0$. The trace identity says that $\Delta$ is the **least denominator exponent of a trace-one element**: there is $c\in\pi^{-\Delta}B$ with $\operatorname{Tr}_{E/M}(c)=1$, and none lies in $\pi^{-\Delta+1}B$. Define an integral linear correction
$$
 (T_c y)_\sigma = \pi^\Delta
       \sum_{h\in H}\sigma h(c)\,y_{\sigma h}.
$$
Its values are constant on $\sigma H$, and its restriction to $S$ is $\pi^\Delta$ times the identity. For a pure graph tensor $b\otimes a$ the result is the quotient graph of $(\pi^\Delta b)\otimes\operatorname{Tr}_{E/M}(ca)$, with the trace integral by the displayed ideal identity. Thus $T_c(R)\subset R_0$. Applying $T_c$ to a representative of $K_n$ shows
$$
 \pi^\Delta K_n=0\quad\text{for every }n.
$$
In particular a **tame relative extension** makes finite quotient intersection exact at every precision, even if $M/F$ is wild. The bound is not generally sharp for $K_n$ itself (see §5).

The unscaled map $P_c=\pi^{-\Delta}T_c$ commutes with first-factor semilinear Galois action: the latter is $y_\sigma\mapsto s(y_{s^{-1}\sigma})$. If $t$ normalizes $H$, the right translation satisfies $P_c R_t=R_tP_{t^{-1}c}$ by reindexing. Hence for $J\le H$ this formula is right-$J$-equivariant exactly when $c\in N=E^J$. Since $\operatorname{Tr}_{E/M} c=|J|\operatorname{Tr}_{N/M}c$ there, the least $E$-denominator of such a trace-one element is
$$
 e(E/N)\bigl(d_{N/M}-e(N/M)+1\bigr)+v_E(|J|).
$$
Here $d_{N/M}=v_N(\mathfrak D_{N/M})$. The formula follows by applying the trace-ideal identity for $N/M$ to the fractional ideal containing a preimage of $1/|J|$. For relative inertia $J=I_H$, $N/M$ is unramified and the minimum is $v_E(e_H)$, so tame extensions admit an integral right-inertia-equivariant correction. Full right-$H$ equivariance is stricter: a generic coset-linear retraction fixing $S$ must then give equal weight to every slot in each fibre, hence use $|H|^{-1}\sum_{h\in H}$. Its least integral denominator exponent is $v_E(|H|)$, positive even for an unramified extension of degree $p$. Equivariance for inertia and a residue Frobenius lift together implies full right-$H$ equivariance. Thus an inexpensive correction over the actual graph is not automatically an inexpensive equivariant split.

The coordinate norm $y\mapsto (\prod_{h\in H}y_{\sigma h})_\sigma$ takes $R$ into $R_0$ *integrally*, without the trace-one denominators. It is the determinant norm of the finite free $R_0$-algebra $R$, by base change of $B/B_0$ and equality on the split generic graph. Norms compose in towers, their reductions commute with residue Frobenius, and their derivative at 1 is the trace by $\det(1+\epsilon U)=1+\epsilon\operatorname{tr}(U)$ for $\epsilon^2=0$. On actual residue elements,
$$
 \overline{N_{E/M}(x)}=N_{\kappa_E/\kappa_M}(\bar x)^{e_H},
 \qquad
 \overline{\operatorname{Tr}_{E/M}(x)}
       = e_H\operatorname{Tr}_{\kappa_E/\kappa_M}(\bar x).
$$
Each residue action has $e_H$ lifts in $H$, which proves the formulas. For instance, after unramified quadratic base change of $\mathbb Q_3(\zeta_9)/\mathbb Q_3(\zeta_3)$, the common residue field is $\mathbb F_9$ and the field norm reduces to $x\mapsto x^3$, not the identity residue norm.

There is also a direct high-depth calibration. If $n>d_H$ and $t_n=\lfloor(n+d_H)/e_H\rfloor$, then
$$
 N_{E/M}(1+\pi^nB)=1+\pi_M^{t_n}B_0 .
$$
For $x\in\pi^nB$, the degree-$j$ symmetric term of $N(1+x)-1$ for $j\ge2$ has $M$-valuation at least $\lceil jn/e_H\rceil>t_n$. The trace surjects onto the first target graded piece. As $m$ ranges over integers $\ge n$, $t_m$ reaches every integer $\ge t_n$. Correct each successive target digit by the trace at a suitable deeper $m$ and multiply the preimages; completeness gives the claimed equality. This is a sufficient high-depth range, not a sharp shallow norm formula.

## 3. Transport the labelled quotient breaks, not the unlabelled profile

Suppose $E/F$ is totally ramified in this section. For any $H$ as above set $\Pi=N_{E/M}(\pi)$, a uniformizer of $M$ (a sign is immaterial). For distinct cosets $\sigma H,\tau H$,
$$
 v_E(\sigma\Pi-\tau\Pi)
     =\sum_{h\in H}v_E(\sigma\pi-\tau h\pi).
$$
To prove it, take the monic minimal polynomial $f$ of $\pi$ over $M$. Evaluating $\tau(f)$ at $\sigma\pi$ gives the product on the right, whereas $\sigma(f)(\sigma\pi)=0$. The constant coefficient of $\tau(f)-\sigma(f)$ is, up to sign, $\tau\Pi-\sigma\Pi$. Every other coefficient difference is divisible by the same element in $B$: the coefficients lie in $B_0=A[\Pi]$, since $M/F$ is totally ramified, and a polynomial difference is divisible by its argument difference. After multiplying the other terms by positive powers of $\sigma\pi$, their valuations are strictly higher than the constant term's valuation. This gives the identity without assuming normality of $H$.

If $H$ is normal this is precisely the classical coset formula
$$
 i_{G/H}(\bar\sigma)=e_H^{-1}\sum_{h\in H}i_G(\sigma h)
 \quad (\bar\sigma\ne 1),\qquad i_G(u)=v_E(u\pi-\pi).
$$
The convention is lower numbering ($i_G$ is one plus the last nontrivial lower index for a nonidentity element of inertia). In either case, the labelled pair-minors of CP137 recover the quotient-node distances. The quotient nodes $\sigma\Pi$ are distinct and form a transitive isometric $G$-set, so their congruence partitions again have equally sized fibres and nested regular refinements. The same mixed-radix Newton proof as CP137 thus computes the quotient graph Smith orders over $B$ from these distances: if $c_\ell$ is the number of congruence classes modulo $\pi^\ell$ on the quotient nodes, the $m$-th order is $\sum_{\ell\ge1}\lfloor m/c_\ell\rfloor$. This applies also when the intermediate field is not Galois over $F$.

For a representation inflated from a normal quotient in the totally ramified case, the classical conductor sum can be written $e(E/F)^{-1}\sum_{u\ne1}i_G(u)(\dim V-\chi(u))$. Grouping by $\sigma H$ gives exactly the quotient conductor by the coset identity; the identity coset contributes zero. At arbitrary residue degree, the Euler factors for inflation agree by the usual quotient description of inertia and arithmetic Frobenius on its invariants. These numerical compatibilities do not force $K_n=0$ at finite precision.

## 4. An exact wild family; normalizations

For every odd prime $p$ take
$$
 E=\mathbb Q_p(\zeta_{p^2}),\qquad M=\mathbb Q_p(\zeta_p),\qquad
 z=\zeta_{p^2},\quad\pi=z-1 .
$$
Here $H$ has order $p$, and its $r=p-1$ cosets have representatives $z^a$, $1\le a\le p-1$. Distinct nodes within a coset have pair-difference order $p$ (their ratio is a primitive $p$-th root), and representatives across cosets have pair-difference order 1 (their ratio is primitive $p^2$). The graph evaluates polynomials of degree $<p(p-1)$ in the integral power basis of $z$. For $0\le n\le p$ every such vector is already constant modulo $\pi^n$ within cosets. Its values at the representatives have Smith orders $0,1,\ldots,r-1$: monic Newton evaluation proves this for degree $<r$, and monic polynomial division proves that higher degrees give no additional values on these representatives. In contrast the true quotient graph on $z^{ap}$ has orders $0,p,\ldots,p(r-1)$; at $n\le p$ it contributes only constants. These are the first Newton summand of the approximate image. Consequently
$$
 K_n\cong\bigoplus_{\substack{1\le i\le p-2\\ i<n}} B/\pi^{n-i}B
 \qquad(0\le n\le p).
$$
At $n=p$ its length is $(p-2)(p+1)/2$ and its largest order is $p-1$. Normalizing by the full graph $B$-rank $p(p-1)$ gives $1/2-1/[p(p-1)]$; normalizing by the quotient rank $p-1$ gives $p/2-1/(p-1)$. Neither divides by depth. The residue degree is one, so $B$-length here is also the base-$p$ logarithm of cardinality. The polynomial $X$ alone supplies a false coset-constant class at each $2\le n\le p$, since its first cross-difference has order 1 rather than $p$. Thus the defect can have growing exponent and nonvanishing graph-rank-normalized length, without contradicting eventual vanishing for a fixed field tower.

The sharp trace-one denominator is explicit in this family:
$$
 c=(1+z+\cdots+z^{p-1})/p,\qquad
 \operatorname{Tr}_{E/M}(c)=1,\qquad
 v_E(c)=(p-1)-p(p-1)=-(p-1)^2=-\Delta .
$$
The trace of each $z^j$ for $1\le j<p$ is zero. Full equivariant averaging would instead use $1/p$, of valuation $-p(p-1)$.

## 5. Independent exact $p=3$ checker and scope

For $E=\mathbb Q_3(\zeta_9)$ and $M=\mathbb Q_3(\zeta_3)$, $e_H=3$, $d_H=6$, $\Delta=4$. On the monomial basis with rows labelled $1,2,4,5,7,8$, let $L$ be the four within-fibre difference rows $(4-1,7-1,5-2,8-2)$, and $L'$ also include the cross row $2-1$. The exact checker [check_artin_quotient_p3.py](../../computations/check_artin_quotient_p3.py), run with Python 3.12.16, independently enumerates all minors, reduces in the cyclotomic integral ring, and tests their valuations after substituting $z=1+\pi$; coefficients of powers $0,\ldots,5$ have valuations distinct modulo 6, hence no cancellation. It finds $B$-Smith orders $(3,4,8,9)$ and $(1,4,5,8,9)$ for $L,L'$, respectively. Projecting the stacked image to the within-fibre rows, the additional cross-value length is
$$
 \ell_B\operatorname{im}(L'\bmod \pi^n)-
 \ell_B\operatorname{im}(L\bmod \pi^n).
$$
Subtracting the true quotient cross-value length $(n-3)_+$ yields $\ell_B K_n=0,0,1,2,1,0,\ldots$ at $n=0,1,\ldots$. Each $K_n$ is cyclic since the constant direction is already in $R_0$ and the target has only two cosets. Thus the maximum actual defect exponent is 2, strictly below the sharp trace-one denominator 4 (and below the equivariant averaging denominator 6). The script also checks the full graph Smith orders and the quotient-node orders independently. It is an exact finite arithmetic control, not a verification of an external analytic theorem.

### Provenance

- CP137 supplies the graph Smith and labelled local Artin comparison; FL21 and GT19 give the genuine wild Čech graph and trace-dual descent inputs. The finite quotient-intersection discrepancy and its bounds concern that actual graph, not replacing it by the split action nerve.
- R. Sharifi, [*Algebraic Number Theory*, Chapter 6](https://www.math.ucla.edu/~sharifi/notes/algnum-ch06.html), §6.2 for trace duality and Lemma 6.5.22 / Theorem 6.5.25 for the classical quotient/Herbrand formulas. K. Conrad, [*The Different Ideal*](https://kconrad.math.uconn.edu/blurbs/gradnumthy/different.pdf), §§4–5, for the different, trace and ramification conventions.
- The arithmetic-Frobenius Euler factor in the released Lean statement is read at [Sutherland’s readable pin 91ea0fd, ArtinHolomorphy lines 27–40](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/14-l-function-zeros/src/Statements/ArtinHolomorphy.lean#L27-L40). The separate [regularized holomorphy bridge](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/further/bridges/ArtinRegularizedHolomorphyProved.lean#L6-L22) invokes the genuine proof; [external verification](https://math.mit.edu/~drew/alpoge-anon-claude/further/index.html#artinregularizedholomorphy) is on the edition's further-theorem record. Direct source reading only; no local kernel replay or analytic implication claimed.
