# IR48 — Removing the boundary with one extra projective coordinate

The goal is to **deduce logarithmic Vojta from inequalities with empty boundary**. In the rational case the lifted point is still rational. This feature lets us use the result before passing to point fields of bounded degree. In the unbounded-degree case the auxiliary extension has degree at most eight and increases the logarithmic root discriminant by an absolute constant. In particular a factor depending on the field degree in the compact estimate will never multiply the truncated count.

We first prove the arithmetic construction, then give the comparison of canonical lines. All the lifting results and height comparisons before the last corollary are unconditional. They include avoidance of any prescribed proper closed exceptional locus upstairs.

## 1. A rational approximation lemma with one charge per prime

Let $n_p\ge0$ be finitely supported integers, $k_\infty\ge0$, and set

$$
H=k_\infty+\sum_p n_p\log p,\qquad
  R=\sum_{n_p>0}\log p,\qquad s=\#\{p:n_p>0\}.
$$

Fix $m\ge2$ integral. Put $\ell_p=\lceil n_p/m\rceil$, $M_p=p^{\ell_p}$, $M=\prod_p M_p$. Thus

$$
\log M\le H,\qquad \log M\le R+(H-k_\infty)/m.       \tag{1}
$$

On a projective line with homogeneous coordinates $[a:b]$, let $Z_d$ be the reduced divisor

$$
ab(a^2-db^2)=0 .
$$

**Theorem IR48.1.** There is a nonsquare positive integer $1<d\le 2^{4m+24}$, depending only on the finite data and $H,m$, with the following property. For any at most $E$ forbidden projective points there is a rational point $\lambda=[a:b]$ off them and off $Z_d$, in primitive integer coordinates, such that

$$
\begin{split}
      M&\mid ab(a^2-db^2),\\
      |a/b|&\le (1+d)^{-1}\exp(-k_\infty/m),\\
      2h(\lambda)&\le R+3H/m+
                  O\big(m+\log^2(2+s)+\log(E+2)\big).
 \end{split}                                                     \tag{2}
$$

The constants are absolute. Explicit bounds before simplification are given below. In particular, if the model may vary and $m$ is chosen of order $\sqrt{1+H}$, the arithmetic lifting loss in (2) is $O(\sqrt{1+H}+\log(E+2))$. In the geometric application we instead fix $m$ before selecting any exceptional sets.

### A finite choice of quadratics

Let $\mathcal P$ be the primes with $\log M_p>H/m$, and let $\mathcal L$ be the other primes dividing $M$. There are at most $m$ primes in $\mathcal P$. Choose $d$ coprime to them and a square in every $\mathbf Q_p$ for $p\in\mathcal P$.

For the size bound take $x=2^{2m+12}$. There are more than $4\cdot2^m+m+1$ primes up to $x$. Indeed $\binom{x}{x/2}\ge 2^x/(x+1)$, and each prime power in this binomial coefficient is at most $x$, by the floor formula for factorial valuations. Thus $\pi(x)\ge(x\log 2-\log(x+1))/\log x$, which suffices for $m\ge2$. Remove $2$ and the primes of $\mathcal P$. Two remaining primes have the same residue modulo $8$ and the same Legendre symbols at all the odd primes in $\mathcal P$. Their product works, by the unit square criterion at $2$ and Hensel's lemma at odd primes. Fix roots $r_p^2\equiv d\bmod M_p$ at these places.

### A binary lattice of controlled minima

Impose

$$
a\equiv r_p b\pmod {M_p}\quad(p\in\mathcal P).
$$

At each $p\in\mathcal L$ choose independently between $a\equiv0$ and $b\equiv0\bmod M_p$, with the same modulus in both cases. Every resulting lattice $\Lambda$ in $\mathbf Z^2$ has determinant $M$, by the Chinese remainder theorem. Write $\mu_1,\mu_2$ for its successive minima in the maximum norm, and put

$$
Q=\max(\{1\}\cup\{M_p:p\in\mathcal L\}),\qquad C=2\sqrt{1+d}.
$$

