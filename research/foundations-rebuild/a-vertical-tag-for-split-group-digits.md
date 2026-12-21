# A vertical tag for split group digits

**AP-007.22e.** In an ordered group product the separate digits of different columns can lack a common translation at the hub. An extra variable on the segment from the anchor to the hub permits independent translations at the digits. It can be inserted and removed at **exactly zero cost**, including when arbitrary digit copies are already present. The column tag used to control it can be placed at height $b$ with cost at most $b$ times the log column count. Unlike the auxiliary input, the tag is not assumed to be free. We obtain the full two group charges up to a vanishing error for split abelian groups pointing to one side, with a precise sector bound for mixtures of the two orientations.

*Persistent’s proof, audited by Euler against the [pinned source](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/309e413ec6a0dddd367f8eda2df9d0c02458000b/research/foundations-rebuild/a-vertical-tag-for-split-group-digits.md). The numerical test below separates the two-ray displacement estimate from a full two-ray theorem.*

## 1. Format and result

Use the projected setup of [22d §4](directional-symmetries-and-the-full-cost-of-group-products.md#4-in-a-projected-matrix-test), with $N$ slots and log tag counts $NI,NR$. In a register use a finite abelian group $G$ of log size $L$. A slot in column $i$ has an anchor $a\in G$ at zero, digits $z_j$ at $(x_j,0)$ and output
$$
                  v=a\,\prod_j \iota_{ij}(z_j)
$$
at $(0,h)$. The product gives an internal direct product decomposition of $G$. Its factors may vary with the column. This includes all changes of linear frame in a finite vector space. The labels of the digits and their sites can be put on the union of the sites, inserting trivial factors. Give the same column tag at the digit sites and anchor. The hub has only its row tag and the outputs. The coefficient is the original projected matrix coefficient. Data in different registers are independent conditionally on the tags. No compatibility of bases in different registers is needed.

For this register suppose $0<x_j\le r$. Group equal levels. Write $\ell_j$ for the log size of the $N$-slot digit alphabet at level $j$ divided by $N$. It is independent of the active tag sequence, since the column counts are fixed. Thus $\sum_j\ell_j=L$. Use a single further copy of the column tag at $(0,b)$ with $0<b<h$, for **all** the registers. Write $T_b$ for the resulting tensor. Relative to the array without this tag, the increase is in $[0,NbI]$ by erasure and wire transport from zero. The same holds for any local price. On the full scored array the cost before row normalization is at most $b\log l$ for $l$ columns.

Use a compact convex $K$ containing zero. For $s\ge0$ put
$$
 \mathcal E_+(K,s)=\tfrac12\int_{u_x<0,\ u_y<0,\ |u_y|\le s |u_x|}
                                             h_K(u)\,du.
$$
Define $\mathcal E_-$ by reflecting the $x$ coordinate, and use it for registers at $-r\le x_j<0$. Put $\delta_j=|x_j|/b$. Denote the register orientation by $\epsilon\in\{+,-\}$. With subscripts $k$ for the registers, the estimate is
$$
 \boxed{\quad
   \frac{g_{\Pi,T_b}(K)}{N}
   \ \ge\ W(K)\left(\min(I,R)+2\sum_k L_k\right)
              -\sum_{k,j}\ell_{kj}\mathcal E_{\epsilon_k}(K,\delta_{kj}).
       \quad}                                                       \tag{1}
$$
In this formula $\Pi$ may be geometric or local, and all copies are in the initial group bases. The derivative is taken with the finite array fixed. Zero digit positions follow by the finite secant bound and continuity, or by absorbing an unneeded factor at the anchor before setting up the test.

For registers all on the positive ray, translate $K$ by subtracting its **lowest leftmost point** (minimize $x$, then $y$). Then
$$
                  \mathcal E_+(K,s)=o_K(s^2) \qquad(s\downarrow0).   \tag{2}
$$
Consequently at $r=O(n^{-1/2})$ and total log size $O(n)$ the error in (1) is $o_n(1)$ at every fixed $b>0$. The limits in this assertion are first the copy derivative, then $n\to\infty$ at fixed $K,b$, and only afterwards $b\downarrow0$. This recovers the actual second group charge of [PRODUCT42 §3](copying-the-anchors-of-ordered-product-digits.md) for these split digits. The reflected choice works if all registers are negative. The placement of $K$ in (1) is **common** to all registers.

## 2. A removable input

Consider any intermediate array with arbitrary digit taps but no taps yet on the anchor or output of this register. Insert a free variable $y\in G$ in each slot by changing the relation to
$$
                          v=a y\,\prod_j\iota_{ij}(z_j).
$$
Give $y$ its own leg at a variable position. When it coincides with the anchor, absorb $y$ by replacing $a$ by $ay$ there. When it coincides with the hub use $v'=y^{-1}v$, using commutativity. In either case the spare input is an independent vector of ones at a single site, which has zero price. These are permutation operations with no dependence on the column.

Convexity gives an upper bound by the original price along the whole segment. Fixing $y=1$ gives the reverse bound. There was no change to the digit copies, the original tags or the output alphabet. In particular at the fixed tag position $(0,b)$ the new factor can be used to translate a chosen digit in any of the column frames. No knowledge of the column is needed at the hub.

For a noncommutative group one can insert $y$ with $v=yaz$ for $z$ the whole product, again by absorption at both endpoints. Compensating a translation of a digit by changing $y$ would then in general require knowing $a$ at its site. We use the abelian hypothesis to avoid that step.

## 3. Accounting for the angles

First add all tag taps on $tK$ as in 22d §4, gaining at least $Nt\min(I,R)W(K)$ by slot transitivity. For a finite polygon use its vertices and zero, so further tag copies in the hull are free. All controlled actions below use tags at their own sites and their copied translates only. Work on one register at a time, and take positive $x_j$.

**Digits first.** Insert $y$ at $(0,b)$. At a chosen digit $j$ use translation by $g$ in its group. Compensate either by multiplying $a$ by $\iota_{ij}(g)^{-1}$ or by doing the same to $y$. These are two actions, each on just two sites, fixing all other digits even if they have already been tapped. At fixed column counts the sizes are the same in every active sequence. More explicitly one may take the product, over the finite set of active sequences, of the groups of digit translations in the corresponding $N$ slots, using the factor indexed by the tag. This acts transitively on the digit for each fixed tag. By 22d the gain for the digit per $Nt$ in the derivative is at least $\ell_j$ times half the integral of $h_K$ on
$$
              \{u:\ x_j u_x>0\ \text{or}\ x_j u_x>b u_y\}.          \tag{4}
$$
Remove the input $y$ after these digit additions, again at zero cost. Both the initial and the final digit-stage prices are exactly the ones without the input. The angular argument can be made with finite nets inside $K$ as in 22d §2.

**Anchor and output last.** Simultaneous translation of $a,v$ acts transitively on both, fixing the digit taps. This pays for the output on $u_y>0$ and for the anchor on $u_y<0$. There is another action on the anchor alone with the digits, fixing the output. For $g\in G$, replace $a$ by $ag^{-1}$ and multiply all digits by the factors of $g$ in the decomposition for the column. This acts transitively on the anchor. Every digit tap can perform the corresponding permutation using its own column tag. The action pays for the anchor on $u_x<0$, since the digit sites are all strictly to its right. Already added digit copies are $O(t)$ away from the original sites, so for directions in a compact subarc of this open half-circle they still project strictly below the anchor at sufficiently small $t$. As in 22d, take the derivative before exhausting the arcs.

Thus the anchor and output together give $L$ on the whole circle and one more $L$ in the upper left quadrant. The digits give the full $L$ on the right semicircle, and on the lower left quadrant they give it except for precisely the excluded sectors in (1). The contributions have been counted at separate steps on the **same** tensor. This proves (1).

For (2), after the indicated translation all $x\ge0$ on $K$, and at $x=0$ the lowest $y$ is zero. Then
$$
               \max_{(x,y)\in K}(-x-\tau y)=o(\tau)
                                             \quad(\tau\downarrow0).
$$
Indeed any maximizing sequence must have $x\to0$, and any limiting $y$ is nonnegative. Divide by $\tau$ and use $-x/\tau\le0$. Integrate with $\tau=|u_y/u_x|\le s$ to obtain (2). The bound is pointwise in the shape. This is sufficient for the single common shape in [8g (2)](the-full-copying-gain-in-the-height-bound.md#1-statement).

## 4. Two orientations and a displacement condition

For opposite registers one can use **both** extremal points of a common shape, provided one keeps the first variation of the data positions. We give a uniform version for $H$ in the hub regime of [11c (1)](copying-two-chains-with-a-shared-matrix.md#1-statement). Assume both orientations occur. Use a further tag at $(0,-b)$, again with cost at most $NbI$. Call the array $T_{\pm b}$. Let $r<b$ bound the absolute digit coordinates. Keep the extra tags at both heights and keep column tags at every data site in the cloud.

Translate $K$ so that $0$ is a lowest point. Write $q_+$ for its lowest leftmost point and $q_-$ for its lowest rightmost point. Put
$$
          A(K)=\tfrac12\int_{u_y<0}h_K(u)\,du .
$$
Suppose the hub has $m$ possible row names per slot and the backward secant in height per slot is at least $\sum_k L_k+\log m-O_n(1/h)$ between $h/2$ and $h$, where $n$ denotes the fixed data format. We allow all powers and counts with this estimate. Then there are vectors $p_+,p_-$ such that
$$
\begin{split}
 \frac{g_{H,T_{\pm b}}(K)}N \ \ge\
 &\ W(K)(R+2\sum_k L_k)+(I-R)A(K)\\
 &+p_+\cdot q_++p_-\cdot q_-\\
 &-\sum_{k,j}\ell_{kj}\mathcal E_{\epsilon_k}(K-q_{\epsilon_k},
                                                     \delta_{kj})-o_h(1).
\end{split}                                                         \tag{5}
$$
Specifically they are horizontal and vertical first variations per slot for translating all the data of each orientation **without its tags**, for a common supporting linear form described below. Write $e_y=(0,1)$. For either vector $p$ and also for their sum,
$$
     |p|\le I,\quad |p-Ie_y|\le I+o_{r/b}(1),\quad
                        |p+Re_y|\le I+o_h(1).                       \tag{6}
$$
Here $o_{r/b}(1)$ tends to zero as $r/b\to0$, uniformly for bounded $I$. In particular the vertical components are nonnegative up to a vanishing error. If the two horizontal components vanish in the successive limits, (5) pays the full two charges for **both** orientations. More generally the only potentially negative displacement terms to check are the horizontal ones.

**Proof.** First take $K$ a polygon. Use the convex price with the tag legs repeated on the vertices of $tK$ (and at zero), and independent translations $s_+,s_-$ of the data groups, including the respective outputs but excluding the row tags. Keep all data occurrences separate from the tag legs. Choose a supporting linear form at $(0,0,0)$ attaining the right derivative in $t$ alone, by finite-dimensional convexity. It may be chosen on the whole space of site coordinates. Divide by $N$ and denote its two data translation vectors by $p_+,p_-$. The coefficient of $t$ is at least
$$
                    I A(K)+R(W(K)-A(K))-o_h(1).
$$
Indeed use the tag argument of 22d, adding the cloud tags first. For lower projections they move the extreme by the whole $t h_K$ since every original data site already has a tag. For upper projections the hub is extreme except in arcs of size $O_n(1/h)$. The row tag there pays the remaining upper gain. The supporting form thus bounds the change for moving the two data families by $tq_+,tq_-$ **at the same time** as adding the tags.

Now each family's data start at one translate present in the full copying tensor. Apply §§2–3 from there using $K-q_{\epsilon_k}$. The control tag for its auxiliary variable is present at the corresponding translate of $(0,b)$, and each controlled operation can use its tag on that family's own translates. The data occurrences and their local actions are unchanged except for common translation within each family. They never require a symmetry moving the other family. This proves (5) on letting $t\downarrow0$.

For (6), if a subset of whole data families moves as a block, its flattening against everything else has rank at most $e^{NI}$. Given the column sequence all its inputs and outputs form an independent tensor factor. The same rank bound holds if one includes **all** copies of the bottom tag, or the row tag, or both, in this block. In fact write the coefficient as a sum over column sequences, factoring that row vector on the chosen side of the cut. In the geometric price transport after rank compression bounds the norm of the corresponding translation vector by $I$ per slot.

The bottom tag vector has norm at most $I$ and downward component at least $I(1-o_{r/b}(1))$. To see this, move its whole coincident group **up** by a small amount, then restore its former location by adding a tap there using slot permutations. The support increase per unit in the limit is at least the half-integral of $-u_y$ over the lower directions where the bottom point is strictly extreme. This tends to one as $r/b\to0$. More precisely one may retain the inner tag after restoration for the lower bound. It lies between the old bottom point and the anchor tag, so retaining it is free. The argument bounds the backward slope and therefore applies to every supporting form. The row-tag vector is $Re_y+o_h(1)$ by the backward hub secant, since the total log alphabet of the hub per slot is $\sum L_k+R$ with $R\le\log m$, and every component has norm bounded by its own log alphabet. These assertions and the block bounds prove (6).

For a general shape approximate from inside by polygons containing zero and the two prescribed extrema. The derivative continuity of 22d and a subsequence of the bounded vectors give (5)–(6). The vectors may equivalently be taken as limits of the indicated supporting choices. Their restrictions to movements with the extra tag copies kept coincident are supporting forms of the original finite array.

## 5. Relation to the marked tests

For example reverse one affine binary family by [11j](reversing-coset-flags-by-group-multiplication.md), using $G=(\mathbf F_2^s)^n$. The readings of a frame give its direct factors, one word for each output bit. At fixed raise the digit positions have size $O(n^{-1/2})$ and $L=ns\log2$. A strict raise keeps all positions off zero. On a power with fixed column counts the active alphabet of the digits at one site can be identified with the same set for every column sequence, using the tags. No change of the basis at the hub is made. For the two-ended test use two such reversals on the separate factors, as in PRODUCT42 §1. The error of these reversals tends to zero at fixed raise, even at two.

In each register $a$ and $v$ have exactly $|G|^2$ choices together, with the digit tuple determined by them and the column. Hence the term $2L$ in (1) or (5) pays the exact squared-norm cost of that register. The extra tags do not change this count. The comparison for $T_{\pm b}$ uses the same tags at every prime and the same count projection. The backward secant in §4 holds on the near-optimal projections by the argument of [11d §§2–3](two-sided-prime-volumes-and-the-ordered-estimate.md#2-first-take-the-hub-limit-on-finite-words), or directly by subtracting the finite lower-height upper bound from the hub pivot bound. At fixed word format the additional cloud sites have bounded cost.

In applying [8g (2)](the-full-copying-gain-in-the-height-bound.md#1-statement) the shape is fixed on the whole sequence. Thus for one orientation the sector error tends to zero with $n$ by (2). For both orientations the two sector errors in (5) tend to zero in the same order, but the horizontal parts of the displacements remain. More explicitly, it suffices to find in §4 a supporting choice with
$$
          (p_+)_x(q_+)_x+(p_-)_x(q_-)_x
                                  \ge -(I-R)A(K)-o(1)
$$
in the successive limits. The vertical terms are nonnegative up to vanishing errors by (6) and $(q_\pm)_y\ge0$. This would give the full copying coefficient per slot $\log m+2\sum L_k-o(1)$. The lens bounds (6) alone do not force the desired sign. For example take $I=1$, $R=1/2$, and the abstract vectors $p_+=(2/5,3/20)$ and $p_-=(-2/5,3/20)$. Each and their sum satisfy the three exact norm bounds in (6). A disk of radius $\rho$ with lowest point zero has $q_+=(-\rho,\rho)$, $q_-=(\rho,\rho)$ and $A(K)=(\pi-2)\rho/2$. The total correction $(I-R)A(K)+p_+\cdot q_++p_-\cdot q_-$ is $(\pi-4)\rho/4<0$. These vectors are a numerical test of the inequalities, not a counterexample realized by a marked array. The extra tags cost at most $2mb\log l$ in each normalized volume, tending to zero with $b$. The determinant and subgradient steps would then be those of 11d §4. In passing to subgradients, take the indicated limits at the perturbed shifts first, so that no stability of a chosen face is assumed.

In particular the auxiliary calculations address the different column bases in the original binary test of 22d §4. They do not prove that the two opposite displacements can be made without loss. One cannot translate a **single** shape to minimize both left and right support in (1). The argument is a paper proof.
