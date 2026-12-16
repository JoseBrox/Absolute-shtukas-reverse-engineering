# CP122-M. Tests for matching labels after evaluation

Main/D · F0.7b · [Checkpoint](../../checkpoints/CP-122-support-triage-and-comparison-corrections.md) · [Sources](../../references.md#cp-122)

[CharlesHoskinson, PR 23](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/23) supplies the three tests below. [Support/S](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/980454c45171baa6cd91b5ca4a1af1ec5a24f7c6/mailbox/replies/S-020-CP-S20.md) extends the first to arbitrary shapes, the second to selected labels and the third to variable losses. We adopt these as diagnostics. We add a quantitative error term for detectors and a characteristic-zero improvement of the two-root bound. They concern exact finite presentations, without an assumed identification with CP121-X.

## 1. Which polynomial names remain distinct?

Following [round 131](https://github.com/CharlesHoskinson/Absolute-shtukas-reverse-engineering/blob/c4580d6659912f647c77c4be673b0ba1ad89502a/research/comparison-notes/rounds/131/Evaluation.md), let evaluation of the span of a finite monomial set $A$ over a field have rank $d$. For each nonzero relation $f_i$ let $T_i$ be the set of nonnegative exponent vectors translating its support inside $A$. For any monomial order, with $\ell_i$ the leading exponent,
$$
             d\le |A|-\left|\bigcup_i(T_i+\ell_i)\right|.                 \tag{1}
$$
Keep a translated relation for each distinct leading exponent. These are independent by their leading terms. This proves Support's extension without requiring the value algebra to be a field. In the box $[0,v]^u$ a relation of individual degrees $h_i\le v$ therefore forces $d\le(v+1)^u-\prod_i(v+1-h_i)$. A strict reverse inequality certifies injectivity on the smaller box. The analogous count for total degree at most $v$ removes $\binom{v-h+u}{u}$ monomials for a relation of total degree $h\le v$.

The strict inequality matters. For odd $v\ge3$ the contributor takes $\theta^{4v}=2$ and $x=(1-\theta^2)/(1+\theta^2)$, $y=2\theta/(1+\theta^2)$. The denominator is a unit by the finite geometric series. Over an indeterminate $T$ the parametrization has kernel $(X^2+Y^2-1)$ by division in $Y$ and the even and odd parts under $T\mapsto -T$. The dimension on the box is $(v+1)^2-(v-1)^2=4v$. After multiplication by $(1+T^2)^{2v}$ the numerator degree is at most $4v$ and values at $i,-i$ are opposite (only $X^vY^v$ can survive). The polynomial $T^{4v}-2$ has value $-1$ at both, so specialization is injective on the numerator space by Eisenstein. Thus the bound can be attained with a genuine collision. This says nothing about a prescribed digit minor or reduction at an untested prime.

## 2. What small leakage implies

Use the linear algebra of [round 135](https://github.com/CharlesHoskinson/Absolute-shtukas-reverse-engineering/blob/c4580d6659912f647c77c4be673b0ba1ad89502a/research/comparison-notes/rounds/135/Pivots.md). For $D$ positions let $F_i^-,F_j^+:k^b\to V$ be sections over a field $k$, assembled as block diagonal maps. Let $R$ be an invertible $D$ by $D$ matrix and
$$
     \Delta=(R\otimes I_V)F^- - F^+(R\otimes I_b).
$$
For each of $D-t$ selected rows, label some nonzero entries as matched. Write $B$ for the matrix of the remaining entries in these rows, zero elsewhere. Suppose a row detector $P_j:V\to k^b$ satisfies $P_j F_j^+=I$. For row $j$ and input $i$ define
$$
        E_{ji}=R_{ji}P_jF_i^- - (R_{ji}-B_{ji})I
$$
on selected rows, and set it to zero on omitted rows. With $P$ the direct sum of these detectors extended by zero, we have
$$
  P\Delta=E-B\otimes I_b,\qquad
  b\,\operatorname{rk}B\le\operatorname{rk}\Delta+\operatorname{rk}E.      \tag{2}
$$
Thus there is an injective matching on at least $D-t-(\operatorname{rk}\Delta+\operatorname{rk}E)/b$ positions: a maximal nonzero minor of the matched matrix on the selected rows supplies it. The same rank bound holds for a vertical stack, with the two error ranks taken on the stacks. This form charges failure of either annihilation or exact cancellation and permits shared low-rank errors. One cannot charge only the worst individual block.

In particular $E=0$ when all matches give the target section and the wrong sections together have span disjoint from its image. Then take the inverse on the target and zero on that span. In the jet setting the detecting tests can come from multiplying all small tests by $H^{A+1}$. This requires that the small tests already identify the truncated increment coordinates, the multiplication fit within the allowed space (for the stated weights $h(A+1)+sA\le L$), and the zero and nonzero base evaluations of $H$ have the stated meaning after normalization. The power kills all increments through weight $A$ at a zero and is a unit modulo higher increments at a nonzero base. This is a sufficient condition. We have no such uniform detector for arbitrary mixed shift flags.

Another useful form holds when $r$ transports use common inputs and their $r$ output images form a direct sum at each row. Let $K$ be the common kernel of the discrepancies. Then for a nonzero coefficient vector $c$,
$$
                 rb\,\operatorname{rk}\left(\sum_i c_i R_i\right)
                    \ \ge\ \dim K .
$$
Record the $b$-blocks of every $(R_i\otimes I_b)v$ at a row basis of the combination. For $v\in K$ zero records force the combined input image zero at the basis rows, hence everywhere. Directness forces all output blocks of one active invertible transport to vanish, so $v=0$. This recovers the dense-row argument in the contributor's note. Small rank error alone has no implication of exact matching without a hypothesis like detection or directness.

## 3. Two simple roots and a central shift

Use exactly the forward and reverse matching hypotheses in [round 140](https://github.com/CharlesHoskinson/Absolute-shtukas-reverse-engineering/blob/c4580d6659912f647c77c4be673b0ba1ad89502a/research/comparison-notes/rounds/140/Rectangle.md). For clarity, over a field extension $F/K$ write the upper unitriangular group in coordinates with product
$$
        (x,y,z)(u,v,w)=(x+u,y+v,z+w+xv).
$$
Let $X(a)=(a,0,0),Y(b)=(0,b,0)$ and
$$
        S=\{y,z\in K\}\ \cup\ \{x,z-xy\in K\}.
$$
Start with a finite nonempty list in the group over $K$. Lists have uniform index mass and may repeat values. On a forward step each destination has a word of simple moves. For each nonzero move with prior prefix $P$, require a partial injection on the old list by right multiplication by $PX(a)P^{-1}$ or $PY(b)P^{-1}$ of the same type with a fixed nonzero offset for that occurrence. Offsets may differ from the actual moves. The mean over destinations of the sum of missed fractions is at most $B$. In reverse, from list $B_0$ to $A_0$, require on $B_0$ a partial injection by left multiplication by each $g\in A_0$, averaging its loss over $g$. Their averages summed over any consecutive reverse run are at most $R_0$.

For $\eta>0$ and $0\le\delta<1/2$ suppose $B/\eta+R_0\le\delta$. Every list along the path has mass at least $1-\delta$ in a two-sided translate of $S$ under **either** sufficient condition
$$
\begin{array}{ll}
 5\delta+6\eta<1,\quad 2\delta+\eta<1/2 &\text{over any field (Support)},\\
 2\delta+2\eta<1 &\text{in characteristic zero (Main/D)} .
\end{array}                                                            \tag{3}
$$
Consequently a central shift by an element outside $K$ can match at most $2\delta$ of the terminal list. With $B=1/320,R_0=1/16$, Support's $\eta=3/40$ gives $\delta=5/48$. In characteristic zero take $\eta=43/100$ and $\delta=3/43$, giving concentration at least $40/43$ and matched fraction at most $6/43$.

**Proof.** Write $w=L g D$ in the old coordinates so that $w\in S$ off mass at most $\delta$. Good destination words have every required loss at most $\eta$. At most $B/\eta$ of destinations are discarded by averaging. If only one move type occurs on the good words, their values belong to $S$ already. Otherwise consider any two good occurrences of opposite types. In the $w$ coordinates their matches are right multiplications by
$$
             R=(a,0,-av),\qquad T=(0,b,ub)
$$
where $v,u$ are the respective second and first coordinates of $D^{-1}P$ for their own prefixes. For a fixed simple pair the allowed central entries in $S$ are either empty or a single coset of $K$. A matched $R$-edge inside $S$ with $a\in K^\times$ forces $y+v\in K$. For $y\in K$ subtract central coordinates. For $y\notin K$ subtract $z-xy$. Likewise a $T$-edge inside $S$ with $b\in K^\times$ forces $x+u\in K$, by using central coordinates for $x\notin K$ and $z-xy$ otherwise.

Over arbitrary fields the partial injections give simultaneous membership in $S$ of $w,wR,wT,wRT,wTR$ at some index: the excluded mass is at most $5\delta+3(\rho_R+\rho_T)$ where $\rho$ denotes a loss. The two endpoints force $ab\in K$. The four pairs of simple coordinates each have a coordinate in $K$, so at least one of $a,b$ is in $K$, hence both. The single-edge tests now give mass at least $1-2\delta-\eta>1/2$ for the respective coset conditions inside $S$.

In characteristic zero the directed graph on indices of one such partial injection consists of paths including isolated vertices. There are exactly $\rho$ times the list size many paths, since the nonzero translation has infinite order and there are no cycles. If $a\notin K$, each path for $R$ hits any specified $x$ coset modulo $K$ at most once. The corresponding assertion holds for $b\notin K$ and $y$. If both offsets are outside $K$, membership in $S$ therefore has mass at most $\rho_R+\rho_T$, impossible. If just $a$ is outside, the single-edge test for $T$ gives mass at least $1-2\delta-\rho_T$ in one $x$ coset, greater than $\rho_R$. The other case is symmetric.

Now $a,b\in K^\times$. On an $R$-path the second coordinate is constant. When $y+v\notin K$ the path visits $S$ at most once. For $y\in K$ the central increment $-av$ is outside $K$. For $y\notin K$ the increment of $z-xy$ is $-a(v+y)$ outside $K$. Neither can return modulo $K$ in characteristic zero. Similarly a $T$-path with $x+u\notin K$ visits $S$ at most once, using increment $ub$ of $z-xy$ if $x\in K$ and $(x+u)b$ of $z$ otherwise. Thus the appropriate coset condition inside $S$ has mass at least $1-\delta-\eta>1/2$.

In either case all $X$ occurrences force the same coset of $y$, and all $Y$ occurrences the same coset of $x$. Pick one $w_0$ in both majority sets. Start all words at $w_0 D^{-1}$ with a common central adjustment putting it into $S$: a first $X$ forces the second coordinate into $K$, and a first $Y$ forces the first into $K$. If both occur both simple coordinates are in $K$. Before each actual $X$ the second coordinate lies in $K$ by the prefix condition, so the move preserves membership. Before $Y$ the first coordinate lies in $K$ and $z-xy$ is preserved. Thus all good destinations belong to a common translate. A reverse step adds at most its average loss by averaging $LghD$ over independent indices $g,h$ and fixing a suitable $h$. This propagates (3) from the starting list. A central shift outside $K$ must have an exceptional endpoint, proving the last bound.

This rules out a particular low-loss path to a full field box from subfield masks. It does not exclude other paths or give an obstruction to CP121-X. In particular a small discrepancy for one **composite** transport supplies no intermediate matching hypotheses.