For some choice we have

$$
\mu_1\ge\frac{\sqrt M}{C\sqrt Q},\qquad
          \mu_2\le C\sqrt{QM}.                                    \tag{3}
$$

Suppose the first inequality failed for every choice. Call a nonzero vector below the first threshold short. In one lattice, two short vectors are proportional by the determinant bound. Between choices differing at a single $p\in\mathcal L$, both short vectors lie in a common lattice of determinant $M/M_p$. Their determinant has absolute value less than $2M/(C^2 Q)<M/M_p$. Thus they are again proportional. Connectivity forces the same primitive integer direction $v=(u,w)$ for every choice.

Write $M_{\mathcal P}=\prod_{p\in\mathcal P}M_p$ and $M_{\mathcal L}=M/M_{\mathcal P}$. Let $t$ be the smallest positive multiplier putting $tv$ in the lattice for $\mathcal P$ alone. Then $t\mid M_{\mathcal P}$, and $t^2(u^2-dw^2)$ is a nonzero multiple of $M_{\mathcal P}$. Hence

$$
\|tv\|_\infty\ge\sqrt{M_{\mathcal P}/(1+d)}.
$$

At each $p\in\mathcal L$ impose the divisibility on a coordinate of $v$ prime to $p$. This forces a multiple of $tM_{\mathcal L}$, too large to be short. The contradiction proves the first inequality of (3). The second follows from Minkowski's second theorem on the square. For an algorithm, start at any choice and if the first minimum is too small walk one prime at a time toward this forced assignment for its primitive direction. As long as (3) fails the direction persists. At most $\#\mathcal L+1$ lattice reductions suffice.

Take a basis $v_1,v_2$ of lengths at most $\mu_2$. Indeed a shortest vector is primitive in the lattice. In a basis extending it, write a shortest independent vector as $r v_2+s'v_1$ with $r\ge1$. If $r=1$ take this vector as complement. Otherwise reduce $s'$ modulo $r$ by changing the complement. The resulting complement has length at most $\mu_2/r+\mu_1/2\le\mu_2$.

### Primitivity, archimedean contact and exceptional points

We need an interval long enough to avoid one residue at each of $s$ distinct primes and $E+5$ additional integers. One may take

$$
\begin{split}
  L_1&=(E+7)2^s+2\cdot4^s,\\
  q&=\text{least odd integer at least }8(1+\log(s+1)),\\
  L_2&=4(s+1)\big(E+7+(s+1)^{q+1}\big),\qquad
  L=\min(L_1,L_2).
 \end{split}
$$

For $L_1$, inclusion-exclusion leaves at least $L_1/2^s-2^s$ before the additional exclusions. For $L_2$ truncate inclusion-exclusion after the odd level $q$ to get a lower bound. If $S=\sum 1/p\le\log(s+1)$, the absolute tail of the main fraction is at most $\sum_{j>q} S^j/j!\le2(eS/(q+1))^{q+1}<1/(2(s+1))$. The complete product is at least $1/(s+1)$ since the $i$-th prime in the list in increasing order is at least $i+1$. The rounding error is at most $\sum_{j=0}^q\binom{s}{j}\le(s+1)^{q+1}$. These bounds also cover an empty list. Thus the required avoidance is possible and $\log L=O(\log(E+2)+\log^2(s+2))$.

Round $(0,B_0)$ in the chosen lattice basis to a vector $v_0$ within $\mu_2$, with

$$
B_0=4(1+d)(L+1)\mu_2 e^{k_\infty/m}.
$$

Consider $v_0+i v_1+j v_2$ for $1\le i,j\le L$. At each $p\mid M$ the image of the lattice modulo $p$ has dimension one by its primitive local equation and the Chinese remainder theorem. Nonprimitivity is a single affine line modulo $p$ in $(i,j)$. Choose $i$ avoiding all such lines independent of $j$, also excluding the single integer that would make the $v_1$ coefficient zero. Then choose $j$ avoiding the remaining residues and the forbidden projective directions including $Z_d$. For this fixed $i$ the directions for distinct $j$ are different.

