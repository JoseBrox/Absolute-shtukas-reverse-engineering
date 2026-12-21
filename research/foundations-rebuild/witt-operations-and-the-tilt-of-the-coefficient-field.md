# Witt operations and the tilt of the coefficient field

**AP-007.19d.** The finite graph rings carry precise Witt evaluation maps. The inverse limit of Frobenius on the first window recovers the tilt of the full coefficient field, including when some graphs in that window fail to lift. Surjectivity of Frobenius on the first window forces every **integer** graph reduction to be onto. In that case the coefficient field is either unramified with perfect residue field or perfectoid, distinguished by a nilpotent test in that one window.

## 1. Evaluation of the ghost polynomials

Use the graph rings $R_t$, their valuations $w_t$, the complete valuation ring $R$ with field $K$, and the scalar group $G$ of [AP-007.19a](the-valued-field-of-scalar-graphs.md). Use the cyclic lifts $\Phi_t$ of [19b](lifting-frobenius-by-cyclically-invariant-relations.md), with $q(t)=\min(pt,t+1)$, and the additive output shifts $V_j:R_s\to R_{s+j}$. Let $W_l$ denote the usual $p$-typical Witt vectors of length $l$.

For $t>0$ in $G$ and $r\ge0$ there is a unital ring map
$$
 \begin{split}
        \gamma_{r,t}:W_{r+1}(R_t)&\longrightarrow R_{q^r(t)},\\
        (a_0,\ldots,a_r)&\longmapsto
          \sum_{j=0}^r V_j\big(\Phi^{r-j}(a_j)\big)|_{q^r(t)} .
 \end{split}                                                         \tag{1}
