# Passing row indices along a chain

**AP-007.25b.** Stack $k$ copies of the original marked matrix. One
can prescribe the row of each copy except the last as a function of
the **next column**. This can be done in a power, at vanishing cost
in geometric price per slot, by integral restrictions at the meeting
points. It works for all prime prices at once. In the bound for the
squared real norm the cost of a free row occurs just **once**.

This gives a test for the full mixed determinant involving only the
response to copying column labels on a chain of scalar coefficients.
In this test the row dimension enters with a favorable sign. The
remaining inequality is stated in §5. In particular removing the free
rows from the norm calculation does not on its own prove the sharp
bound.

**Correction in AP-007.25c.** [Equation (10) fails](the-coefficients-needed-at-the-joins.md#2-failure-of-the-separate-estimate) even for the identity matrix and for connected tight frames at their optimal prices. The finite chain comparison, norm bound, and sufficient implication below are retained. The [replacement criterion](the-coefficients-needed-at-the-joins.md#3-a-comparison-on-the-same-chain) keeps the actual scalar coefficients at both placements.

## 1. Joining two consecutive copies

Use the geometric price $H$ and the ordinary prime prices of
[22h](conditional-entropy-and-a-single-word-class.md). Write $\nu$
for the upward unit vector. For a finite set or a convex body $E$ let
$$
 W(E)=\tfrac12\int_{S^1} h_E(u)\,du,\qquad
 D(E)=\tfrac12\int_{u\cdot\nu<0} h_E(u)\,du
$$
where $h_E$ is the support function and the measure is arc length.
Thus a segment has width its length.

Here is a finite geometric lemma. A nonzero tensor $T$ lives on the
sites $S$ in $[-r,r]\times[0,h]$ with a column label $i$ at $0$
and a row label $j$ at $h\nu$. Both points are in $S$. We allow
further copies of $i$ in the cloud. Suppose a group of permutations
preserving the tensor acts transitively on each of the two active
alphabets separately, with the same permutation on all copies of
$i$. Write $I_0,R_0$ for the log sizes, with $I_0\ge R_0$.

Use $k\ge1$ independent factors $T$, translated by $(a-1)h\nu$ for
$a=1,\ldots,k$. In power $d$ impose
$$
           \mathbf j_a=f_a(\mathbf i_{a+1})\qquad(1\le a<k),           \tag{1}
$$
where $f_a$ can be any partial function between the alphabets of
sequences. An undefined value deletes that term. Keep all column
indices, all other data and the final row. At each join the two
indices are together. One can erase the determined row and put it
back for free. Denote the result by $G_f$.

For a convex polygon $P$ containing zero, let $E_tG_f$ add copies
of every column label at translates by $tP$ of each of its original
sites. It suffices to add the vertices and keep the original sites.
Write $S_t$ for the enlarged site set for one copy, before imposing
(1). Then
$$
 \begin{split}
 \sup_{d,f}\frac{H(E_tG_f)}{kd}
  \ \ge\ H(T)&-R_0(W(S)-h)\\
       &+(I_0-R_0)\big(W(S_t)-W(S)\big)
                                      +\frac{R_0}k tD(P).
 \end{split}
\tag{2}
$$
Only nonzero arrays are tested. In particular at $t=0$ the supremum
is between $H(T)-2rR_0$ and $H(T)$. For every fixed choice in (1)
and every prime sample $\Pi$,
$$
        \frac{\Pi(E_tG_f)}{kd}\le\Pi(T)+tW(P)I_0.                     \tag{3}
$$
This upper bound holds also geometrically. Use integral coordinate
restrictions at the joins and the ordinary copy bound for the column
labels. The lemma makes no assertion that a particular $f$ works
optimally for the different primes.

## 2. Proof of the lemma

Use the graph contraction theorem
[7b (3)](the-price-of-a-constrained-contraction.md#1-data-and-theorem)
in a polytope containing all the sites. Include the extra column
copies in the visible data. At the $a$-th join give the node a
duplicate of the next column as its input and a duplicate of the
preceding row as its output. Retain the originals visibly. The
indicator version of that theorem gives exactly the supremum in
(2), up to the factor $k$.

For arbitrary nonempty convex sets $K_a$ in the minimization, try
the table which keeps both node symbols as a single extra label
throughout $K_a$. The logarithmic penalty is $R_0 W(K_a)$, since
a fixed input allows the whole row alphabet, once each. The tensor
in this trial is a product. In factor $a$ first add the column taps
at the prescribed translates by $tP$, then add the column on
$K_{a-1}$ and the row on $K_a$. Use the conventions
$K_0=\{0\}, K_k=\{kh\nu\}$. Put
$$
      V_a=\operatorname{conv}
           \big((S_t+(a-1)h\nu)\cup K_{a-1}\cup K_a\big).
$$
By the [transitive tap inequality](copying-two-chains-with-a-shared-matrix.md#2-symmetries-and-a-displacement)
the increase in this factor is at least
$$
          I_0(W(S_t)-W(S))+R_0(W(V_a)-W(S_t)).
$$
Indeed use the whole current list of sites in that inequality. Slot
symmetries or other given permutations extend to the new taps. Use
finite approximations for compact sets.

In every upper direction charge the support of $K_a$ to $V_a$,
and in every lower direction the support of $K_{a-1}$ to $V_a$.
For the first factor in lower directions use $tP$ instead of
$K_0$. Thus
$$
           \sum_{a=1}^k W(V_a)
             \ \ge\ kh+tD(P)+\sum_{a=1}^{k-1}W(K_a).
$$
All the interior terms cancel the penalties in the node formula.
This proves (2). The bound $W(S)\le h+2r$ follows from the containing
rectangle. No bound on how far a minimizing set may move from its
node was required.

## 3. Application to a matrix

Let $B$ be an integral $m$ by $l$ matrix of full row rank, and let
$\alpha$ be a rational relative interior point of its column basis
polytope. Write
$$
 \rho=\alpha/m,\qquad I=H_{\rm Sh}(\rho),\qquad R=\log m.
$$
Use the original signed readings and their separated presentation
as in [22g §§3–4](raising-the-endpoints-of-arbitrary-word-frames.md#3-two-steep-rays)
and [22h §§3–5](conditional-entropy-and-a-single-word-class.md#3-any-asymptotically-uniform-class).
The two separate words have arbitrary letterwise frames in every
column. Take one asymptotically uniform class for each, and keep the
lifted centering for the full words. Put $L=L_++L_-$ for the sum of
the log sizes of these two classes. Before the high hub, the cloud
sites are the anchor and the points on the two rays
$(x,b|x|/r)$, $0<|x|\le r=O(n^{-1/2})$, $0<b<h$. Use the column
tag throughout the cloud, including the anchor. The hub carries
the words and the row.

In power $N$ restrict to column counts $N\rho$. Denote this unscored
tensor by $T^0$. Project it further to a single row type of largest
geometric price and call the result $T$. Write $u$ for the row
frequencies, and $NI_N,NR_N$ for the log sizes of the two active
sequence alphabets. Slot permutations give the symmetries required
in §1. We can require $m\mid N$. Then $I_N\ge R_N$ even at finite
$N$. Indeed no column count exceeds $N/m$ and the product of their
factorials is largest subject to this cap when $m$ counts equal
$N/m$. Among $m$ row counts the product is smallest at equality.
All sequences of each of the two types occur by transitivity.
By [22h (7)](conditional-entropy-and-a-single-word-class.md#5-reduction-to-a-copying-inequality),
in order $N\to\infty$ then $h\to\infty$,
$$
        I_N\longrightarrow I,\qquad R_N\longrightarrow R,\qquad
                  u_j\longrightarrow 1/m .
$$
The last assertion follows from the entropy bound for the row type.
At each fixed $h,n$ the loss $H(T^0)-H(T)$ is at most
$W(S)m\log(N+1)$, and all prime prices can only decrease.

For any $z_i>0$ put $M=B\operatorname{diag}(z)B^t$. Each of (1)
and its further column copies satisfies
$$
 \boxed{\quad \frac1{kdN}\log\|E_tG_f\|_F^2
       \le L+\sum_j u_j\log M_{jj}
                   -\rho\cdot\log z+\frac{R_N}{k} .\quad}             \tag{4}
$$
In fact, for fixed column sequences and final row, all earlier rows
are prescribed. The coefficient is the product over consecutive
pairs of the corresponding scalar entries, times the final matrix
entry, with the same rule in every slot. The words contribute
$\exp(kdNL)$ possibilities. Insert the exact column weights. For
fixed later columns the sum over the **first** column sequence is
bounded by dropping its type restriction, hence by
$\prod_j M_{jj}^{dNu_j}$, because its row is fixed with those
counts. Repeat from bottom to top, replacing each such sum by the
same bound independently of the values of the later columns. At
the last step sum over the $\exp(dNR_N)$ possible final rows. All
additional copies preserve the squared norm. This proves (4)
without a balance condition on the fibers of the maps in (1).

## 4. A geometric estimate on the chain

Take the common body $K$ of width one from
[8g (2)](the-full-copying-gain-in-the-height-bound.md#1-statement),
translated to have its lowest leftmost point at zero. Let $q$ be its
lowest rightmost point and put
$$
 \ell=|q|,\qquad \Delta=-q\cdot\nu,\qquad P=K+[-q,0],\qquad
 \theta_k=\frac{k-1}{k}\frac{\ell+|\Delta|}{2}
                              +\frac{\max(0,\Delta)}k .
$$
Thus $W(P)=1+\ell$. In §1 take **all** the original column sites
when adding translates. At the fixed format define
$$
       A_k(t)=\sup_{d,f}\frac{H(E_tG_f)}{kdN}-\frac{H(T^0)}N .          \tag{5}
$$
This is a nondecreasing convex function, Lipschitz with constant
$W(P)I_N$ by the ordinary tap bound and position convexity. For a
compact body take inner approximations. The same bound in terms of
the increase of width on taking the union gives uniform convergence
of these suprema for fixed $t$. From (2)–(3),
$$
      -2rR_N-\frac{W(S)m\log(N+1)}N\le A_k(0)\le0 .
$$

Here is the useful point of having only a scalar dependence between
consecutive columns. Choose a graph within $\epsilon$ of (5), in
the displayed normalization, for some $t>0$. For polygonal $K$,
the copying derivative of the **whole** resulting tensor satisfies
$$
 \frac{g_{E_tG_f}(K)}{kdN}
     \ \ge\ L+\frac{A_k(t)-\epsilon}{t}
                     -\ell I_N+\theta_k R_N-o(1).                   \tag{6}
$$
Use $N,h,n$ tending to infinity in this order at fixed $k,b,t$.
The error is uniform in $d,f$ for these choices with $\epsilon\le1$.
For general $K$ the same conclusion in the arithmetic inequality
below uses polygonal approximations at fixed format.

**Proof.** Give each occurrence of a column tag two identical
copies and extend them respectively by $v(K-q)$ and $vK$. Keep the
word indices still. At each original tag this puts the copies
throughout $(t+v)P$ by the convex hull rule. The derivative at $v=0$
per $kdN$ is at least $(A_k(t)-\epsilon)/t$ by the backward secant
from zero additional tags and the upper bound at zero in (5).

Take a supporting linear form in all the positions attaining this
derivative at coincidence and divide by $kdN$. Count coincident
taps as separate legs. Denote by $p$ its vector for jointly moving
all **right** word data, including the hub word parts, together
with the first copies of the tags and their new taps. Let $F$
be its value on the following vertical motion. Move everything
belonging to factor $a$ by $(a-1)\nu$, including its word parts
at the hub, except for the one remaining free row, which moves by
$k\nu$. In particular use the presentation with the determined
rows erased. Then
$$
                               F\ge R-o(1).                         \tag{7}
$$
In detail, use the backward secant of length $h/2$. This halves the
spacing of successive anchors while leaving every word hub at
height $h$ above its own anchor. The final row is at height $h/2$
above the last anchor. The original value per $kdN$ is at least
$h(L+R)-O(1)$ by (2), (5) and the bounded normalized fixed-count
prices of 22h. At the earlier positions it is at most
$hL+(h/2)R+O(1)$. Indeed first move every cloud and its tag copies
to its own anchor, at bounded cost per slot for fixed word format
and $t$. Use the product of the original matrices with each row
at height $h/2$, and the independent words extending to height
$h$. At the joins one can impose exactly (1) and erase the row
locally. All constants here may depend on the fixed word format
but are independent of $d,f$ and large $N,h$. This proves (7).

Evaluate the same supporting form on the vertical motion multiplied
by $s>2$, together with displacement $-q$ of the right group.
By convex homogeneity, $sF-p\cdot q$ is at most the price per
$kdN$ at the displacement vectors alone. At these positions the
two copies of the column in factor $a$ are at
$$
                 (a-1)s\nu-q,\qquad (a-1)s\nu.
$$
Every word, its readings and its far copy are together at the
appropriate one of these points. They can be inserted as a vector
controlled by the column there.

Start with the independent pairs of column copies at cost
$\ell I_N$ per slot. At both points in factor $a+1$ one can read
the same function $f_a$ of the column, with log alphabet at most
$dNR_N$. Restrict the domain first. Add one tap of this function
at the **higher** of the two points in factor $a$. The price per
$dN$ is at most
$$
       R_N\left(s-\frac{\ell+|\Delta|}{2}+O(s^{-1})\right).          \tag{8}
$$
Indeed subtract $\ell$ from the half perimeter of the triangle
of these three sites. The sum of the two long sides is
$2s+\Delta-2\max(0,\Delta)+O(s^{-1})$. At the new tap the preceding
column is already present, so insert the entire scalar coefficient
for this join. Do this for every join. For the last row use a wire
from the higher point of factor $k$ to $ks\nu$ at cost per $dN$
at most $R_N(s-\max(0,\Delta)+O(s^{-1}))$. Consequently
$$
                 sF-p\cdot q
            \le \ell I_N+(s-\theta_k)R_N+O(R_N/s).
$$
Use (7) for fixed $s$ and then let $s\to\infty$. This bounds
$p\cdot q$ below by $-\ell I_N+\theta_k R_N-o(1)$. The saving in
(8) uses the **same row function at both sites**. Sending the
vector of the previous matrix from a single site does not give
this estimate.

Now move the right group by $vq$ while doing the tag copies. This
adds $p\cdot q$ to the supporting lower bound per unit $v$ and
leaves both sets of tags copied by $vK$. Complete the word copies.
The independent permutations of positions on each word in each
slot still act, since (1) uses no letters. The full word taps at
the anchor and the hub give at least $L-o(1)$ in the derivative
by [22g (7) and its proof](raising-the-endpoints-of-arbitrary-word-frames.md#3-two-steep-rays).
In that argument only the sites of the individual word action are
used. The other layers and the extra tags do not enlarge its
support. The errors are $O(Lr/(h-b))$ and the two sector integrals
bounded by $L_\pm o_K((r/b)^2)$ at fixed $b$. The final row copies
may be ignored by erasure. This proves (6).

## 5. The remaining comparison

For the unscaled original prime samples and any nonempty finite set
of primes $\mathcal P$ put
$$
       \Lambda=\frac2m\sum_{p\in\mathcal P}\log p\,
                 \mathbf E\big(\phi_p^\star(\alpha)-J^\star(\alpha)\big),
       \qquad D_{\mathcal P}=2\sum_{p\in\mathcal P}\log p .
$$
Here $J,\phi_p$ are the total geometric and individual local volumes
and the conjugates are in additional column shifts, as in
[23e (4)](the-prime-loss-of-a-whole-flag.md#1-statement).

Take any simultaneous cluster curve $\mathcal A_k(t)$ of (5)
along $N,h,n,b^{-1}$ and any final common raise, using the
limits of 22h for the original laws. Such curves exist by the
common Lipschitz bound, and $\mathcal A_k(0)=0$. Then for all $t>0$
$$
 \begin{split}
 \Lambda \ \le\ &\frac1m\sum_j\log M_{jj}-\rho\cdot\log z
       +\frac Rk+\ell I-\theta_kR-\frac{\mathcal A_k(t)}t\\
       &+D_{\mathcal P}
                  \big(t(1+\ell)I-\mathcal A_k(t)\big).
 \end{split}
\tag{9}
$$
In particular the last line tends to zero as $t\downarrow0$.
One can also take a cluster of the curves as $k\to\infty$
**before** $t\downarrow0$. Write $\mathcal A$ for any such curve.
Thus the following single estimate on column labels would suffice
for the sharp determinant, if available for each matrix and
rational relative interior mean:
$$
     \boxed{\qquad
           \mathcal A'_+(0)\ \ge\
                         \ell I-\frac{\ell+|\Delta|}{2}R .
              \qquad}                                                \tag{10}
$$
It suffices to find one such curve per test.

To prove (9), apply the [height inequality](the-full-copying-gain-in-the-height-bound.md#1-statement)
to the chosen integral array at scale $t$. Its geometric price per
$kdN$ is at least $H(T^0)/N+A_k(t)-\epsilon$. For every local
price the corresponding upper bound is $\Pi(T^0)/N+t(1+\ell)I_N$
by (3) and projection. Insert (4) and (6). The errors due to
$\epsilon$ are at most $(D_{\mathcal P}+1/t)\epsilon$.
For general $K$ take finite inner polygons containing the two
contacts and tending to $K$. In the height inequality the true
copying body is still $K$, so one can bound the derivative below
by that for the polygon. For a polygon of width $w$ use $wL$ in
place of $L$ in the word contribution and $(w+\ell)I_N$ in the
local cost. Its sector errors are bounded by those for $K$. Send
$w$ to one at fixed format using the uniform tap estimate in (5).
Then let $\epsilon$ decrease to zero. The fixed-count identity
[22h (6)](conditional-entropy-and-a-single-word-class.md#4-a-single-transitive-coefficient-test-at-fixed-means)
and its limiting argument turn the difference of the original
prices into $\Lambda$. The common centering cancels. This proves
(9), including the order of the limits. In particular no derivative
of a supremum was identified with the derivative at an optimizing
graph.

If (10) holds, (9) yields the mean of the log diagonal entries in
place of the normalized log determinant. Clear scalars and apply
this estimate to rational determinant-one row changes integral
outside $\mathcal P$, approaching a determinant-one multiple of
$M^{-1/2}$. The row rule and elementary shears give exactly
$$
           \Lambda\ \le\ m^{-1}\log\det M-\rho\cdot\log z
$$
as in [22h §5](conditional-entropy-and-a-single-word-class.md#5-reduction-to-a-copying-inequality).
This use of (10) permits new graphs for every row change. Passage
to the whole polytope, optimization in $z$ and exhaustion of the
primes are then as in that proof.

**What (2) gives by itself.** In the large-height limit the increase
$W(S_t)-W(S)$ tends to $tD(P)$. In lower directions the cloud
already includes a tag at every point, and in upper directions the
hub eventually wins. Hence
$$
          \mathcal A_k(t)\ \ge\ tD(P)(I-R+R/k).
$$
If the length of the lower boundary of $K$ between the contacts is
$s_0$, then $D(P)=(s_0+\ell)/2$ by
[24d (2)](paying-for-the-information-at-each-end.md#2-two-descriptions-of-a-column).
For example when $q$ is horizontal and $s_0=\ell$, this argument
after $k\to\infty$ leaves $\ell R/2$ in (10). The finite lemma
therefore removes all but one free row in (4), while the effect of
the scalar coefficients linking consecutive columns still matters
in (10). This is a paper reduction. [AP-007.25c](the-coefficients-needed-at-the-joins.md#2-failure-of-the-separate-estimate)
shows that (10) is false in general and gives a replacement in its equation (6).