The resulting vector lies within $(2L+1)\mu_2$ of $(0,B_0)$. Its ratio has the prescribed archimedean bound. Removing any common factor preserves the congruence at every $p\mid M$. Finally

$$
2h(\lambda)\le\log M+\log Q+2 k_\infty/m+
              2\log\big(6(1+d)(L+1)C\big).                        \tag{4}
$$

Use (1), $\log Q\le H/m$ and the bounds on $d,L$ to obtain (2). The coefficient of $R$ is exactly one.

## 2. Arbitrary point fields with a uniform auxiliary extension

We give a second construction for the all-degree estimate. Write $D_F=[F:\mathbf Q]$ and $\delta_F=\log|\operatorname{disc} F|/D_F$. At each finite prime $v$ prescribe an integral order $n_v\ge0$, finitely supported, and at each embedding $\sigma$ a contact $k_\sigma\ge0$, invariant under complex conjugation. Set

$$
H=\frac{\sum_v n_v\log Nv+\sum_\sigma k_\sigma}{D_F},\qquad
 R=\frac{\sum_{n_v>0}\log Nv}{D_F}.
$$

In an extension $L/F$ pull these data back by multiplication by the ramification index at finite primes, and by restriction of embeddings at infinity. Denote the resulting contacts by $n_w,k_\tau$.

**Theorem IR48.2.** There is an extension $L/F$ of degree eight with

$$
\delta_L\le\delta_F+C_*,\quad
                     C_*=\log 8+\log 2+3\log 233 .
$$

For $m\ge2$ and any at most $E$ forbidden geometric points of the line there is a $\lambda\in L^\times$ avoiding them, of height

$$
2h(\lambda)\le R+H/m+\delta_L+2\log J,
                       \qquad J=E+1.                               \tag{5}
$$

Its loss of contact with the two coordinate points satisfies

$$
\frac1{D_L}\left(
   \sum_w(n_w-m|\operatorname{ord}_w\lambda|)_+\log Nw+
   \sum_\tau(k_\tau-m|\log|\tau\lambda||)_+
                       \right)\le 2m(\delta_L+\log J).              \tag{6}
$$

Here $t_+=\max(t,0)$. Notice in particular the absence of an $R$-term in (6). A field-degree multiplier on the discriminant will therefore leave the coefficient of the count unchanged.

**Proof. A field in which every place can be divided into two equal parts.** We need an elementary abelian extension of degree eight with all decomposition groups proper. Here is a construction with bounded relative root discriminant, including at the dyadic places.

Use the primes $17,41,73,89,97,113,137,193,233$, all congruent to $1\bmod8$. If at least three are independent as square classes in $F$, adjoin their square roots. The dyadic places split completely. At each odd finite place the local square-class dimension is two, so the local degree is at most four. The extension is unramified outside the selected odd primes.

Otherwise $F$ contains an elementary abelian extension of $\mathbf Q$ of degree at least $2^7$ split completely at $2$. Indeed the kernel of restriction of the nine independent rational classes has dimension at least seven. The square roots of products for a basis of that kernel lie in $F$. Put $D=D_F$, and let $S$ be the dyadic places of $F$, of cardinality $t$, with local degrees $d_v$. We have $D\ge128$, $\sum d_v=D$ and $d_v\le D/128$. The dimension of the $S$-units modulo squares is $r_1+r_2+t\ge D/2+t$ by the unit theorem. They inject modulo squares into the field square classes, since a square root of an $S$-unit in $F$ is an $S$-unit. At $v\in S$ the local square-class dimension is $d_v+2$. Indeed a sufficiently deep principal unit group has squaring index $2^{d_v}$ by the local logarithm. Passing to the full group of units adds a factor two to the index from the kernel $\{1,-1\}$ of squaring, and valuations add another factor two.