$$
In fact the ghost polynomial $w_r(X)=\sum_{j=0}^r p^j X_j^{p^{r-j}}$ is admissible through the displayed depth by [AP-007.19c (1)](the-exact-precision-of-polynomial-maps-on-graphs.md#1-precision), since $j+q^{r-j}(t)\ge q^r(t)$. The evaluation there gives (1). The defining integral polynomial identities of Witt addition and multiplication are identities after this evaluation by the substitution theorem of 19c. This proves the ring assertion even when some $a_j$ do not lift.

In the same way, for $r\ge1$ and Witt Frobenius $F$ and Verschiebung $\mathsf V$,
$$
 \begin{split}
     \gamma_{r-1,t}(F a)&=\gamma_{r,t}(a)|_{q^{r-1}(t)},\\
     \gamma_{r,t}(\mathsf V b)&=V_1\big(\gamma_{r-1,t}(b)\big)|_{q^r(t)} .
 \end{split}                                                         \tag{2}
$$
The second identity uses $w_r(\mathsf V b)=p w_{r-1}(b)$. These uses of the standard Witt polynomials do not posit any Witt structure on the graph rings.

## 2. The first window

Write $A=R_1$, a ring of characteristic $p$, and $\bar R=R/pR$. By valuation division in 19a, $\bar R$ identifies with the image of $R$ in $A$. It may at first be smaller than $A$. Put
$$
                   S=\varprojlim_{z\mapsto z^p} A.
$$
This is a perfect ring. Use $z=(z^{(0)},z^{(1)},\ldots)$ for an element, so $(z^{(i+1)})^p=z^{(i)}$. Define
$$
 \begin{split}
        \theta:W(S)&\longrightarrow R,\\
        \theta(a)|_{r+1}
           &=\gamma_{r,1}\big(a_0^{(r)},\ldots,a_r^{(r)}\big).
 \end{split}                                                         \tag{3}
$$
This is a unital ring map. Indeed $q^r(1)=r+1$, and the first line of (2) gives compatibility since Witt Frobenius over a characteristic-$p$ ring raises the coordinates to the $p$th power.

In particular $\theta([z])$ for a Teichmüller representative $[z]$ reduces to $z^{(0)}$. The same argument for all tails of the sequence shows that
$$
                  S=\varprojlim_{z\mapsto z^p}\bar R .                \tag{4}
$$
Thus the additional finite graphs, if any, do not introduce new compatible Frobenius sequences. We obtain the equivalences
$$
  \theta\text{ is onto}
      \ \Longleftrightarrow\
  S\longrightarrow\bar R\text{ is onto}
      \ \Longleftrightarrow\
  z\mapsto z^p\text{ is onto on }\bar R .                              \tag{5}
$$
The first implication is reduction modulo $p$. For the reverse, lift the residue by a Teichmüller representative, subtract, divide by $p$ in $R$ and continue. Both rings are $p$-adically complete, using perfection of $S$ for the source, and $\theta$ is continuous. The last equivalence follows directly from (4).

If Frobenius is onto on $A$ itself, then $\bar R=A$ by (3). Moreover $R\to R_n$ is onto for every positive integer $n$. Lift the residue of any graph at depth $n$ by an element of $R$, then subtract. The remainder is $V_1$ of a depth $n-1$ graph by [19a (3)](the-valued-field-of-scalar-graphs.md#3-division-with-a-precise-loss-of-accuracy). Induct and multiply the lift of that graph by $p$. It follows that
$$
                           R_n=R/p^nR .                               \tag{6}
$$
This induction by whole levels makes no assertion about an arbitrary smaller positive depth in $G$.

## 3. Valuation on the tilt

Define $z^\sharp=\theta([z])$. If $z\ne0$, its value in the tilt is
$$
       w^\flat(z)=p^r w_1(z^{(r)})\qquad\text{for any }z^{(r)}\ne0 .
$$
This is independent of such $r$ by the truncated product rule on $A$, and $w^\flat(z)=w(z^\sharp)$ by applying (3) to the tail and taking a $p^r$th power. In particular $z^\sharp\ne0$. Give zero value $+\infty$ in the valuation convention. Using a sufficiently late coordinate proves the valuation rules on $S$, including multiplicativity. The ring is complete: the condition $w^\flat(z)\ge p^r$ is exactly $z^{(r)}=0$, so a Cauchy sequence eventually stabilizes in each coordinate.

The ring $S$ is a valuation ring. For $w^\flat(z)\ge w^\flat(y)$ with $y\ne0$ take the quotients in $R$ of the sharps of the successive tails of $z$ and $y$. They are integral, and each is the $p$th power of the next. Their residues give the required quotient in (4). Consequently the fraction field $K^\flat$ of $S$ is complete and perfect of characteristic $p$. The valuation may be trivial. This is the usual multiplicative tilt construction, here recovered from finite graph operations before assuming that $K$ is perfectoid.

## 4. A perfectoid test

Use the rank-one field convention in mixed characteristic. A complete nonarchimedean field with $w(p)=1$ is perfectoid if the valuation is nondiscrete and Frobenius on its valuation ring modulo $p$ is onto. In the present notation this gives the exact test
$$
          K\text{ is perfectoid}\quad\Longleftrightarrow\quad
          \bar R\text{ has surjective Frobenius and is nonreduced}.   \tag{7}
$$
Indeed nondiscreteness gives a value strictly between zero and one and hence a nonzero nilpotent modulo $p$. Conversely such a nilpotent has a representative of value $0<c<1$. Surjectivity gives values $c/p^r$ by taking successive roots modulo $p$, proving nondiscreteness. One also gets the usual element of value $1/p$ by taking roots modulo $p$ of representatives of values $c$ and $1-c$ and multiplying.

If the graph ring $A$ has surjective Frobenius we can use $A$ itself in (7). In the reduced case there is no value strictly between zero and one. The field has value group $\mathbf Z$, since a nonintegral value could be translated into that interval. Thus $A$ is the residue field and is perfect. In this case $S=A$ via the first coordinate and $\theta:W(A)\to R$ is an isomorphism by (5) and reduction modulo $p$, using that $R$ has no $p$-torsion. In the nonreduced case (7) gives a perfectoid field and (3) supplies its Fontaine map. For a general component (7) must be applied to the liftable first-window graphs.

These are structural alternatives for the coefficient field. No assertion here makes either alternative automatic for the signed geometry, or gives a Frobenius lift acting on all its original labelled relations.
