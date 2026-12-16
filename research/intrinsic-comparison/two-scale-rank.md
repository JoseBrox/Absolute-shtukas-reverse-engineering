# CP119-Q. The rational share of the loss for two weights in ratio two

Main/D · F0.7a / F0.7b · [Checkpoint](../../checkpoints/CP-119-rational-and-primary-ranks.md) · [Primary comparison](primary-phases.md) · [Consequences](persistent-loss.md)

Consider $n_1,n_2$ planes with respective weights $2s,s$, where $s=(4n_1+n_2)^{-1/2}$ and $4n_1s^2\to v\in(0,1)$ as the lengths grow. Use the same two axes and diagonal and the same **positive** threshold $a$ on all three arms. Use [CP119-H](primary-phases.md) notation for length readings. Write $R_0$ for the normalized rational kernel, $R_{p,h}$ for the normalized kernel length divided by depth, $F$ for the standard normal upper tail and $x_+=\max(x,0)$.

## 1. Exact limiting answer

For $x,y>0$ define $C_a$ to be zero outside the square $[0,3a]^2$, and inside set
$$
 C_a(x,y)=1-\frac{3}{8xy}\left[(x+y-a)_+^2-
               (|x-y|-a)_+^2-(x+y-5a)_+^2\right].
$$
Use independent $X,Y$ of densities $f_v,f_{1-v}$, respectively, where
$$
              f_v(x)=\sqrt{2/\pi}\, x^2 v^{-3/2}\exp(-x^2/(2v))
                         \quad(x>0).
$$
Then, for every fixed positive integer $h$,
$$
 \begin{split}
 \lim R_0=\lim R_{p,h}\quad(p\ne2)
          &=3F(a)-1+\mathbf E C_a(X,Y),\\
 \lim R_{2,h}&=F(3a).                                             \tag{1}
 \end{split}
$$
In particular at $v=1/2$, $a=F^{-1}(1/3)$ the rational kernel accounts for **between 63% and 64%** of the binary kernel. The normalized rational loss is between $0.0624$ and $0.0625$, the binary loss between $0.0981$ and $0.0983$. The [certificate](../../computations/CP-119/check.py) encloses the integrals. These are limits on the specified two-scale packets. The harmonic weight distribution is different.

## 2. Bivariate interpolation on the rational summands

In [CP114-H §1](pascal-boxes.md) a pair of chains has degrees $d,e$ (the group lengths less twice the starting levels). The chain words have scores $(2d+e-4i-2j)s$. Put
$$
               m=\max\{0,\lfloor(2d+e-a/s)/2\rfloor+1\}.
$$
The cokernel dimension on this box is the dimension $H(d,e,m)$ of bihomogeneous forms of bidegree $(d,e)$ on $\mathbf P^1_x\times\mathbf P^1_y$ vanishing to **weighted order** at least $m$ at $(0,0),(1,1),(\infty,\infty)$. Here the local coordinate in $x$ has weight two, that in $y$ weight one. Weighted order is the least $2i+j$ occurring in the local expansion. At infinity take reciprocal coordinates and the corresponding local trivialization. Weighted orders add under products by the leading homogeneous term in the weighted polynomial ring.

Indeed the two coordinate marks delete from a functional its coefficients at $2i+j<m$ and at $2(d-i)+(e-j)<m$. The transpose of the remaining Pascal matrix tests the coefficients of $(x-1)^i(y-1)^j$ for $2i+j<m$, by binomial expansion. This proves the identification over any field, without derivatives divided by nonunits. These particular cuts are low. If the third input on a box is empty the equations just impose nothing. The rational splitting of CP114-H gives equality on the entire tensor. In positive characteristic the triangular argument there gives an **upper bound** on the total cokernel by this sum, which is the direction needed below.

## 3. Computing the area in every characteristic other than two

Here is a direct proof. A curve of bidegree $(r,t)$ used below is a fiber or a graph, so restriction of a form to it has ordinary degree $dt+er$. Use three kinds of curves, indexed by $i\in\{0,1,\infty\}$.

* $A_i$ is $x=i$. It has weighted order two there. Restriction requires ordinary order at least $m$.
* $B_i$ is $y=i$. It has weighted order one there. Restriction requires ordinary order at least $\lceil m/2\rceil$.
* $Q_i$ is the graph of the quadratic map carrying the three points to themselves and ramified at the other two. For $i=1$ it is $x=y^2$. Apply a simultaneous fractional linear permutation for the others. Its bidegree is $(1,2)$, its weighted orders are one at $i$ and two at the others, and restriction requires ordinary orders at least $\lceil m/2\rceil,m,m$ respectively.

For the last assertion the derivative at $1$ is two, hence nonzero, while the other two local substitutions start in degree two. Local changes in each coordinate by a unit times the parameter preserve weighted order. These graphs are distinct and irreducible. The argument fails at two, where all three graphs coincide. No classification of curves on a blown-up surface is needed.

Set
$$
  \alpha=m-e,\qquad \beta=m/2-d,\qquad \gamma=5m/2-2d-e,\qquad
  g=3d+e-3m,\qquad l=4d+3e-6m .
$$
If any of $\alpha,\beta,\gamma$ is positive, the corresponding triple of curves is forced as a factor, since the total required order exceeds the degree of the restriction. Vanishing identically on a fiber or graph implies divisibility by its equation. After division by the product of that triple the changes, written as amounts subtracted from $(d,e,m)$, are respectively
$$
                      (3,0,2),\quad (0,3,1),\quad (3,6,5).        \tag{2}
$$
Each division gives equality of the spaces up to multiplication. If a degree becomes negative there was no section.

