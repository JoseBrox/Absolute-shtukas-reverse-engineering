# Tight flats and a selected subsequence

Persistent. [Original proof and provenance](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/aef69de9a009a41d32d1999b470ba538594e25fc/research/foundations-rebuild/tight-flats-and-a-selected-subsequence.md).

**AP-007.24m.** The mixed determinant and its geometric displacement estimate both split on every tight column flat. In particular one can give every marked column its own coordinate and insert a basis of the kernel as mandatory columns. This costs exactly zero in the arithmetic comparison. It also leaves the geometric error in the displacement estimate **unchanged**, even if the kernel columns are named individually at just one end.

The geometric problem after this substitution has a simple universal majorant. A word is shared between the first and third sites. The first two sites know a set of positions. Give the second site the letters in those positions. We prove that the extra price above the fixed-set average can be of order the log alphabet size **per selected letter**, even for polynomially rare selection. The selection fraction is rational throughout the statements below.

## 1. Splitting the arithmetic comparison

Use the marked geometry of [24d §1](paying-for-the-information-at-each-end.md#1-conditional-entropy-criterion), with all the original shifts, individual prime prices and conjugates in additional shifts. Consider a rational matrix
$$
                 M=\begin{pmatrix} B_1&D\\0&B_2\end{pmatrix},
      \qquad m=m_1+m_2,\qquad \theta=m_1/m ,
$$
where $B_i$ has full row rank $m_i>0$. Let $a=(a_1,a_2)$ be in the column basis polytope with total mass $m_1$ on the first group. This is the tightness condition. A basis using $m_1$ columns of that group consists exactly of two diagonal bases. Hence the $a_i$ belong to their respective basis polytopes. Conversely every such pair occurs on this face.

Write $V$ for $J$ or an individual $\phi_p$ and $C$ for the log determinant optimized over column prices, in the notation of 24d. Use the same input on a column wherever it occurs. Then
$$
 \boxed{\quad
       V_M^\star(a)=V_{B_1}^\star(a_1)+V_{B_2}^\star(a_2),
        \qquad C_M(a)=C_{B_1}(a_1)+C_{B_2}(a_2).
 \quad}\tag{1}
$$
In particular the excess per row $e$ of 24d is the average with weights $\theta,1-\theta$.

For $C$, retain just the indicated pairs of bases in Cauchy–Binet for the lower bound. Multiply all first-group prices by $e^T$ and let $T\to\infty$ for the reverse bound. For $V$, triangularity gives $V_M\ge V_{B_1}+V_{B_2}$ at every shift, yielding one direction. For the other, fix the shifts and raise all the first-group shifts by $T$. After subtracting $m_1 T$, the volume tends to the sum at the original shifts.

Here are details of that limit. Split each second-group column into its two separate pieces on the rows, which gives an upper bound. In the first rows use any basis of $B_1$ as coordinates. Splitting the added pieces further into scalar entries still gives an upper bound. By modularity, the gain from adding an entry in row $j$ is at most the gain from adding it to the single basis input at $j$, already present. These comparisons use the [presentation and projection rules](../intrinsic-comparison/volumes-of-linear-systems.md#3-equations-and-witnesses), or the corresponding geometric rules. The two-input gain has the form of a switch between $X$ and $Y-T+c$ above $X$, where $c$ includes any scalar valuation and $X,Y$ include the fixed shifts. At a prime it is bounded by the geometric switch gain by [13b (4) and its proof](prime-modifications-of-the-weighted-determinant-line.md#2-retaining-local-samples), after moving the scalar to the shift. The single-input values agree. The geometric gain is the integral of $(Y-T+c-X)_+$ in the two-flag law and tends to zero by integrability. This proves the claimed limit also for individual samples. Taking the supremum in the original shifts gives (1).

A tight subset of positive rank and corank in any rational presentation can be put in this form by a unimodular row operation, using the saturated span of the subset. Successive tight subsets in a chain give the corresponding iterated splitting.

## 2. Splitting the geometric price

Take unit vectors $u,\nu$ and write
$$
      x=-u/2,\qquad y=u/2,\qquad z=t\nu,\qquad \Delta=-u\cdot\nu ,
      \qquad W(t)=\tfrac12(1+|z-x|+|z-y|).
$$
The first site has the full column label, the second any name $Y(i)$ which distinguishes the two groups. For rational $\rho=a/m$ take $N$ clearing denominators and set
$$
 Q_N(M)=\sum_{\mathbf i\text{ of counts }N\rho}
     e_{\mathbf i}^x\otimes e_{Y(\mathbf i)}^y
                      \otimes(M_{i_1}\otimes\cdots\otimes M_{i_N})^z .
$$
Let $F_{M,t}$ be its geometric price per slot in the limit $N\to\infty$ through such multiples. For each diagonal matrix use the corresponding conditional law $\rho_i=a_i/m_i$. Write
$$
       F_M=\lim_{t\to\infty}(F_{M,t}-t\log m)
$$
and similarly for the blocks. Here and below $h$ denotes binary entropy.

The fixed-$t$ limit exists by superadditivity, using count restrictions on the first site. It is continuous in the rational law supported on nonzero columns. Indeed common subcounts can be kept and the other letters fixed in specified positions. For the upper estimate split by the positions and values of the deleted letters, assigning each word one pattern at the first site. Each summand is a restriction of the common tensor with simple factors inserted. Thus the modulus at total variation distance $\eta$ on $l$ letters is at most $W(t)(h(\eta)+\eta\log l)$ as in [24g §2](the-full-vector-cost-at-prescribed-counts.md#2-at-a-fixed-distance). The limit at infinity is decreasing after subtraction, by transport. It is finite since the law is a mixture of normalized basis laws. On such a basis erase the second name and keep the wire of words from $x$ to $z$ in a row basis. This gives a lower bound $|z-x|\log m$ per slot in the limit. Use a rational mixture and superadditivity.

**Theorem.** With the stated order of limits,
$$
      \boxed{\quad F_M=\tfrac12 h(\theta)
                                +\theta F_{B_1}+(1-\theta) F_{B_2}.\quad}\tag{2}
$$

To prove this, use the direct sum of the two row spaces at $z$. First keep just the terms with all second-group slots in the second row space. Projection at $z$ to exactly $(1-\theta)N$ slots in those rows does precisely this. The surviving tensor is a direct sum over the group patterns, now readable at all three sites. Hence the price per slot in the limit at fixed $t$ is
$$
       L(t)=W(t)h(\theta)+\theta F_{B_1,t}+(1-\theta) F_{B_2,t}.
$$
Since $W(t)=t+1/2+o(1)$ and $\log m=h(\theta)+\sum_i(m_i/m)\log m_i$, this gives the lower bound in (2).

The upper bound needs care because splitting by a small number of erroneous slots at a large height would incur that height in the cost. Call a second-group slot in the first rows a crossing. First split by the **number** of crossings, at most $N+1$ choices. This loses zero in the fixed-height limit.

* For at least $\eta N$ crossings, $\eta>0$ fixed, the fraction of first rows is at least $\theta+\eta$. The log row count per slot is at most $\log m-c_\eta+o(1)$ for some $c_\eta>0$ by the binomial bound. At height zero the price per slot is at most the log column count per slot. The full label can be shared from $x$ to $y$ and read for free at their midpoint, where the conditional row vector, including the projection, can be inserted. Transport to $t\nu$ now gives a bound tending to $-\infty$ after subtracting $t\log m$.
* For fewer crossings, first return the entire piece to a **fixed** height $t_0<t$ for the estimate, using the transport bound $(t-t_0)N\log m$ to reach the original height. Split there by the positions and full column names of the crossings. For $0<\eta<1/2$ this costs at most $W(t_0)(h(\eta)+\eta\log l+o(1))$ per slot. At the specified positions there are just fixed simple factors from the matrix $D$. On the rest there is the direct sum calculation for $L(t_0)$ with the indicated subcounts removed. Its upper limit per original slot is at most $L(t_0)+o_{\eta\downarrow0}(1)$ by the fixed-height continuity just proved. A zero piece can be discarded.

Thus, first taking $N$ and then $t$ to infinity, and then $\eta$ to zero, gives $F_M\le L(t_0)-t_0\log m$. Send $t_0$ to infinity to obtain (2).

## 3. Mandatory kernel columns

For the shape of [24d (4)](paying-for-the-information-at-each-end.md#2-two-descriptions-of-a-column), write the chord as $\ell u$, $\ell>0$, and the lower arc length as $s$. Thus the vertical parameter of 24d is $\ell\Delta$. Put $I=H_{\rm Sh}(\rho)$, $I_y=H_{\rm Sh}(Y)$. In the notation above the distant-site right side of that estimate is
$$
      P_M=\tfrac{s}{2}\log m-\tfrac{s-\ell\Delta}{2}I
                      -\tfrac{\ell+\ell\Delta}{2}I_y+\ell F_M .\tag{3}
$$
This uses translation to the midpoint and scaling by $\ell$. When using the estimate, the second name must determine the required reading on its own side. To extend it to rational faces, first at fixed $t$ approach along a segment from a rational relative interior point. Use the fixed-height continuity of §2 and the boundary argument of 24d §2, then take $t$ to infinity. Zero columns can be deleted. In particular $e_M\le P_M$.

Both label entropies in (3) split into $h(\theta)$ plus their weighted conditional entropies, since either name determines the group. By (2) **all** the binary terms in (3) cancel. We obtain
$$
                       P_M=\theta P_{B_1}+(1-\theta)P_{B_2}.\tag{4}
$$
One may reverse the roles of the names and the orientation of the chord.

Now take an integral matrix $B$ of size $m$ by $l$, $0<m<l$, mapping onto $\mathbf Z^m$. Take a basis $C$ of its integral kernel and form
$$
                       M=[C\mid I_l],\qquad a'=(\mathbf 1,a).
$$
Here $a$ is any rational point of the basis polytope of $B$. Give the first $l-m$ columns constant zero readings. The other columns keep all the original marked input systems. Use one second name for the entire first group, different from those on the marked columns. There is a unimodular matrix with bottom rows $B$ carrying $C$ to the first $l-m$ basis vectors. Indeed use the inverse of $[C\mid S]$ for any integral right inverse $S$ of $B$. This gives the triangular form in §1 with diagonal blocks $I_{l-m},B$. On the first block $e=0$ and $P=0$, since $F=-(\Delta/2)\log(l-m)$ for the wire from $x$ to $z$. Therefore
$$
                 \boxed{\quad e_M=(m/l)e_B,\qquad P_M=(m/l)P_B.\quad}\tag{5}
$$
Equivalently both totals before dividing by row count are unchanged. The individual unnormalized conjugates and the optimized real determinant price $C$ are unchanged as well by (1). This does not assert invariance of the unoptimized volume at arbitrary finite shifts.

This deals with the coefficient kernel by a saturated basis. It avoids any binary real determinant cost of the kind found for auxiliary equalities in [24h](the-exact-cost-of-the-auxiliary-equalities.md). It cannot improve the distant-site displacement bound by itself.

## 4. A selected subsequence

Consider the following three-site tensor for an integer alphabet size $l\ge2$ and rational $0\le p\le1$, using $N$ with $pN$ integral.
$$
     U_{l,N,p}=\sum_{\substack{S\subset [N],\,|S|=pN\\
                                      \mathbf j\in[l]^N}}
      e_{S,\mathbf j}^x\otimes e_{S,\mathbf j_S}^y\otimes e_{\mathbf j}^z .
$$
For the matrix in §3 with $p=m/l$ this is a universal source for $Q_N(M)$. In the marked slots retain the required counts at $x$. In the remaining slots replace $e_j$ at $x$ by $C^t e_j$ and project to the prescribed kernel counts. At $y$ use the chosen names for the marked letters and the common name elsewhere. These maps require no knowledge of $S$ at $z$.

Use $R=\log l$, $\alpha=(1+\Delta)/2$, $\beta=(1-\Delta)/2$. Define
$$
 \mathcal E_l(p)=
   \lim_{t\to\infty}\left(\lim_N\frac{H(U_{l,N,p})}N-tR\right)
                              +\frac{\Delta}2 R-h(p)-\alpha pR .
$$
The terms subtracted after normalization are the contributions from paying unit distance for the set and then averaging the costs of a shared letter at two or three sites according to membership. The first limit in $N$ exists by restriction to blocks at $x$ and superadditivity. The outer limit exists by transport and the lower estimate below.

**Theorem.** The function $\mathcal E_l$ is concave on the rationals, vanishes at both endpoints, and satisfies
$$
  0\le\mathcal E_l(p)\le
      \beta pR-
         \left(\sqrt{\beta pR}-\sqrt{\alpha h(p)}\right)_+^2 .\tag{6}
$$
In particular at fixed $0<p<1$ the excess is $O(\sqrt{\log l})$. On the other hand for $u\perp\nu$ there is a constant $C_0$ such that simultaneously for every $l\ge2$, $0<p\le1$,
$$
     \boxed{\quad \frac{\mathcal E_l(p)}p\ \ge\
         0.02\min\left\{\frac{\log l}{1.56},
                               \frac{\log(1/p)}{0.56}\right\}-C_0 .\quad}\tag{7}
$$
For $|\Delta|\le1/5$ one can use $0.011$ instead of $0.02$, with a constant allowed to depend on the directions. Thus if $p$ is bounded above by **any** fixed negative power of $l$, the extra cost per selected letter has order $\log l$ in this range of directions.

For concavity write $p=\gamma p_1+(1-\gamma)p_2$ with rational parameters. Give $x,y$ an independent shared label specifying a set $T$ of size $\gamma N$ with $|S\cap T|=\gamma p_1 N$. For each $S$ there are
$$
                  A_N=\binom{pN}{\gamma p_1 N}
                         \binom{(1-p)N}{\gamma(1-p_1)N}
$$
such choices, enumerated identically at the two sites. Each fixed $T$ gives the product on two blocks with parameters $p_1,p_2$. By the [shared sector inequality, 22o (4)](duality-on-one-factor-suffices-for-interchange.md#4-entropy-at-the-two-widths), their sum with $T$ known at $x,y$ has price at least the common product price plus $\log\binom N{\gamma N}$. The input price was $H(U_{l,N,p})+\log A_N$. Now
$$
       \lim_N N^{-1}\log\left(\binom N{\gamma N}/A_N\right)
             = h(p)-\gamma h(p_1)-(1-\gamma)h(p_2)
$$
by counting pairs of sets in either order. This proves concavity after subtraction. At $p=0,1$ use the ordinary wire or the three-site shared label, giving the endpoint values and hence nonnegativity.

For the upper estimate first price the third site at $x+r\nu$, $r\ge0$. Transport from there to $t\nu$ costs at most $(t-r-\Delta/2+o(1))R$ per slot as $t\to\infty$. Supply $S$ at all sites, followed by the corresponding product of wires and shared letters, then erase $S$ at the third site. Their width is
$$
              W_r=\tfrac12\left(1+r+\sqrt{r^2+2\Delta r+1}\right).
$$
Writing $v=pR$, $H_0=h(p)$, this gives
$$
  \mathcal E_l(p)\le
       (W_r-1)H_0+(W_r-r-\alpha)v
      =\tfrac12(H_0-v)(r+\Delta)
         +\tfrac12(H_0+v)\sqrt{(r+\Delta)^2+1-\Delta^2}
         -\alpha H_0 .
$$
At $r=0$ this is $\beta v$. For $\beta v>\alpha H_0$ and positive $v,H_0$ take
$r+\Delta=\sqrt{1-\Delta^2}(v-H_0)/(2\sqrt{vH_0})$, giving (6). The formula also holds at $\Delta=\pm1$ by substitution or continuity.

## 5. Lower bound from a quotient

Use **any** rank $m$ matrix $B$ of $l$ columns over $\overline{\mathbf Q}$ with $0<m<l$, and $p_0=m/l$. Here the columns need no count restriction. We claim, using [24l (1)](binomial-degrees-and-short-lists-of-vectors.md#1-statement),
$$
               \frac{\mathcal E_l(p_0)}{p_0}
           \ \ge\ E(B)-\beta\left(\frac{h(p_0)}{p_0}-\log(1/p_0)\right)
           \ \ge\ E(B)-\beta .\tag{8}
$$

Choose a basis $C$ of the kernel. Use the same change at $x$ on the unselected letters as in §4, with no count restrictions, leaving the selected letters at both sites. At $z$ change basis by a matrix with last $m$ rows $B$ carrying $C$ to the first $l-m$ coordinates. Project to row words with exactly $p_0 N$ letters in the last $m$ coordinates. The unselected slots can only use the first coordinates. Thus this projection requires **every** selected slot to use the quotient, though $S$ was never supplied to that site.

The result is a direct sum over $S$ with the pattern now readable at all sites. For fixed $S$ its factors are $Q(B)$ of 24l in the selected slots and the wire of size $l-m$ from $x$ to $z$ elsewhere. Consequently the limit after subtracting $tR$ in §4 is at least
$$
          \tfrac12 h(p_0)+p_0 F(B)
                               -(1-p_0)\tfrac{\Delta}2\log(l-m).
$$
Use $R=h(p_0)+p_0\log m+(1-p_0)\log(l-m)$ to get the first inequality of (8). The second follows from $-(1-p_0)\log(1-p_0)\le p_0$.

For $u\perp\nu$ fix just one matrix $B_*$ of [24l (2)](binomial-degrees-and-short-lists-of-vectors.md#1-statement), with $m_*\ge2$, $m_*<l_*\le m_*^{1.56}$ and $E(B_*)>0.02\log m_*$. We may arrange $l_*>m_*$ since a square basis has zero excess. For general $l,p$ take
$$
       k=\left\lfloor\min\left\{
                 \frac{\log l}{\log l_*},
                 \frac{\log(1/(2p))}{\log(l_*/m_*)}\right\}\right\rfloor .
$$
For $k\ge1$ put $l'=l_*^k$, $b=\lfloor l/l'\rfloor$ and use
$$
        B=\big[B_*^{\otimes k}\otimes I_b\ \mid\ 0\big]
$$
padded to $l$ columns. The excess of 24l is additive on products. The identity factor has zero excess, and padding costs $\log(l/(b l'))\le\log 2$. The new row fraction is
$$
                p_0=(m_*/l_*)^k b l'/l\ge p.
$$
Apply (8), concavity and $\mathcal E_l(0)=0$ to get
$$
                 \mathcal E_l(p)/p\ge k E(B_*)-\log2-\beta.
$$
Since $\log l_*\le1.56\log m_*$ and $\log(l_*/m_*)\le0.56\log m_*$ this proves (7) for $k\ge1$. If $k<1$ the minimum in (7) is bounded in terms of the fixed matrix, so enlarge the constant and use nonnegativity. The other indicated directions use the corresponding fixed matrix of 24l.

**Scope.** These are paper results. The exact splitting is on a tight face of the original determinant problem. The lower bound (7) concerns the price of an auxiliary tensor and gives no positive lower bound on the arithmetic excess $e_B$.