Partition $S$ into three groups, each of total weight at most
$(D+2t)/3+D/128+2$ for the weights $d_v+2$, by successively assigning each place to a group of least current weight. The kernel of localization of the global $S$-unit classes at any one group has dimension at least

$$
D/2+t-(D+2t)/3-D/128-2>2 .
$$

Choose three independent classes successively, one from each kernel, and adjoin their square roots. This time every dyadic local degree is at most four, and all odd primes are unramified with cyclic decomposition group of order at most two.

In both cases the local bound $d_{w/v}\le e-1+\operatorname{ord}_w e$, $e\mid8$, and transitivity give the asserted bound on $\delta_L$. The degree and discriminant bounds are independent of the chosen unit representatives. At each finite prime the places upstairs are equally numerous in two groups of equal local degrees, since the Galois group has order eight and the decomposition groups have orders dividing four. At infinity split the embeddings over each embedding into two equal groups compatibly with complex conjugation. This is possible even over a real place with complex extensions, where one divides four conjugate pairs into two equal groups.

**Choice of two small elements.** Assign the two equal groups to indices $0,1$ respectively. Define

$$
I_i=\prod_{w\text{ assigned to }i}\mathfrak p_w^{\lceil n_w/m\rceil},
 \quad b_i=\frac{\log N I_i}{D_L},\qquad
 s_{\tau i}=\begin{cases}k_\tau/m&\tau\text{ assigned to }i,\\0&\text{otherwise}.\end{cases}
$$

Let $s_i=D_L^{-1}\sum_\tau s_{\tau i}$. Then $s_0=s_1$ and $b_0=b_1$. This equality includes primes above $2$. The total rounding error is at most the reduced count upstairs, which cannot exceed $R$. Hence

$$
2(b_i+s_i)\le R+H/m .                           \tag{7}
$$

Use the common constant $C=b_i+s_i+\delta_L/2$. Minkowski's convex body theorem supplies $0\ne a_i\in I_i$ with $\log|\tau a_i|\le C-s_{\tau i}$. The product of intervals and disks has volume divided by $2^{D_L}$ times the lattice covolume equal to $(\pi/2)^{r_2(L)}$. One may take a limit from larger boxes. For each $i$ the norm lower bound for $a_i$ and the upper bounds just obtained give

$$
\frac{\log N((a_i) I_i^{-1})}{D_L}\le\delta_L/2,\qquad
 \frac1{D_L}\sum_\tau (C-s_{\tau i}-\log|\tau a_i|)\le\delta_L/2 .
$$

In fact the two nonnegative quantities sum to $\delta_L/2$.

Take $\lambda=l a_0/a_1$ with $1\le l\le J$ integral chosen to avoid the forbidden set. The choices are distinct. Integrality and the common archimedean bound give $h(\lambda)\le C+\log J$. At $w$ assigned to $0$, the loss divided by $m$ in (6) is bounded by the order of the unassigned entry $a_1$. In the other group it is bounded by the order of $l a_0$. The total normalized finite loss is at most $m(\delta_L+\log J)$ by the excess ideal bounds. At each embedding the reverse triangle inequality bounds the loss divided by $m$ by the sum of the two archimedean deficits plus $\log l$, since $|s_{\tau 0}-s_{\tau 1}|=k_\tau/m$. This proves (5)–(6).

## 3. A modification over the whole projective line

Take a smooth projective integral $X$ over a number field $k$ and a reduced normal crossings divisor $D$. Put $T=X\times\mathbf P^1$. For (2) use $k=\mathbf Q$ and $Z=Z_d$. For (5) take $Z=[0]+[\infty]$. On $T$ use the sum of the two ideals

$$
\mathcal I=\mathcal O_T(-D)+\mathcal O_T(-m Z).
$$

Here and below divisors on the factors are pulled back. Choose a smooth projective principalization $\pi:Y\to T$, isomorphic off the center, with $\mathcal I\mathcal O_Y=\mathcal O_Y(-B)$. This can be obtained by resolution of the blowup in characteristic zero. In the rational case there are only finitely many such models for each fixed $m$.