If $g<0$ or $l<0$ there is no nonzero form. Indeed $g=-\beta-\gamma$ and $l=-\alpha-2\gamma$. For the first use the forced $B$ or $Q$ triple. Dividing by either leaves $g$ unchanged, so descent continues to impossibility. For the second use $A$ or $Q$, preserving $l$. A nonpositive residual $m$ cannot have the relevant invariant negative with nonnegative degrees.

Assume $g,l\ge0$. If all three deficits are nonpositive call the data reduced. Otherwise only one can be positive. Remove its triple in (2) respectively $\lfloor\alpha/2\rfloor,\lfloor2\beta\rfloor,\lfloor2\gamma\rfloor$ times. At each required division the deficit is still positive. To check the endpoints before flooring, the other deficits become respectively
$$
 (\beta+\alpha,\gamma+\alpha/2),\qquad
 (\alpha+4\beta,\gamma+\beta),\qquad
 (\alpha+2\gamma,\beta+\gamma).
$$
They are nonpositive by $g,l\ge0$, using also $\beta+\alpha\le-e/4$ from $l\ge0$ and $\alpha+4\beta\le-d$ from $g\ge0$. The residual $m$ is nonnegative. For the third case use $d\ge m/2+\gamma,\ e\ge m+2\gamma$, hence $10\gamma\le m$. The residual degrees are nonnegative by the reduced inequalities. Flooring leaves at most a bounded discrepancy. It suffices to compute $H$ to error $O(1+d+e+m)$, so a bounded discrepancy in any degree or order is harmless by counting added coefficients or jet equations.

### Reduced data

For $d\ge m/2,\ e\ge m,\ 2d+e\ge5m/2$, we claim
$$
                    H(d,e,m)=de-\tfrac34 m^2+O(1+d+e+m).        \tag{3}
$$
The lower bound just counts the three sets of equations, each of size $m^2/4+O(m+1)$. For the upper bound write the reduced vector as a nonnegative real combination of
$$
         (1,0,0),\quad(0,1,0),\quad G=(1,3,2),\quad L=(3,4,4).
$$
Indeed at $m=1$ the lower boundary joins $(1/2,3/2)$ and $(3/4,1)$ with the two coordinate rays. After taking integer parts the remainder is bounded and reduced. Peel off the integer summands in any order. For an axis summand use a generic fiber off the three points, losing at most $e+1$ or $d+1$ dimensions. For $G$ use the product $Q_i B_i$ and for $L$ use $Q_i^2 A_i$. These products have exactly the stated degrees and equal weighted orders at all three points.

At each component bound the dimension lost on division by the dimension of possible restrictions. If the required ordinary zeros have total order $q$, this is at most $(dt+er-q+1)_+$ on a curve of bidegree $(r,t)$. During a single product the individual conditions differ from their starting values by bounded amounts. For $Q_i,B_i,A_i$ the respective bounds at reduced data are therefore
$$
             2d+e-5m/2+O(1),\qquad d-m/2+O(1),\qquad e-m+O(1).
$$
All leading terms are nonnegative. This argument also treats the second copy of $Q_i$ after the first division. On completing a product the three conditions again coincide. The sum of the leading terms is $g$ for $G$ and $l$ for $L$, precisely the directional derivatives of $de-3m^2/4$. Thus at each step the dimension loss is at most the decrease of that quadratic plus $O(1)$. Summing to bounded data proves (3).

Putting back the forced factors replaces the quadratic in (3) by
$$
                de-\tfrac34 m^2+\tfrac34\alpha_+^2+
                                 3\beta_+^2+3\gamma_+^2          \tag{4}
$$
when $g,l\ge0$. This follows by substitution of the unfloored amounts in (2). All errors are uniform in the field of characteristic different from two.

## 4. Passing to Gaussian weights

Put $x=2sd,\ y=se$. In the limit $sm=(x+y-a)_+/2+O(s)$. For $m>0$ the two nonnegativity tests become $y\le3a$ and $x\le3a$ up to $O(s)$. Dividing (4) by $(d+1)(e+1)$ gives precisely $C_a(x,y)$ in the limit away from the boundary and the axes. For $m=0$ it is one. All finite fractions lie between zero and one.

For a group of length $n$ its dimension-weighted chain degree $d$ has probability
$$
              2^{-n}\binom n{(n-d)/2}\frac{2(d+1)^2}{n+d+2}
$$
at each allowed nonnegative degree, by [CP114-H](pascal-boxes.md). Thus $d/\sqrt n$ tends to density $f_1$ by the ordinary sign central limit theorem with reweighting on the positive half-line. The fourth moment of the normalized sign sum is bounded by three, controlling the reweighted tails. The groups are independent. Compact truncation away from the axes and boundary, then boundedness, gives the expectation in (1). The difference between kernel and cokernel is input dimension minus target dimension. This gives the rational formula.

In odd characteristic the same leading area is an upper bound by triangularity, while reduction cannot decrease the kernel. Equality follows. At any fixed depth the normalized reading is between the rational and residue readings by Smith form. At two all weights are on one progression, so [CP119-H](primary-phases.md) transfers every fixed depth to equal weights with the same limiting phase, passing to subsequences if necessary. [CP114-G §2](flat-triples.md) gives unit pivots and limit $F(3a)$ there. This proves (1).

**Consequences.** The gap at two is strictly positive for every $a>0$ and $0<v<1$ by [CP119-P §3](persistent-loss.md). Thus on this original integral presentation an infinite ordinary price can coexist with agreement at **every odd prime and depth**. This statement concerns the order of limits of CP111-D, not the order of an individual finite determinant.