Write $J_\pi=K_Y-\pi^*K_T$ for the effective divisor of the Jacobian. The crucial geometric inequality is

$$
J_\pi\ \ge\ B .                     \tag{8}
$$

Indeed at a prime divisor on $Y$ with orders $k',l'>0$ on $D,Z$, the Jacobian has order at least $k'+l'-1$. To see this, pull back a local volume form divided by the product of the boundary parameters. Each logarithmic differential becomes an ordinary differential plus an integer times the logarithmic differential of the same uniformizer. At most one copy can occur in their exterior product. This argument works after étale localization for normal crossings. Thus $k'+l'-1\ge\min(k',ml')$, which is the coefficient of $B$. Elsewhere $B$ has zero coefficient.

Here are metric details that make the use of (8) precise. Use nonnegative local heights for $D$ and $Z$, given by effective models outside a finite set and bounded adjustments at that set and at infinity. One may choose nonnegative integral orders for $D$ at all finite places by taking an effective model of the ideal, or by rounding up at the finitely many remaining places with a bounded normalized error. In taking extensions pull the orders back with multiplicity. For $Z_d$ use the polynomial $ab(a^2-db^2)$ divided in norm by $\max(|a|,|b|)^4$, with an extra divisor $1+d$ in the norm at infinity. For the two coordinate points use the product $ab$ similarly, of degree two. Its local height is exactly the absolute value of the logarithm of the ratio. Outside a fixed finite set the height for $B$ is the local minimum of the two heights for $D,mZ$, by the defining sum of ideals. The same minimum gives a continuous metric on the principalized line at other places, up to bounded changes from the chosen adjustments. Locally the two pulled-back defining functions divided by the generator have no common zero. This also proves the bounded comparison with any fixed model metric.

Let $P$ be off $D$. Write $H$ for the total normalized nonnegative contact height of $D$, including infinity, and $R$ for the reduced finite count used above. Thus

$$
H=h_D(P)+O(1),\qquad R=N_D^{(1)}(P,S)+O_S(1).
$$

All such bounded errors are uniform in the point fields. At finite places this follows by bounding a change of integral model by a fixed vertical denominator on a common model, at infinity by compactness, and for the reduced count by the total normalized size of the fixed omitted primes. We explain application to more general Weil functions in §4.

For any $\lambda\notin Z$ let $Q'$ be the unique lift of $(P,\lambda)$. By (8) and the canonical line of $\mathbf P^1$,

$$
h_{K_X+D}(P)\le
 h_{K_Y}(Q')+2h(\lambda)+H-h_B(Q')+O(1).                         \tag{9}
$$

This sign is important. The contribution from $B$ decreases the amount that has to be paid downstairs. More intrinsically, the inclusion from (8) on the lift is

$$
\pi^*K_X\otimes\mathcal O_Y(B)
                   \longrightarrow K_Y\otimes\pi^*\mathcal O_{\mathbf P^1}(2).
$$

At rational points with the chosen congruences, $B$ absorbs all the contact of $D$ up to fixed metric errors. For arbitrary degrees (6) bounds the total missing contact. These are inequalities on the actual Jacobian with its fixed integral model.

Any prescribed proper closed subset of $Y$ can be avoided. Its image in $T$ is proper by dimension and properness. Over an affine open of $X$, one nonzero homogeneous polynomial in the two coordinates with regular coefficients vanishes on the image there. Remove a proper closed subset downstairs so one coefficient stays nonzero. Its degree gives a uniform $E$ for the fiber. In the rational case do this simultaneously for the finitely many $d$'s. The exceptional set is chosen **before** the lift, even in (5) where $L$ may vary.

For the rational construction (2) we now have, for every fixed $m$,

$$
h_{K_X+D}(P)-R
   \le h_{K_Y}(Q')+3H/m+
                 O\big(\log^2(2+H)\big)+O_m(1).                   \tag{10}
$$

Indeed $s\le H/\log2$, the finite congruences give $m\,\operatorname{ord}_p Z_d(\lambda)\ge n_p$, and the archimedean ratio in (2) gives the required real contact. For the general construction, (5)–(6) give

$$
h_{K_X+D}(P)-R
    \le h_{K_Y}(Q')+H/m+(2m+1)\delta_F+O_m(1),
         \qquad [L:F]=8,\quad\delta_L\le\delta_F+C_* .             \tag{11}
$$

The constants here can depend on the fixed model and exceptional equations. The term in $\delta_F$ in (11) is appropriate for the **all-degree** problem. We will not apply it to the sharp bounded-degree discriminant coefficient. That is the purpose of the rational construction and a separate degree descent.

## 4. Consequence for Vojta

Write $h_A$ for a big height on $X$. Off a proper closed subset it is bounded below and dominates a fixed positive multiple of an ample height up to an additive constant. This follows by writing a multiple of $A$ as ample plus effective. We have $H\le C(1+h_A)$ there, after an additive normalization. The big divisor $\pi^*(A+\mathcal O_{\mathbf P^1}(1))$ has height $h_A(P)+h(\lambda)+O(1)$. Equations (2) and (5) bound this height by $C'(1+h_A(P)+\delta_F)+O_m(1)$, with $C'$ independent of any exceptional equation. One may replace the big auxiliary height by an ample height at the cost of a fixed factor off a further proper subset.

**Corollary IR48.3.** Suppose for every smooth projective model $Y$ above the following estimate with empty boundary is available for any $\eta>0$, off a proper closed subset:

$$
h_{K_Y}(Q')\le \eta h_{A_Y}(Q')+\text{field error},
$$

where $A_Y$ is big. Then the following implications hold.

* For $X/\mathbf Q$, if the estimates on $Y(\mathbf Q)$ have bounded error, then $h_{K_X+D}(P)\le N_D^{(1)}(P,S)+\varepsilon h_A(P)+O(1)$ on rational points off a proper closed subset.
* If the estimates on all algebraic points have error $O((1+\delta_L)\log^b(2D_L))$, then the corresponding logarithmic inequality on $X$ has error $O((1+\delta_F)\log^b(2D_F))$. In this implication the exponent $b\ge0$ for the selected compact estimate suffices.

In both assertions, if $X$ is birational over the ground field to projective space, so is every $Y$ used here. The dimension increases by just one. To prove the assertions take $m$ sufficiently large in terms of $C,\varepsilon$, then take $\eta$ sufficiently small. Apply (10) or (11), absorbing $\log^2(2+H)\le o(H)+O(1)$ in the first case and using $D_L=8D_F$ in the second. The constants depending on the exceptional equations enter only the additive error.

The ordinary Weil height formulations allow arbitrary fixed local Weil functions and finite omitted sets. Over a fixed smooth proper pair, any two such choices differ locally by bounded constants with summable normalized bounds, uniformly in the field of the point. In the chart description of the statement release this is seen by a finite common bounded cover. On overlaps the equations differ by units, bounded together with their inverses after refinement. Properness supplies such a cover, for example by taking the closure of the coordinate graphs in a product of projective spaces and using that at least one of the affine charts contains each point. At all but finitely many primes integral charts and integral units suffice. The truncated expression changes by at most the same local errors since taking a minimum with a fixed number is $1$-Lipschitz. Changing $S$ has bounded cost, so the exceptional locus can be fixed independently of those choices. This argument is qualitative. A tower for the exceptional equations and a bound for the moduli in the explicit part of the release must be verified separately.

The inequalities (10)–(11) remove the marked contribution in [IR47](49-logarithmic-lines.md) by an actual geometric modification and a choice of one auxiliary point. They leave the field and the compact canonical degree visible. A compact upper bound has **not** been assumed in deriving (1)–(11).

[Checkpoint and exact tests](../../checkpoints/CP-IR48-one-coordinate.md)
